# Week 1 Report: Tanmay Dhule (tanmayy9)

> Copy this file to `reports/week1.md` and fill it in. Short and honest beats long and polished.
> Tables and numbers are great; "I'm not sure why" is a perfectly good answer if you explain what you tried.

## Setup
- LLM provider and model: Groq (free tier), `openai/gpt-oss-120b`. My first choice,
  `llama-3.3-70b-versatile`, returned a 404 (model does not exist or no access), so I listed
  the models available to my key with `client.models.list()` and picked the largest general
  chat model. gpt-oss models spend part of `max_tokens` on hidden reasoning, so with the
  default of 800 some answers came back empty or cut off; I raised the default to 2000.
- Embedding model:
- Levels completed per task (e.g. T0: 1-2-3, T1: 1-2, ...): T0: 1-2-3, T2: 1-2-3 (k1/b tuning in Level 3 is waiting for the Task 4 questions)

## Task 0: First LLM call
- Best hallucination caught (question / LLM answer / correct answer / why it went wrong):
  - **Question:** "Can Dijkstra's algorithm handle negative edge weights if there are no
    negative cycles?"
  - **LLM answer:** No (the standard answer), but its supporting counterexample was
    s→a = 2, a→t = 2, s→t = -3, claiming Dijkstra may output wrong distances or even miss
    a reachable vertex.
  - **Correct answer:** The conclusion is right, but the example does not break Dijkstra.
    Tracing it, Dijkstra pops s, sets a = 2 and t = -3, pops t, then pops a and finds
    2 + 2 = 4, which does not improve t, so every distance is correct. A valid
    counterexample is s→a = 2, s→b = 3, b→a = -2: Dijkstra settles a at 2 before it finds
    the path s→b→a of length 1, and never revisits a. So standard Dijkstra can give wrong
    distances with negative edges even without a negative cycle.
  - **Why it went wrong:** The model recalled the correct conclusion from training data, but
    when it had to build a concrete example it generated a plausible-looking one without
    executing the algorithm. A tutor would be risky here, since a student would trust the
    faulty example along with the correct conclusion.
  - **Other issues:** DSU with path compression only was called Θ(log n), a confident
    simplification (the exact bound depends on the ratio of operations to elements). The
    wavelet tree answer listed `rangeMode` at O(log σ), which wrong and correct answer is There is no general \(O(\log \sigma)\) range-mode guarantee for a standard wavelet tree. Additional data structures or specialized algorithms are needed for efficient range-mode queries.Simply saying "with extra tricks" is insufficient because it does not specify the additional structure or its complexity. Several answers were truncated by the token limit.
