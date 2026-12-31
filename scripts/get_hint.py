"""Week 3, Task 3: get hints for one of the mentors' bugs.

    python scripts/get_hint.py --bug mentors-01 --step 1
    python scripts/get_hint.py --bug mentors-01               # one at a time, like a student would
    python scripts/get_hint.py --bug mentors-01 --no-model
    python scripts/get_hint.py --bug mentors-01 --all --show-stopped

Works for mentors-01 to mentors-08. The failing inputs are saved in week3/saved_results/facts.json,
so you don't need your Week 2 tools for this.
"""
import _path  # noqa: F401
import argparse
import json

from tutor import config
from tutor.eval.week3_measure import SAVED, read_jsonl
from tutor.hints import Facts, give_hint, next_step, says_too_much
from tutor.problems import load_problem


def load_facts(bug: str) -> Facts:
    saved = json.loads((SAVED / "facts.json").read_text(encoding="utf-8"))
    if bug not in saved:
        raise SystemExit(f"No saved facts for {bug}. Try one of: {', '.join(saved)}")
    entry = next(e for e in read_jsonl(config.BENCHMARK_DIR / "bug_set" / "mentors.jsonl") if e["id"] == bug)
    problem = load_problem(entry["problem"])
    return Facts(doubt=entry["question"], problem=problem.statement, student_code=entry["code"],
                 correct_code=problem.correct, **saved[bug])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bug", required=True)
    ap.add_argument("--step", type=int, choices=[1, 2, 3, 4])
    ap.add_argument("--all", action="store_true", help="print steps 1, 2 and 3")
    ap.add_argument("--no-model", action="store_true")
    ap.add_argument("--model", help="model name (default: LLM_MODEL from .env)")
    ap.add_argument("--show-stopped", action="store_true", help="also print hints that the check stopped")
    args = ap.parse_args()
    facts, chat = load_facts(args.bug), None
    if not args.no_model:
        from tutor.eval.week3_measure import model_chat
        ask = model_chat(args.model)

        def chat(messages):
            try:
                return ask(messages)
            except Exception as e:  # noqa: BLE001
                print(f"(The model did not answer: {e})")
                raise

    def show(step):
        used = chat
        if chat and args.show_stopped:
            def used(messages):
                reply = chat(messages)
                if says_too_much(reply, step, facts.student_code, facts.correct_code):
                    print(f"\n[stopped at step {step}] {reply}")
                return reply
        hint, source = give_hint(step, facts, used)
        print(f"\nStep {step} ({source})\n{hint}")

    print(f"Student: {facts.doubt}\n\nOn the input\n{facts.failing_input.strip()}\nthe right output is "
          f"{facts.expected.strip()!r}, and the code gives {facts.got.strip()!r}.")
    if args.step or args.all:
        for step in [args.step] if args.step else [1, 2, 3]:
            show(step)
        return
    step = next_step(0)
    show(step)
    while step < 4:
        said = input("\nPress Enter for another hint, type 'answer' for the answer, or 'q' to stop: ").strip().lower()
        if said == "q":
            return
        new = next_step(step, said == "answer")
        if new == step:
            print("That was the last hint. Type 'answer' if you want to see the solution.")
            continue
        if said == "answer" and new < 4:
            print("Here is the next hint first. The answer comes after step 3.")
        step = new
        show(step)


if __name__ == "__main__":
    main()
