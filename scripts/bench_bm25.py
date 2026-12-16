import _path  # noqa: F401
import time
import numpy as np
from rank_bm25 import BM25Okapi

from tutor.corpus import load_corpus
from tutor.retrieval.bm25 import BM25, tokenize

chunks = load_corpus()
docs = [tokenize(c.index_text()) for c in chunks]
print("chunks:", len(chunks))

mine = BM25().fit(docs)
lib = BM25Okapi(docs)

queries = [
    "fenwick tree prefix sum",
    "how do I order tasks so each comes after the ones it depends on",
    "can I paint a graph with two colours",
    "shortest path in a weighted graph",
    "binary search on a sorted array",
]


def matched(q, chunk):
    return sorted(set(tokenize(q)) & set(tokenize(chunk.index_text())))


# 1) Speed: slow loop vs numpy
for fn in (mine.score_slow, mine.score):
    t0 = time.perf_counter()
    for _ in range(50):
        for q in queries:
            fn(tokenize(q))
    print(f"{fn.__name__:10s} {(time.perf_counter() - t0) / (50 * len(queries)) * 1000:.3f} ms/query")

# 2) Both of mine agree
for q in queries:
    t = tokenize(q)
    assert np.allclose(mine.score(t), mine.score_slow(t))
print("score and score_slow agree")

# 3) Mine vs rank-bm25, plus matched words for my top hits
for q in queries:
    t = tokenize(q)
    my_top = [i for i, _ in mine.top_k(t, 5)]
    lib_top = [int(i) for i in np.argsort(-lib.get_scores(t), kind="stable")[:5]]
    print("\nQ:", q)
    print("  mine:", [chunks[i].id for i in my_top])
    print("  lib: ", [chunks[i].id for i in lib_top])
    for i in my_top:
        print("   matched in", chunks[i].id, "->", matched(q, chunks[i]))