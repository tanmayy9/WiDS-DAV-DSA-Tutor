# Week 3: Make the tutor a better teacher

In Week 1 the tutor learned to look things up. In Week 2 it learned to run code and find what breaks it. So it can find the problem. But finding the problem is only half of teaching.

This week it learns to understand what a student is asking, find a more useful page, and help without handing over the answer.

## An example

A student writes: "My Kadane solution passes both samples but fails a hidden test. What case am I missing?"

By the end of the week, your tutor will:

1. notice that this is a "fails a hidden test" doubt, so it looks for a small input that breaks the code
2. find one: on `1 1` the code prints 1, and the answer is 2
3. say something like "Go through it by hand. Which of the two numbers does your running sum ever include?"
4. wait, and say a little more only if the student asks
5. search the notes in two ways at once when the student wants to read about it

## The tasks

| Task | What you do | Notes to read first | Rough time | Marks |
|---|---|---|---|---|
| [1. Better search](tasks/task1_better_search.md) | Use both Week 1 searches together, then take a second look at the best results | [Finding the right page](resources/better_search.md) | 2.5 hours | 10 |
| [2. What kind of doubt is it?](tasks/task2_doubt_sorter.md) | Sort a doubt into one of seven kinds, so the tutor knows what to do first | [Understanding what the student is asking](resources/understanding_the_doubt.md) | 3 hours | 10 |
| [3. Hints, not answers](tasks/task3_hints.md) | Give help in small steps, and check that no hint says too much | [Helping without giving the answer](resources/giving_good_hints.md) | 4 hours | 10 |
| [4. What actually helped?](tasks/task4_what_helped.md) | Switch off one part at a time and compare | [Which part actually helped?](resources/what_helped.md) | 1 hour | 10 |

The times are only a rough guide, and reading the notes is extra. Take as long as you need.

This is a lighter week than the last one. There are four tasks, not six, and the last one has no code to write.

There is one new thing. Tasks 1, 2 and 3 each have a decision that is yours to make. We don't have a right answer in mind. We want to see that you tried something, looked at your numbers and had a reason. The report also asks why some things were built the way they were, so notice the reasons as you go.

The due date will be announced in the group. Tasks 1, 2 and 3 can be done in any order. Task 4 comes last, because it compares the parts you built.

## Before you start

1. **Get the Week 3 files.** On your fork's GitHub page press **Sync fork**, then **Update branch**. On your laptop, run `git pull`. Don't fork or clone again. If GitHub offers to "discard commits", don't press it: follow [these steps from Week 2](../week2/README.md#how-to-submit).
2. **There is nothing new to install.** The model for the second look in Task 1 downloads by itself the first time you use it.
3. **Didn't finish an earlier week?** You can still do this one.
   - Tasks 2 and 3 don't need your earlier code.
   - Task 1 uses your Week 1 searches. If they don't work, add `--saved` and the script uses the mentors' saved lists.
   - Task 4 uses your Week 1 searches and your Week 2 tools. If they don't work, use `--saved`.
4. **No model on your laptop?** Every task can be done without one, for full marks.

## How it is marked

The week is worth 40 marks.

| | Tasks 1, 2 and 3 (each) | Task 4 |
|---|---|---|
| Work we can check | 6 for the tests | 6 for the full table and your settings |
| Your choice | 2 for what you chose and why | |
| Your reasoning | 2 for the two questions about why it is built this way | 4 for the four questions in the report |

- Tests are marked in proportion. If half of them pass, you get 3 of the 6.
- You don't lose marks because an idea didn't improve the tutor. Show us the numbers and tell us what you think happened.
- The template shows the marks for each question. A few have no marks: they lead into the next ones, or help us fix the course.
- You can use AI to understand an idea or an error message. Write the code yourself and type the report yourself.

## What to hand in

Everything goes in your own fork, the same one as before. When you finish, it should have:

```
tutor/retrieval/better_search.py             Task 1
tutor/doubt_sorter.py                        Task 2
benchmark/doubt_set/<your-github-name>.jsonl    Task 2, your 5 doubts
tutor/hints.py                               Task 3
reports/tables/                              the tables from all four tasks
reports/week3.md                             your report
```

Start the report by copying [the template](report_template.md) to `reports/week3.md`.

Don't rename files or functions, and don't edit anything in `tests/`. Push after each task if you can, so we can help early. When everything is in, fill in the Week 3 form with the link to your fork.

## Are you done?

- [ ] `pytest tests/week3 -v` passes, or you know which tests fail and why
- [ ] your tables are in `reports/tables/`
- [ ] your 5 doubts are in `benchmark/doubt_set/`
- [ ] your report explains your choice and answers all the questions for each task
- [ ] you wrote your Task 4 guesses before you ran it
- [ ] the form is filled in

## Words you will see elsewhere

We used everyday names this week. If you read other articles or talk about this in an interview, these are the usual ones:

| We say | Others say |
|---|---|
| using both searches together | hybrid search |
| adding up points for each position | reciprocal rank fusion (RRF) |
| the second look | re-ranking, with a cross-encoder |
| sorting the doubt | routing, or intent classification |
| hints in four steps | hint ladder |
| checking that a hint doesn't say too much | leak guard, or guardrail |
| switching off one part at a time | ablation study |

## Next week

In Week 4 the tutor starts to remember which topics a student finds hard, shows what the code does step by step, and gets a proper page to use it on.
