import _path  # noqa: F401
from tutor.retrieval.bm25 import BM25

docs = [
    "dijkstra shortest path non negative weights".split(),                 # D1, length 6
    "bellman ford shortest path negative weights negative cycles".split(), # D2, length 8
    "segment tree range sum query".split(),                                # D3, length 5
]
bm = BM25(k1=1.5, b=0.75).fit(docs)

print("N =", bm.N, " avgdl =", round(bm.avgdl, 3), " doc_lens =", bm.doc_lens.tolist())
for w in ["negative", "weights", "dijkstra"]:
    print(f"df({w}) = {bm.df[w]}   idf({w}) = {bm.idf[w]:.3f}")
print("length part k1*(1-b+b*len/avgdl):", [round(float(x), 3) for x in bm.norm])
print("scores:", [round(float(x), 3) for x in bm.score(["negative", "weights"])])