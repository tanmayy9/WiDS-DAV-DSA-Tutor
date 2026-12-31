"""Week 3, Task 2: how many doubts does your sorter get right?

    python scripts/sort_doubts.py --mode rules
    python scripts/sort_doubts.py --mode model
    python scripts/sort_doubts.py --mode rules --name version2    # keep a second table to compare
    python scripts/sort_doubts.py --doubt "it just stops after a while"

It tests the mentors' 30 doubts and, separately, your own file in benchmark/doubt_set/.
"""
import _path  # noqa: F401
import argparse
from collections import Counter

from tutor import config
from tutor.doubt_sorter import KINDS, sort_doubt
from tutor.eval.week3_measure import read_jsonl, save_table

FOLDER = config.BENCHMARK_DIR / "doubt_set"


def check(path, rows):
    for n, r in enumerate(rows, 1):
        missing = {"id", "doubt", "kind"} - set(r)
        if missing:
            raise SystemExit(f"{path.name}, line {n}: {', '.join(sorted(missing))} is missing")
        if r["kind"] not in KINDS:
            raise SystemExit(f"{path.name}, line {n}: {r['kind']!r} is not one of {', '.join(KINDS)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mode", choices=["rules", "model"], default="rules")
    ap.add_argument("--name", help="a name for the table, if you are comparing versions")
    ap.add_argument("--doubt", help="sort one doubt and stop")
    ap.add_argument("--model", help="model name (default: LLM_MODEL from .env)")
    args = ap.parse_args()
    chat = None
    if args.mode == "model":
        from tutor.eval.week3_measure import model_chat
        chat = model_chat(args.model)
        try:
            chat([{"role": "user", "content": "Reply with the word ready."}])
        except Exception as e:  # noqa: BLE001
            raise SystemExit(f"The model did not answer: {e}\nIs Ollama running? Or use --mode rules.")
    if args.doubt:
        print(*sort_doubt(args.doubt, chat))
        return
    lines, files = [], sorted(FOLDER.glob("*.jsonl"), key=lambda f: f.stem != "mentors")
    for f in files:
        rows = read_jsonl(f)
        check(f, rows)
        results = [(r, *sort_doubt(r["doubt"], chat)) for r in rows]
        wrong = [(r, said) for r, said, _ in results if said != r["kind"]]
        by_rules = sum(who == "rules" for *_, who in results)
        lines += [f"## {f.stem}: {len(rows) - len(wrong)} of {len(rows)} right", ""]
        if args.mode == "model":
            lines += [f"The rules had to step in for {by_rules} of {len(rows)}.", ""]
        if wrong:
            lines += ["| Real kind | Sorter said | How many |", "|---|---|---|"]
            lines += [f"| {a} | {b} | {n} |" for (a, b), n in
                      Counter((r["kind"], s) for r, s in wrong).most_common()]
            lines += ["", "The doubts it got wrong:", ""] + [f"- {r['id']}: {r['doubt']}" for r, _ in wrong] + [""]
    if len(files) == 1:
        lines.append("Your own doubts are missing. Add benchmark/doubt_set/<your-github-name>.jsonl.")
    name = args.name or args.mode
    path = save_table(f"week3_sorter_{name}.md", f"Task 2: doubt sorter ({args.mode})", lines)
    print("\n".join(lines) + f"\n\nSaved in {path}")


if __name__ == "__main__":
    main()
