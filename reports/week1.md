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
- Levels completed per task (e.g. T0: 1-2-3, T1: 1-2, ...): T0: 1-2-3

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
    wavelet tree answer listed `rangeMode` at O(log σ), which I suspect is wrong but did
    not verify against a source. Several answers were truncated by the token limit.
- What changing the system prompt did: The tutor prompt ("first-year student, one small
  example, max 5 sentences") gave exactly 5 sentences with one correct worked example. The
  pirate prompt changed only the tone, and with no constraints the answer became long
  (headers, table, two code examples) and got cut off. So the system prompt controls style,
  length and format, not the underlying knowledge, which is why in Task 5 it will be what
  forces the model to use our sources.
- *(Level 3)* average latency, tokens per call, temperature experiment:
  - Retries: up to 3 attempts with exponential backoff (5s, 10s, 20s), re-raising after the
    last one. Not tested against a live failure. It retries on every exception, including
    401/404 that can never succeed.
  - Logging: each call appends model, latency and token counts to `LOG`; `summary()` prints
    the totals.
  - Over 6 short calls: 0.90 s average latency; 498 prompt + 822 completion = 1320 tokens
    (about 83 prompt and 137 completion per call).
  - Temperature (same question, 3 runs each): at 0 all three answers were word-for-word
    identical. At 1.0 all three differed, and one changed the content (it described how
    the stack is built and used "non-increasing/non-decreasing"). We use 0 for experiments
    so differences between runs come from what we changed and not from random sampling.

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
- Queries where BM25 worked / failed, and why:
- *(Level 3)* speed before/after, library comparison, best k1/b:

## Task 3: Embeddings
| query | BM25 good? | embeddings good? |
|---|---|---|
| | | |

- When does each win, in your own words?
- *(Level 3)* cache, model comparison:

## Task 4: Benchmark and evaluation
**All questions:**

| retriever | recall@1 | recall@3 | recall@5 | recall@10 | mrr |
|---|---|---|---|---|---|
| bm25 | | | | | |
| dense | | | | | |

**My 10 questions:** (same table)

**5 failures analyzed:**
1.
2.
3.
4.
5.

*(Level 3)* experiment tables (chunking, k1/b, models, hybrid), failure categories with counts, and your recommendation:

## Task 5: RAG with citations
- Summary line from `compare_baseline.py`:
- RAG clearly better (question + why):
- Plain LLM better or equal (question + why):
- RAG failed (question + why):
- *(Level 3)* refusal rate on unanswerable questions, citation faithfulness (x/10), prompt experiments:

## Reflection
- The most surprising thing this week:
- What still feels fuzzy:
- 3 questions for my mentor:
  1.
  2.
  3.