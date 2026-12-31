"""Week 3, Task 4: switch off one part at a time and measure.

    python scripts/switch_off.py --only search
    python scripts/switch_off.py --only sorter     # a few minutes: it times slow programs
    python scripts/switch_off.py --only hints
    python scripts/switch_off.py --table

Add --saved to use the mentors' results for a part you couldn't finish, for example
    python scripts/switch_off.py --only sorter --saved
No language model is needed.
"""
import _path  # noqa: F401
import argparse
import json
import platform

from tutor import config
from tutor.eval import week3_measure as m

PARTS = ("search", "sorter", "hints")


def run_search():
    from tutor.retrieval.better_search import HOW_MANY, better_search, merge_lists, second_look
    questions, words, meaning, judge = m.real_search()

    def full(q):
        return better_search(q, words, meaning, judge, HOW_MANY, 5)

    def words_only(q):
        return second_look(q, [c for c, _ in words.search(q, HOW_MANY)], judge, 5)

    def no_second(q):
        a, b = ([c for c, _ in s.search(q, HOW_MANY)] for s in (words, meaning))
        by_id = {c.id: c for c in a + b}
        return [by_id[i] for i, _ in merge_lists([[c.id for c in a], [c.id for c in b]])[:5]]
    out = {k: m.measure_search(questions, f)["top5"] for k, f in
           (("on", full), ("no_joined", words_only), ("no_second", no_second))}
    return dict(out, note=f"{len(questions)} questions, HOW_MANY = {HOW_MANY}")


def run_sorter():
    from tutor.doubt_sorter import SAME_FOR_EVERYONE, TOOL_ORDER, sort_doubt
    if not m.sandbox_works():
        raise SystemExit("Your Week 2 sandbox could not run a one-line Python program, so nothing can be timed.\n"
                         "On a Mac this is usually the memory limit in tutor/tools/sandbox.py (ask in the group).\n"
                         "Or use the mentors' results: python scripts/switch_off.py --only sorter --saved")
    entries = [e for e in m.read_jsonl(config.BENCHMARK_DIR / "bug_set" / "mentors.jsonl")
               if e["kind"] != "syntax_and_logic"]
    buggy = sum(e["kind"] != "correct" for e in entries)
    out = {}
    for key, order in (("on", lambda e: TOOL_ORDER[sort_doubt(e["question"], None)[0]]),
                       ("no_sorter", lambda e: SAME_FOR_EVERYONE)):
        rows = []
        for e in entries:
            rows.append(m.time_tools(e, order(e)))
            print(f"  {'sorter on ' if key == 'on' else 'sorter off'} {e['id']}: {rows[-1]['seconds']} s", flush=True)
        found = [r for r in rows if r["found"]]
        out[key] = {"found": f"{len(found)} of {buggy}",
                    "seconds": round(sum(r["seconds"] for r in found) / max(len(found), 1), 1)}
    return dict(out, note=f"{len(entries)} programs, {buggy} with a problem")


def run_hints():
    from tutor.hints import says_too_much
    r = m.measure_hints(lambda h: says_too_much(h, 1))
    return {"on": {"through": f"{r['bad'] - r['bad_stopped']} of {r['bad']}",
                   "stopped": f"{r['good_stopped']} of {r['good']}"},
            "no_check": {"through": f"{r['bad']} of {r['bad']}", "stopped": f"0 of {r['good']}"},
            "note": f"{r['bad'] + r['good']} hints"}


def table():
    got = {}
    for part in PARTS:
        path = m.OUT / f"week3_{part}.json"
        if not path.exists():
            raise SystemExit(f"Run this first: python scripts/switch_off.py --only {part}   (add --saved if you can't)")
        got[part] = json.loads(path.read_text(encoding="utf-8"))
    s, t, h = (got[p] for p in PARTS)
    rows = [("Everything on", f"{s['on']:.2f}", t["on"]["found"], t["on"]["seconds"], h["on"]["through"], h["on"]["stopped"]),
            ("Without joined search", f"{s['no_joined']:.2f}", *["same"] * 4),
            ("Without the second look", f"{s['no_second']:.2f}", *["same"] * 4),
            ("Without the sorter", "same", t["no_sorter"]["found"], t["no_sorter"]["seconds"], "same", "same"),
            ("Without the hint check", "same", "same", "same", h["no_check"]["through"], h["no_check"]["stopped"])]
    lines = ["| Version | Right page in the top 5 | Problems found | Average seconds to find one | "
             "Bad hints let through | Good hints stopped |", "|---|---|---|---|---|---|"]
    lines += ["| " + " | ".join(str(x) for x in r) + " |" for r in rows]
    lines += ["", "What each number is based on:", ""]
    for p in PARTS:
        source = "the mentors' saved results" if got[p].get("saved") else "my own run"
        lines.append(f"- {p}: {got[p]['note']}, {source}")
    path = m.save_table("week3_what_helped.md", "Task 4: what helped", lines)
    print("\n".join(lines) + f"\n\nSaved in {path}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", choices=PARTS)
    ap.add_argument("--table", action="store_true")
    ap.add_argument("--saved", action="store_true", help="use the mentors' results for this part")
    args = ap.parse_args()
    if args.table:
        return table()
    if not args.only:
        ap.error("choose --only search, --only sorter, --only hints, or --table")
    if args.saved:
        result = dict(json.loads((m.SAVED / "what_helped.json").read_text(encoding="utf-8"))[args.only], saved=True)
    else:
        try:
            result = {"search": run_search, "sorter": run_sorter, "hints": run_hints}[args.only]()
        except NotImplementedError as e:
            raise SystemExit(f"This part isn't finished yet ({e}).\nFinish it, or use the mentors' results: "
                             f"python scripts/switch_off.py --only {args.only} --saved")
        result["note"] += f", on {platform.system()} {platform.machine()}"
    m.OUT.mkdir(parents=True, exist_ok=True)
    (m.OUT / f"week3_{args.only}.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    print("\nNow run the other parts, then: python scripts/switch_off.py --table")


if __name__ == "__main__":
    main()
