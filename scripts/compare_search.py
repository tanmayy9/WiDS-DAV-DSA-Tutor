"""Week 3, Task 1: compare four ways to search on the class questions.

    python scripts/compare_search.py --how-many 30
    python scripts/compare_search.py --how-many 30 --saved   # use the mentors' saved lists
    python scripts/compare_search.py --question "can I paint a graph with two colours"

The table is added to reports/tables/week3_search.md, one block for each --how-many you try.
"""
import _path  # noqa: F401
import argparse

from tutor.eval.week3_measure import TABLES, measure_search, real_search, save_table, saved_search
from tutor.retrieval.better_search import HOW_MANY, better_search, merge_lists


def versions(words, meaning, judge, n):
    def only(s):
        return lambda q: [c for c, _ in s.search(q, 10)]

    def joined(q):
        a, b = ([c for c, _ in s.search(q, n)] for s in (words, meaning))
        by_id = {c.id: c for c in a + b}
        return [by_id[i] for i, _ in merge_lists([[c.id for c in a], [c.id for c in b]])[:10]]
    return {"Words only": only(words), "Meaning only": only(meaning), "Joined": joined,
            "Joined + second look": lambda q: better_search(q, words, meaning, judge, n, 10)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--how-many", type=int, default=HOW_MANY)
    ap.add_argument("--saved", action="store_true", help="use week3/saved_results/ (no models needed)")
    ap.add_argument("--question", help="show the top 5 for one question of your own")
    args = ap.parse_args()
    if not 5 <= args.how_many <= 50:
        ap.error("--how-many must be from 5 to 50")
    if args.saved and args.question:
        ap.error("--saved only knows the mentors' questions, so it can't be used with --question")
    questions, words, meaning, judge = saved_search() if args.saved else real_search()
    ways = versions(words, meaning, judge, args.how_many)
    if args.question:
        for name, search in ways.items():
            print(f"\n{name}")
            for i, c in enumerate(search(args.question)[:5], 1):
                print(f"  {i}. {c.title} > {c.section}")
        return
    lines = ["| Version | Right pages in the top 5 | How high the first right page is | Seconds per question |",
             "|---|---|---|---|"]
    for name, search in ways.items():
        r = measure_search(questions, search)
        lines.append(f"| {name} | {r['top5']:.2f} | {r['first']:.2f} | {r['seconds']:.2f} |")
    where = "the mentors' saved lists" if args.saved else "my own searches"
    block = [f"## {args.how_many} chunks, {len(questions)} questions, {where}", ""] + lines
    print("\n".join(block))
    print("\n1.00 is the best score in the first two columns. In the second, 1.00 means the right "
          "page came first every time, and 0.50 means it was second on average.")
    path = TABLES / "week3_search.md"
    old = path.read_text(encoding="utf-8").split("\n## ")[1:] if path.exists() else []
    old = ["## " + b.rstrip() + "\n" for b in old if ("## " + b).splitlines()[0] != block[0]]
    save_table("week3_search.md", "Task 1: search", "\n".join(old + ["\n".join(block)]).splitlines())
    print(f"\nSaved in {path}")


if __name__ == "__main__":
    main()
