# Task 1: Better search

**Time:** about 2.5 hours
**You edit:** `tutor/retrieval/better_search.py`
**Check your work:** `pytest tests/week3/test_task1_search.py -v`
**Marks:** 10
**Read first:** [Finding the right page](../resources/better_search.md)

Your Week 1 tutor can search by words or by meaning. In this task it does both, then takes a second look at the best results before choosing five.

Joining the two lists is a short step you may already have from Week 1. The new work is the second look, and deciding how many results it should get.

## Step 1: See the problem yourself

Run the same question through both of your Week 1 searches:

```bash
python scripts/search.py "can I paint a graph with two colours" --retriever bm25
python scripts/search.py "can I paint a graph with two colours" --retriever dense
```

You can also see all four versions for one question once your functions are written: `python scripts/compare_search.py --question "..."`.

Then try two questions of your own. Find one where the two searches disagree, and write it down for your report.

If your Week 1 searches don't work, or the models won't download, add `--saved` to the command in Step 3. It uses the mentors' saved result lists, and you lose no marks. For question 1 of the report, use the mentor questions in `week3/saved_results/search_lists.json`.

## Step 2: Write three functions

**`merge_lists(lists, k=60)`** (from Week 1)
If you wrote `reciprocal_rank_fusion` in Week 1, copy it here and move on. If you skipped it, it is about 8 lines.

It takes several lists of chunk ids, best first. Gives each id `1 / (k + position)` points for every list it appears in, with positions starting at 1. Returns `(id, points)` pairs, most points first. If two ids have the same points, the one that appeared first in the earliest list goes first.

**`second_look(question, chunks, judge, keep=5)`**
`judge(question, texts)` is given to you. It returns one number per text, and a higher number means a better match. Give it the question and the chunks' text, sort the chunks by their numbers, and return the best `keep`. If `chunks` is empty, return an empty list without calling the judge.

**`better_search(question, by_words, by_meaning, judge, how_many=30, keep=5)`**
Puts it together. Get `how_many` results from each search, merge them, take the first `how_many` of the merged list, and give those to `second_look`.

The tests use a small pretend judge, so they run quickly and don't download anything.

## Step 3: Measure it

```bash
python scripts/compare_search.py --how-many 30
```

This runs four versions on the class questions (30 from the mentors, plus any that students have added): words only, meaning only, both joined, and both joined with the second look. It prints how often the right article is in the top 5, how high it is on average, and the seconds per question. The table is saved in `reports/tables/week3_search.md`.

The first run downloads the model for the second look, so do it on a good connection.

## Step 4: Make your choice

Run the last command again with `--how-many` set to 10, 20 and 50. Pick the number you want your tutor to use and set it as `HOW_MANY` at the top of your file.

You will explain your choice in the report, using the numbers from your own table, including the time.

## Marks

| | Marks |
|---|---|
| Tests pass (part marks for some of them) | 6 |
| Your choice of `HOW_MANY`, explained with your own numbers (question 2 below) | 2 |
| Questions 3 and 4 below, 1 mark each | 2 |

A second look that didn't improve your results loses no marks.

## Questions for your report

These are the same questions as in the report template. Answer in full sentences, in your own words. A short paragraph each is enough.

1. Which question made your two Week 1 searches disagree? Why do you think each search ranked the pages the way it did? (no marks)
2. What did you set `HOW_MANY` to, and why? Use the scores and the seconds per question from your own table. If the numbers were too close to call, how did you decide? (2 marks)
3. We join the lists by position. Another way is to squeeze both sets of scores into the range 0 to 1 and add them. What could go wrong with that if one chunk has a much higher keyword score than all the others? (1 mark)
4. Why do we search first and only then take the second look, when we could skip the search and give the second look every chunk? Use your own seconds per question to work out roughly how long all 1,100 chunks would take. (1 mark)

## If you get stuck

| What you see | What to try |
|---|---|
| The top result has the lowest number | You sorted the wrong way round. Highest goes first. |
| One search seems to be ignored | You are probably adding scores. Use positions. |
| Every question takes many seconds | Check that you send at most `how_many` chunks to the judge, not the whole corpus. |
| The right page never appears, even with the second look | Look at the merged list. If it isn't there, the second look can't find it. |

## If you want more (no marks)

Look at your top 5 for a few questions. Often two or three of them come from the same article. Keep only the best chunk of each article and measure again. What happens to the top 5?

Find a question where the second look made things worse. Read the chunks it preferred. Can you see why it liked them?
