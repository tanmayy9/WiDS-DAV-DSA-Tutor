from sentence_transformers import SentenceTransformer
from tutor.retrieval.dense import cosine_similarity

m = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
pairs = [
    ("shortest route when roads have costs", "Dijkstra's algorithm"),
    ("shortest route when roads have costs", "segment tree"),
    ("undo the most recent action first", "stack"),           # no common words
    ("group friends into connected circles", "disjoint set union"),
    ("avoid solving the same subproblem twice", "memoization"),
]
for a, b in pairs:
    va, vb = m.encode([a, b])
    print(f"{cosine_similarity(va, vb):.3f}  {a}  <->  {b}")