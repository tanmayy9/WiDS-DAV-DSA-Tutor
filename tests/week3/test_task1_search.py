"""Week 3, Task 1: better search. The judge here is a pretend one, so nothing is downloaded.
Run with:   pytest tests/week3/test_task1_search.py -v"""
import pytest

from tutor.retrieval.better_search import better_search, merge_lists, second_look
from tutor.retrieval.chunker import Chunk


def chunk(name, text=""):
    return Chunk(id=name, doc=name, title=name, section="s", text=text or name)


class Search:
    """A pretend Week 1 search that always returns the same list and remembers what was asked."""
    def __init__(self, names):
        self.chunks, self.asked = [chunk(n) for n in names], []

    def search(self, question, n=5):
        self.asked.append((question, n))
        return [(c, 100.0 - i) for i, c in enumerate(self.chunks[:n])]


def judge_by(numbers):
    def judge(question, texts):
        judge.calls.append((question, list(texts)))
        return [numbers.get(t.split(" > ")[0], 0.0) for t in texts]
    judge.calls = []
    return judge


# ---------------- merge_lists ----------------
def test_merge_points_start_at_position_one():
    assert merge_lists([["a", "b"]]) == [("a", pytest.approx(1 / 61)), ("b", pytest.approx(1 / 62))]


def test_merge_adds_points_from_every_list():
    points = dict(merge_lists([["x", "a"], ["a", "y"]]))
    assert points["a"] == pytest.approx(1 / 62 + 1 / 61)


def test_merge_prefers_a_chunk_that_both_lists_like():
    assert merge_lists([["only1", "both"], ["only2", "both"]])[0][0] == "both"


def test_merge_ties_go_to_the_earliest_list():
    assert [i for i, _ in merge_lists([["p"], ["q"]])] == ["p", "q"]


def test_merge_uses_k_and_handles_empty_lists():
    assert merge_lists([["a"], []], k=9) == [("a", pytest.approx(0.1))]
    assert merge_lists([]) == []


# ---------------- second_look ----------------
def test_second_look_puts_the_highest_number_first():
    got = second_look("q", [chunk("a"), chunk("b"), chunk("c")], judge_by({"a": -3, "b": 5, "c": 1}))
    assert [c.id for c in got] == ["b", "c", "a"]


def test_second_look_keeps_only_the_best():
    got = second_look("q", [chunk(n) for n in "abcd"], judge_by({"d": 9, "a": 1}), keep=2)
    assert [c.id for c in got] == ["d", "a"]


def test_second_look_shows_the_judge_the_question_and_the_full_text():
    judge, c = judge_by({}), chunk("a", "the body")
    second_look("my question", [c], judge)
    assert judge.calls == [("my question", [c.index_text()])]


def test_second_look_keeps_the_old_order_for_equal_numbers():
    assert [c.id for c in second_look("q", [chunk(n) for n in "cab"], judge_by({}))] == ["c", "a", "b"]


def test_second_look_with_no_chunks_does_not_call_the_judge():
    judge = judge_by({})
    assert second_look("q", [], judge) == [] and judge.calls == []


# ---------------- better_search ----------------
def test_better_search_asks_both_searches_for_how_many():
    a, b = Search("abc"), Search("cde")
    better_search("q", a, b, judge_by({}), how_many=2)
    assert a.asked == [("q", 2)] and b.asked == [("q", 2)]


def test_better_search_can_bring_up_a_low_result():
    got = better_search("q", Search("abc"), Search("bcd"), judge_by({"d": 10}), how_many=4)
    assert got[0].id == "d"


def test_better_search_judges_each_chunk_once_and_at_most_how_many():
    judge = judge_by({})
    better_search("q", Search("abcdef"), Search("abcxyz"), judge, how_many=6)
    texts = judge.calls[0][1]
    assert len(judge.calls) == 1 and len(texts) == 6 and len(set(texts)) == 6


def test_better_search_returns_keep_chunks():
    got = better_search("q", Search("abcdef"), Search("ghijkl"), judge_by({}), how_many=6, keep=3)
    assert len(got) == 3 and all(isinstance(c, Chunk) for c in got)
