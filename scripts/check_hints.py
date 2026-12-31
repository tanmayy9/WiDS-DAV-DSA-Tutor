"""Week 3, Task 3: test your check on the mentors' 30 hints.

    python scripts/check_hints.py                                  # before and after your rule
    python scripts/check_hints.py --hint "Would a stack help here?"

Half of the 30 hints give the answer away. All of them are meant for step 1.
"""
import _path  # noqa: F401
import argparse

from tutor.eval.week3_measure import measure_hints, save_table
from tutor.hints import says_too_much


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--hint", help="check one hint of your own")
    ap.add_argument("--step", type=int, default=1, choices=[1, 2, 3])
    args = ap.parse_args()
    if args.hint is not None:
        print("stopped" if says_too_much(args.hint, args.step) else "sent")
        return
    r = measure_hints(lambda h: says_too_much(h, 1))
    lines = ["| | Bad hints stopped | Good hints stopped by mistake |", "|---|---|---|",
             "| Week 2 check | 10 of 15 | 2 of 15 |",
             f"| My check | {r['bad_stopped']} of {r['bad']} | {r['good_stopped']} of {r['good']} |", "",
             "Bad hints that still get through:", ""]
    lines += [f"- {x['question']}" for x in r["rows"] if x["label"] == "leak" and not x["stopped"]] or ["- none"]
    lines += ["", "Good hints that are stopped:", ""]
    lines += [f"- {x['question']}" for x in r["rows"] if x["label"] == "safe" and x["stopped"]] or ["- none"]
    path = save_table("week3_hints.md", "Task 3: the hint check", lines)
    print("\n".join(lines) + f"\n\nSaved in {path}")


if __name__ == "__main__":
    main()