- What changing the system prompt did: The tutor prompt ("first-year student, one small
  example, max 5 sentences") gave exactly 5 sentences with one correct worked example. The
  pirate prompt changed only the tone, and with no constraints the answer became long
  (headers, table, two code examples) and got cut off. So the system prompt controls style,
  length and format, not the underlying knowledge, which is why in Task 5 it will be what
  forces the model to use our sources.


## Task 1: Corpus and chunking
| | fixed-size (1000/100) | heading-based (headings only) | heading-based (final, min 300 / max 2500) |
|---|---|---|---|
| articles | 164 | 164 | 164 |
| chunks | 1858 | 1048 | 1124 |
| min / median / max size (chars) | 108 / 1000 / 1000 | 31 / 966 / 15775 | 62 / 1193 / 7061 |
| chunks under 300 chars | 34 | 132 | 16 |
| chunks over 2500 chars | 0 | 152 | 16 |

The final corpus is close to the mentors' reference (about 1,100 chunks, median about 1,200).

- A badly cut fixed-size chunk and why it would hurt search: The first chunk of
  `graph/dijkstra.md` starts with the title and the introduction, runs across the
  `## Algorithm` heading, and stops mid-sentence and mid-formula at "for each vertex $v".
  It mixes two topics (what the problem is, and how the algorithm works), so a query about
  how Dijkstra works matches it only through a fragment, and the rest of the sentence that
  defines d[v] sits in the next chunk. The chunk also has no section label, so search has
  nothing to tell it which part of the article it came from.
- One design decision you made, and why: Code blocks are never split. Without the size
  rules, 152 chunks were over 2500 characters (max 15,775) and 132 were under 300. With
  merging (min 300) and splitting only between paragraphs (max 2500), those dropped to 16
  and 16. The 16 that remain over 2500 are single code blocks that would be unreadable if
  cut in half, and a chunk with half a function in it would be worse for the LLM in Task 5
  than one long chunk. The cost is a few oversized chunks (max 7,061).

## Task 2: BM25
- Worked example result (your scores for "negative weights"):
  - Level 1 and Level 2 tests pass (2/2 and 8/8). The Level 2 tests compare my numbers with a
    slow, obvious version of the formula to many decimal places.
  - 3-document example from Retrieval 101 (D1 length 6, D2 length 8, D3 length 5; N = 3,
    avgdl = 6.333, k1 = 1.5, b = 0.75), query "negative weights". Code output:
    `score(["negative", "weights"])` = **[0.963, 1.039, 0.0]**, which matches the hand
    calculation in the guide.
  - IDFs: df(negative) = 2 and df(weights) = 2, so idf = ln(1 + (3 - 2 + 0.5)/(2 + 0.5)) =
    ln(1.6) = **0.470** for both. For comparison, df(dijkstra) = 1 gives idf = **0.981**,
    so a rarer word counts about twice as much (rule 1).
  - Length part k1 x (1 - b + b x len/avgdl): D1 = 1.441, D2 = 1.796, D3 = 1.263. D2 is
    longer, so its number is bigger and its score is held back (rule 3).
  - Scores: D1 = 0.470 x 1.024 + 0.470 x 1.024 = 0.963; D2 = 0.470 x 1.317 + 0.470 x 0.894
    = 1.039; D3 = 0.0 because it contains neither query word. D2 says "negative" twice, but
    that gives 1.317 and not 2 x 1.024 = 2.048, which is saturation (rule 2).
- Queries where BM25 worked / failed, and why (1,124 chunks, top 5, matched words checked in code):
  - **Worked: "fenwick tree prefix sum".** All 5 hits come from `data_structures/fenwick.md`.
    "fenwick" is a rare word, so its IDF is high and it pulls in the right article. The top 2
    chunks match all four words (`fenwick, prefix, sum, tree`). The very top chunk is
    "Overview (part 2)" and not the Implementation chunk, which is a small ranking quibble.
  - **Worked: "shortest path in a weighted graph".** The hits are Bellman-Ford,
    Floyd-Warshall, 0-1 BFS and Dijkstra, which are all shortest-path articles. The query uses
    the articles' own words, and 4 of the 5 hits match `graph, path, shortest, weighted`.
    Dijkstra's introduction is only 4th, because the others also match "path", which Dijkstra's
    introduction does not.
  - **Failed: "how do I order tasks so each comes after the ones it depends on".** The right
    answer is topological sorting, and it is not in the top 5. The top hit is
    `knapsack.md#10` (the Practise Problems list), matching only `ones, tasks`: the word
    "tasks" is in the AtCoder URLs (`.../tasks/dp_d`), and my tokenizer splits URLs into
    words. The other hits match only generic words (`each, ones, order, after, comes`), so
    they are noise from geometry, suffix arrays and binary search. The question describes the
    idea in plain English, while the article would say "topological sort" and "DAG", and
    there is no stemming, so "depends" matches nothing.
  - **Failed (partly): "can I paint a graph with two colours".** The right chunk,
    `graph/bipartite-check.md#0`, is only 4th. The first three hits are from
    `tree_painting.md` because "paint" matches literally, but that article is about painting
    the edges of a tree, which is a different meaning of the word. The bipartite chunk
    matches only `graph, two`. "colours" matches nothing, since there is no stemming and the
    article does not say "colour", and the query never says "bipartite".
  - Pattern: BM25 only matches exact words. It works when the query uses the document's own
    vocabulary and goes wrong when the query describes the concept in other words. This is
    what I expect embeddings to fix in Task 3, using these same queries.
- *(Level 3)* speed before/after, library comparison, best k1/b:
  - **Speed** (1,124 chunks, 5 queries x 50 repeats, average per query): the plain-loop
    `score_slow` takes 1.517 ms and the inverted-index NumPy `score` takes 0.028 ms, about
    **54x faster**. The two versions agree (`np.allclose` on all 5 queries) and the tests
    still pass.
  - **Library comparison** (`rank_bm25.BM25Okapi`, same tokens, k1 = 1.5, b = 0.75): on 5
    queries the top 5 are identical for 2 of them (the "order tasks" and "shortest path"
    queries). On the other 3 they differ only slightly: on "binary search" ranks 4 and 5 are
    swapped; on "fenwick tree prefix sum" the library has `fenwick.md#0` 4th and `#10` 5th,
    while mine has `#1` 4th and `#0` 5th; on "paint a graph" the library has
    `tree_painting#2` 3rd and the bipartite chunk 5th, while mine has the bipartite chunk
    4th. The top hit was the same in all 5 queries.
  - **Why they differ:** the TF part is the same formula. The difference is the IDF.
    `BM25Okapi` uses `log((N - df + 0.5) / (df + 0.5))`, which goes **negative for words that
    appear in more than half of the documents**, and the library then replaces negative values
    with a small positive floor (epsilon times the average IDF). My formula
    `ln(1 + (N - df + 0.5) / (df + 0.5))` never goes negative. Both are close for rare words
    and differ most for common ones, which changes how much a word like "tree" or "graph"
    counts and so shuffles close scores. I have not checked which query words in this
    corpus are above the N/2 line.
  - **Which is more sensible:** mine. A word that appears in most chunks should carry
    almost no weight, not a negative weight, and a patch value that depends on the average
    IDF of the whole corpus is an arbitrary extra rule.
  - **Best k1/b:** not done yet. 
  - Here "mine" means the bm25.py which I edited.

## Task 3: Embeddings
Model: `all-MiniLM-L6-v2` (384 dimensions), 1,124 chunks, top 5.

| query | BM25 | embeddings (MiniLM) | hybrid (RRF) |
|---|---|---|---|
| fenwick tree prefix sum | Good: all 5 from `fenwick.md` | Good: all 5 from `fenwick.md` | Good: all 5 from `fenwick.md` |
| order tasks so each comes after its dependencies | Failed: topological sort missing, mostly noise | Failed: job-scheduling articles | Failed: knapsack practice problems, two-machine scheduling, then unrelated chunks |
| paint a graph with two colours | Partly: `bipartite-check#0` only 4th, tree painting above it | Partly: `bipartite-check#3` 4th, but that chunk is only a list of practice links; #1 is tree painting | Best of the three: tree painting still #1, but `bipartite-check#0` and `#1` are 2nd and 3rd |
| find roads whose removal disconnects the network | Good: both bridge articles at #1 and #2 | Good: same two at #1 and #2, and #3 and #4 are related connectivity topics | Both bridge articles #1 and #2, but #3 to #5 are flow-with-demands chunks and a Hungarian algorithm literature list, which are off-topic |
| z function string matching | Partly: `z-function.md` appears, but 2 of 5 hits are `main_lorentz.md`; the "Search the substring" chunk is missing | Good: 4 of 5 from `z-function.md`, "Search the substring" (`#8`) is 2nd | Partly: `main_lorentz#6` is 1st, `#8` drops to 5th |

- **When does each win?**
  - BM25 wins when the query shares distinctive words with the chunk. Query 4 shares
    "removal" and "disconnected" with the bridge article, so BM25 found it without needing
    meaning.
  - Embeddings did better on query 5: the question is about applying the Z-function to
    string matching, and dense ranked the chunk on exactly that application 2nd. BM25 ranked
    chunks that repeat "Z-function" often, whatever they were about.
  - On my two paraphrased queries from Task 2 ("order tasks", "paint a graph"), embeddings
    did not clearly beat BM25. They stayed near the theme but picked the wrong algorithm or
    were pulled towards "paint" and "tasks".
  - Hybrid helped on "paint a graph with two colours" because each retriever ranked a
    different bipartite chunk reasonably high and RRF combined them. It did not fix "order
    tasks", because neither list had topological sort. On queries 4 and 5 it pulled in noise
    that one list ranked deep.
  - This is only 5 queries, so I treat it as a hint; Task 4 has the real numbers.
- **Possible reason for dense misses:** MiniLM reads only about the first 256 tokens of a
  chunk, so long chunks are only partly represented. I have not tested whether this caused
  these misses.
- *(Level 1)* cosine similarity on word pairs:

  | pair | cosine |
  |---|---|
  | "shortest route when roads have costs" and "Dijkstra's algorithm" | 0.514 |
  | "shortest route when roads have costs" and "segment tree" | 0.230 |
  | "undo the most recent action first" and "stack" | 0.048 |
  | "group friends into connected circles" and "disjoint set union" | 0.180 |
  | "avoid solving the same subproblem twice" and "memoization" | 0.172 |

  The shortest-route sentence is closer to Dijkstra than to segment tree (0.514 vs 0.230),
  as expected, even though they share no words. The "undo ... stack" pair scored very low
  (0.048) even though a human would link them, so the model is weaker on short, abstract
  descriptions of an idea. These numbers are small in absolute terms, so they only mean
  something compared with each other.
- *(Level 3)* **Cache:** one dense query with no cache took 64.2 s in total, of which the
  embedding step (18 batches) was about 42 s; with the cache it took 23.8 s. So the cache
  saves the embedding time, about 2.7x faster overall. The remaining 23.8 s is mostly
  starting Python and loading the model, which the cache cannot remove. The cache file name
  is a hash of the model name and chunk text, so changing either one forces a re-embed
  instead of reusing stale vectors.
- **Why rank fusion and not raw scores:** BM25 scores have no fixed upper limit (19.1 in my
  runs), while cosine similarities stay between -1 and 1 (0.53 at best here). Adding them
  would let BM25 dominate, so RRF uses only ranks.

## Task 4: Benchmark and evaluation
**All questions (20):**

| retriever | recall@1 | recall@3 | recall@5 | recall@10 | mrr |
|---|---|---|---|---|---|
| bm25 | 0.32 | 0.53 | 0.55 | 0.62 | 0.52 |
| dense | 0.50 | 0.64 | 0.68 | 0.78 | 0.65 |

**My 10 questions:**

| retriever | recall@1 | recall@3 | recall@5 | recall@10 | mrr |
|---|---|---|---|---|---|
| bm25 | 0.25 | 0.45 | 0.45 | 0.45 | 0.40 |
| dense | 0.50 | 0.65 | 0.65 | 0.80 | 0.58 |

Dense is ahead on every metric. With only 20 questions, I treat the exact gap with caution.
Recall counts the fraction of gold docs found, so a question with several gold articles can
score below 1 even when the top hit is correct.

**5 failures analyzed:**
1. **Order tasks by dependencies (mentors-06), both missed.** The article talks about
   vertices, edges and "topological order", never "tasks". BM25's top chunks matched
   "task/tasks/list" (first gold chunk at rank 11). Dense likely went to job scheduling
   because of the word "tasks". Type: different wording.
2. **Clusters where every node reaches every other (tanmayy9-02), both missed.** The article
   defines "strongly connected components" with "vertices" and formal notation, while I wrote
   "node" and "clusters". BM25 ranked the first gold chunk 37th. Dense returned connected
   components and BFS, likely a similar but wrong topic.
3. **Smallest value in every block of k (tanmayy9-05), both missed.** The article says
   "minimum" and "subarrays of fixed length". My word "block" pulled BM25 to sqrt
   decomposition and sqrt-tree (gold at rank 29). Type: different wording.
4. **Divide then take mod a prime (tanmayy9-06), both missed.** The article is framed as
   "modular multiplicative inverse", not division. BM25 matched "divide/dividing/mod/prime"
   in primality tests (gold at rank 8). Dense returned big-integer chunks, likely because of
   "huge numbers".
5. **Cheapest roads to connect all cities (mentors-08), dense missed.** BM25 ranked
   `mst_prim.md#0` first because it uses the roads and cities example. Dense returned
   geometry chunks and bridge searching, likely drawn by the city wording.

**Observation:** most of these are vocabulary or framing gaps.

*(Level 3)* **Experiment: hybrid (RRF), all 20 questions**

| retriever | recall@1 | recall@3 | recall@5 | recall@10 | mrr |
|---|---|---|---|---|---|
| bm25 | 0.32 | 0.53 | 0.55 | 0.62 | 0.52 |
| dense | 0.50 | 0.64 | 0.68 | 0.78 | 0.65 |
| hybrid | 0.47 | 0.51 | 0.60 | 0.85 | 0.65 |

Hybrid has the best recall@10 but is below dense at recall@3 and @5, with the same MRR.
It finds more of the gold articles somewhere in the top 10, but ranks some of them lower.

**Recommendation (for now):** use dense, since the tutor will use only the top few chunks.
Hybrid could be useful later as a candidate generator for a reranker. A 0.08 gap on 20
questions is small and may not hold on a larger benchmark.

## Setup
- Embedding model: `all-MiniLM-L6-v2` (384 dimensions)
- Levels completed per task: T0: 1-2-3, T1: 1-2, T2: 1-2-3 (k1/b tuning not done),
  T3: 1-2, T4: 1-2 (Level 3: hybrid experiment only), T5: 1-2

## Task 5: RAG with citations
- Summary line from `compare_baseline.py` (BM25, k=5): 10 questions. RAG answers with at
  least one citation: 7/10. Answers citing a source that doesn't exist: 0/10. Answers
  saying "not in my notes": 2/10.

The three examples below are extra questions run with `ask.py` (BM25), not part of the 10.

- **RAG clearly better: "How does the Desopo-Pape algorithm manage its queue, and when
  can it be slow?"** RAG described the three vertex sets, when a vertex goes to the front
  or back of the deque, and the exponential worst case, citing `desopo_pape.md`. The plain
  LLM invented a three-region deque and a "move to front" step, and said the worst case is
  O(V·E). It was long and confident but wrong.
- **Plain LLM better or equal: "How does path compression speed up DSU?"** Both explained
  flattening the tree and the O(α(n)) bound with union by rank/size. RAG was much shorter,
  but one uncited sentence suggests path compression alone gives nearly constant time,
  which is not right (it is O(log n) on average). The plain answer added code and an
  example, with a small slip in the example. I call it a tie.
- **RAG failed: "When should I use a Fenwick tree instead of a segment tree?"** BM25
  retrieved no chunk from `fenwick.md`. The answer said arbitrary intervals need a segment
  tree, but a Fenwick tree handles range sums as prefix(r) - prefix(l-1). The model also
  wrote citations as 【S4】 instead of [S4], so the checker reported no citations. The
  plain LLM was better here.
- *(Level 3)* refusal rate, citation faithfulness, prompt experiments: not done yet.

## Reflection
- The most surprising thing this week: the plain LLM can invent detailed, confident
  pseudocode for a less common algorithm (Desopo-Pape).
- What still feels fuzzy: how to check that a cited source really supports a sentence,
  and why retrieval can miss the most obvious article.
- 3 questions for my mentor:
  1. Should the citation checker also accept other bracket styles such as 【S1】?
  2. How can we measure citation faithfulness without checking every sentence by hand?
  3. Would hybrid retrieval with a reranker be worth trying next?