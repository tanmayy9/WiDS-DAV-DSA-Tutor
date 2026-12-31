# Finding the right page

Goes with [Task 1](../tasks/task1_better_search.md).

In Week 1 you built two searches: keyword search (BM25) and meaning search (embeddings). This week you join them, then take a second look at the best results. The links explain how the two methods work. These notes cover what happened when we used them on our own pages.

**Watch first:** [Hybrid Retrieval & Reranking for RAG Systems](https://www.youtube.com/watch?v=PP49RulTXp8) (Engineering Insider). It covers the same two steps: joining the lists is your `merge_lists`, and re-ranking is your `second_look`.

## 1. Our two searches miss different things

This is where the first result from the right article came, for two of the mentors' questions:

| Question | Keyword search | Meaning search |
|---|---|---|
| "How can I tell if the nodes of a graph can be painted with two colours...?" | 6th | 1st |
| "What is the cheapest way to build roads so that every city is connected...?" | 1st | 5th |

The first student never says "bipartite", so keyword search has little to go on. In the second, the question shares its words with the right article.

## 2. Joining the lists

For the two colours question, the top keyword score was 23.89 and the top meaning score was 0.53. Added together, the keyword score would decide everything. So `merge_lists` ignores the scores and uses positions: `1 / (60 + position)` points from each list a chunk appears in.

| Chunk | Keyword position | Meaning position | Points |
|---|---|---|---|
| The one about bipartite graphs (the right one) | 6th | 1st | 0.0152 + 0.0164 = 0.0315 |
| The one keyword search liked best | 1st | 17th | 0.0164 + 0.0130 = 0.0294 |

If you wrote `reciprocal_rank_fusion` in Week 1, this is the same function.

Here are our results on the mentors' 30 questions. Each number is the share of the right articles that were found, averaged over the questions.

| Search | In the top 5 | In the top 10 | In the top 30 |
|---|---|---|---|
| Keyword | 0.56 | 0.65 | 0.83 |
| Meaning | 0.66 | 0.86 | 0.94 |
| Joined, 10 results from each | 0.65 | 0.79 | 0.89 |
| Joined, 30 results from each | 0.70 | 0.83 | 0.94 |

Compare 0.70 with 0.94 in the last row. The right page is usually among the first 30, but often too far down for the tutor to use it. The second look tries to fix that.

## 3. The second look didn't help us

A second model reads the question together with each chunk and scores how well they match. This is what happened with 30 chunks, on the same 30 questions:

| | In the top 5 | Extra time per question |
|---|---|---|
| Joined | 0.70 | |
| Joined, then the second look | 0.68 | about 1.4 seconds |

It moved some pages up and others down:

| Question about | Before the second look | After |
|---|---|---|
| matching workers to jobs | 15th | 6th |
| ordering tasks that depend on each other | 6th | 13th |

One possible reason is that this model learned from ordinary web searches, not from articles about algorithms. We haven't tested that.

## 4. Before you choose `HOW_MANY`

- The second look can only re-order what it is given. A page that isn't in the first `HOW_MANY` can't be rescued.
- It reads every chunk again for every question, so its time grows with `HOW_MANY`. We have about 1,100 chunks in total.
- A bigger number did not always give us a better score.
- One question moves the score by about 0.03, so very close scores don't settle it.

Your numbers may differ from ours. Use your own table in the report.

## Links

- (Read this) [Rerankers and two-stage retrieval](https://www.pinecone.io/learn/series/rag/rerankers/), Pinecone. How the second look works, and why it comes after a fast search.
- (Read this for question 3 of the report) [Reciprocal rank fusion](https://redis.io/blog/reciprocal-rank-fusion/), Redis. Why adding scores goes wrong, with a worked example.
- (Optional) [Retrieve and re-rank](https://sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html), Sentence Transformers. The library we use for the second look.
