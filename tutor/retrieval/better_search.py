"""Week 3, Task 1: better search.

You write three functions:
    merge_lists     join several ranked lists by position (Week 1's reciprocal_rank_fusion)
    second_look     re-order a few chunks with a slower, more careful model
    better_search   put both together

The notes for this task are in week3/resources/better_search.md.
"""
from __future__ import annotations

from typing import Callable

# How many chunks go to the second look. You choose this number in Step 4 of the task.
HOW_MANY = 30

JUDGE_MODEL = "cross-encoder/ms-marco-MiniLM-L6-v2"


# ----------------------------------------------------------------------------
# You write: merge_lists
# ----------------------------------------------------------------------------
def merge_lists(lists: list[list[str]], k: int = 60) -> list[tuple[str, float]]:
    """Join several lists of chunk ids (each one best first) into a single list.

    In every list it appears in, an id gets 1 / (k + position) points. Positions start at 1.
    Return (id, points) pairs, most points first. If two ids have the same points, the one that
    appeared first in the earliest list goes first.

    This is reciprocal_rank_fusion from Week 1, Task 3. If you wrote it there, copy it.
    """
    # TODO (Week 3 Task 1)
    raise NotImplementedError("Week 3 Task 1: merge_lists")


# ----------------------------------------------------------------------------
# You write: second_look
# ----------------------------------------------------------------------------
def second_look(question: str, chunks: list, judge: Callable[[str, list[str]], list[float]],
                keep: int = 5) -> list:
    """Return the best `keep` chunks, best first, according to the judge.

    judge(question, texts) returns one number per text. Higher means a better match.
    Give it chunk.index_text() for every chunk (title, section and text together).
    If two chunks get the same number, keep them in the order they came in.
    If chunks is empty, return [] without calling the judge.
    """
    # TODO (Week 3 Task 1)
    raise NotImplementedError("Week 3 Task 1: second_look")


# ----------------------------------------------------------------------------
# You write: better_search
# ----------------------------------------------------------------------------
def better_search(question: str, by_words, by_meaning, judge, how_many: int = HOW_MANY,
                  keep: int = 5) -> list:
    """Search both ways, join the lists, take a second look. Returns up to `keep` chunks.

    by_words and by_meaning are your Week 1 searches. by_words.search(question, n) returns
    [(chunk, score), ...], best first, and by_meaning.search works the same way.

    1. Get how_many results from each search.
    2. Join the two lists of chunk ids with merge_lists.
    3. Take the first how_many ids of the joined list and turn them back into chunks.
       (Keep a dictionary from id to chunk while you do step 1.)
    4. Return second_look(question, those chunks, judge, keep).
    """
    # TODO (Week 3 Task 1)
    raise NotImplementedError("Week 3 Task 1: better_search")


# ----------------------------------------------------------------------------
# Given: the judge
# ----------------------------------------------------------------------------
def load_judge(model_name: str = JUDGE_MODEL):
    """The model for the second look. It downloads by itself the first time (about 90 MB)."""
    from sentence_transformers import CrossEncoder
    model = CrossEncoder(model_name)

    def judge(question: str, texts: list[str]) -> list[float]:
        return [float(x) for x in model.predict([(question, t) for t in texts])]
    return judge
