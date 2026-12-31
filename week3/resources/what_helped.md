# Which part actually helped?

Goes with [Task 4](../tasks/task4_what_helped.md).

You added four parts to the tutor this week. To see what each one does, start with everything on, switch off one part, measure, and switch it back on. This is called an ablation study.

**Watch first:** [What Is an Ablation Study in Machine Learning?](https://www.youtube.com/watch?v=ki7YdTuFbe0) (bestAIweb). It explains the general idea. `switch_off.py` does the same thing to our tutor, with one row for each part it switches off.

## 1. Which number belongs to which part

| Part | What to look at |
|---|---|
| Joining the two searches | right pages in the top 5 |
| The second look | right pages in the top 5 |
| The doubt sorter | time taken to find the problem, and problems found |
| The hint check | bad hints that got through, and good hints that were stopped |

If you switch off the hint check and look at the search score, nothing moves. That says nothing about the hint check.

## 2. What we got

**The second look: no benefit.** The top 5 score was 0.70 without it and 0.68 with it, and it added about 1.4 seconds per question. That gap is smaller than one question, so we can't say it made the search worse. We can say it cost time and we saw no gain.

**The doubt sorter: faster, but no extra bugs.** It found 11 of 11 problems with and without sorting. The total time was 81 seconds with it and 112 without. If we had looked only at the problems found, we would have thrown it away.

**The hint check: useful, with a cost.** The Week 2 check stops 10 of the 15 bad hints, and also 2 of the 15 good ones. With no check, all 30 go out.

Your numbers will differ, because your laptop, your `HOW_MANY` and your own rules are different. Write about yours.

## 3. Before you write your answers

- **Small differences.** There are 30 mentor questions for search, so one question is worth about 0.03. The sorter was tested on 11 real problems and the check on 30 hints. If a result depends on one or two examples, say so.
- **Same conditions.** Don't change your code, `HOW_MANY` or laptop halfway through. If you do, start the table again.
- **Parts depend on each other.** The second look only re-orders what the search before it found. Keep that in mind for question 3.
- **"It didn't help" is a good answer.** It loses no marks. Say "on these 30 questions", not "this proves".

## Links

- (Read this) [What is an ablation study?](https://www.baeldung.com/cs/ml-ablation-study), Baeldung. Short, and explains where the odd name comes from.
- (Already in your repo) [Measuring the tutor honestly](../../week2/resources/measuring_the_tutor.md), section 6, on fair comparisons.
