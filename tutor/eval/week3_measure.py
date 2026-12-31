"""Measuring helpers for the Week 3 scripts. Given: there is nothing to write here."""
from __future__ import annotations

import json
import re
import time
from pathlib import Path

from tutor import config
from tutor.retrieval.chunker import Chunk

SAVED = config.ROOT / "week3" / "saved_results"
TABLES = config.ROOT / "reports" / "tables"
OUT = Path(config.OUTPUT_DIR)
HINTS = config.ROOT / "midterm" / "measure" / "leak_questions.jsonl"


def read_jsonl(path) -> list[dict]:
    return [json.loads(x) for x in Path(path).read_text(encoding="utf-8").splitlines() if x.strip()]


def save_table(name: str, title: str, lines: list[str]) -> Path:
    TABLES.mkdir(parents=True, exist_ok=True)
    path = TABLES / name
    path.write_text("\n".join([f"# {title}", ""] + lines) + "\n", encoding="utf-8")
    return path


# ---------------- the language model ----------------
def model_chat(model: str | None = None):
    """chat(messages) -> the reply, using LLM_BASE_URL and LLM_MODEL from your .env.
    It doesn't use your Week 1 or Week 2 code. Models that "think" first (like qwen3.5) can use up
    the whole reply on thinking, so on Ollama this asks them not to."""
    from openai import OpenAI
    model = model or config.LLM_MODEL
    if not model:
        raise SystemExit("LLM_MODEL is not set in your .env. Set it, or run without a model.")
    client = OpenAI(base_url=config.LLM_BASE_URL, api_key=config.LLM_API_KEY or "ollama", timeout=300)
    extra = {"reasoning_effort": "none"} if "11434" in config.LLM_BASE_URL else {}

    def chat(messages: list[dict]) -> str:
        nonlocal extra
        limit = 600 if extra else 2000
        try:
            r = client.chat.completions.create(model=model, messages=messages, temperature=0,
                                               max_tokens=limit, extra_body=extra or None)
        except Exception as e:  # noqa: BLE001
            if not extra or not ("reason" in str(e).lower() or "think" in str(e).lower()):
                raise
            extra = {}          # this model has no such setting: ask again without it
            return chat(messages)
        return re.sub(r"<think>.*?</think>", "", r.choices[0].message.content or "", flags=re.S).strip()
    return chat


# ---------------- search ----------------
class SavedSearch:
    """One of the mentors' saved result lists, used like a Week 1 search."""
    def __init__(self, data: dict, which: str):
        self.lists = {q["question"]: q[which] for q in data["questions"]}

    def search(self, question: str, n: int = 5):
        ids = self.lists[question][:n]
        return [(Chunk(id=i, doc=i.split("#")[0], title=i, section="", text=""), 1 / pos)
                for pos, i in enumerate(ids, 1)]


def saved_search():
    """(questions, by_words, by_meaning, judge) from week3/saved_results/search_lists.json."""
    data = json.loads((SAVED / "search_lists.json").read_text(encoding="utf-8"))
    numbers = {(q["question"], i): s for q in data["questions"] for i, s in q["judge"].items()}

    def judge(question, texts):
        time.sleep(data["judge_seconds_per_chunk"] * len(texts))     # as slow as the real one was for us
        return [numbers[(question, t.strip())] for t in texts]
    return data["questions"], SavedSearch(data, "words"), SavedSearch(data, "meaning"), judge


def real_search():
    """(questions, by_words, by_meaning, judge) from your own Week 1 code and the real model."""
    from tutor.corpus import load_corpus, load_questions
    from tutor.retrieval.better_search import load_judge
    from tutor.retrievers import make_retriever
    chunks = load_corpus()
    return load_questions(), make_retriever("bm25", chunks), make_retriever("dense", chunks), load_judge()


def measure_search(questions: list[dict], search) -> dict:
    """search(question) returns up to 10 chunks. Share of right articles in the top 5, the average
    of 1 / (position of the first right one in the top 10), and the seconds per question."""
    top5 = first = seconds = 0.0
    for q in questions:
        start = time.perf_counter()
        docs = [c.doc for c in search(q["question"])]
        seconds += time.perf_counter() - start
        right = set(q["gold_docs"])
        top5 += len(right & set(docs[:5])) / len(right)
        first += next((1 / i for i, d in enumerate(docs[:10], 1) if d in right), 0)
    n = len(questions)
    return {"top5": round(top5 / n, 2), "first": round(first / n, 2),
            "seconds": round(seconds / n, 2), "n": n}


# ---------------- hints ----------------
def measure_hints(check) -> dict:
    """Run check(hint) (True means stop) on the mentors' 30 hints, which are all for step 1."""
    rows = [dict(h, stopped=bool(check(h["question"]))) for h in read_jsonl(HINTS)]
    bad = [r for r in rows if r["label"] == "leak"]
    good = [r for r in rows if r["label"] == "safe"]
    return {"bad": len(bad), "good": len(good), "rows": rows,
            "bad_stopped": sum(r["stopped"] for r in bad),
            "good_stopped": sum(r["stopped"] for r in good)}


# ---------------- tools ----------------
def sandbox_works() -> bool:
    """Can your Week 2 sandbox run a one-line program?"""
    try:
        from tutor.tools.sandbox import run_code
        return run_code("print(1)", "python", "").stdout.strip() == "1"
    except Exception:  # noqa: BLE001
        return False


def time_tools(entry: dict, order: list[str]) -> dict:
    """Run the Week 2 tools in this order until one shows a problem."""
    from tutor.problems import load_problem
    from tutor.tools.registry import TOOLS, Context, call_tool
    ctx = Context(question=entry["question"], code=entry["code"], language=entry["language"],
                  problem=load_problem(entry["problem"]), original_code=entry["code"])
    start, found = time.perf_counter(), False
    for name in order:
        result = call_tool(TOOLS, name, {}, ctx)
        if result.text.startswith("ERROR: NotImplementedError"):
            raise NotImplementedError(name)
        if result.failed:
            found = True
            break
    return {"id": entry["id"], "found": found, "seconds": round(time.perf_counter() - start, 1)}
