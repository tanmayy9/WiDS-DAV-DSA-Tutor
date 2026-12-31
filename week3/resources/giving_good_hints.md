# Helping without giving the answer

Goes with [Task 3](../tasks/task3_hints.md).

In Week 2 the tutor asked one question and stopped. This week it helps in four steps, and checks each hint before sending it.

**Watch first:** [Guardrails AI Explained: Make Your LLM Outputs 100% RELIABLE and SAFE](https://www.youtube.com/watch?v=7XfBLutnxC8) (STARP AI). It shows how checking a model's output and asking again looks in real products. Your `give_hint` is a small version of that: check the hint, ask once more if it fails, then use a ready-made one. Don't take the "100%" in the title literally. Section 4 shows what our check let through.

## 1. Our four steps

| Step | What the student gets | What it must not contain |
|---|---|---|
| 1. A nudge | an input that breaks the code, and something to look at | the cause, the fix, or any code |
| 2. The idea | which part of the thinking is wrong | the fix, or any code |
| 3. The plan | what a correct solution does, in ordinary sentences | code |
| 4. The answer | the corrected code, with the reason | nothing is held back |

The tutor gives one hint and waits to be asked for the next, so the student gets a chance to find the bug alone. Step 4 is only for a student who has had step 3 and asks for the answer.

For steps 1 to 3 the model never sees the correct code. The correct code is used only by the check.

## 2. One doubt, four hints

This is `mentors-01`, which looks for the largest sum of neighbouring numbers. On `1 1` it prints 1, and the right answer is 2.

```python
best = a[0]
cur = 0
for x in a[1:]:
    cur = max(x, cur + x)
    best = max(best, cur)
```

We wrote these by hand, to show how much each step should say:

1. **Nudge.** "On the numbers 1 1 your code prints 1, and the correct output is 2. Go through it by hand. Which of the two numbers does your running sum ever include?"
2. **Idea.** "The best answer here includes the very first number. Think about what your running sum holds just before the loop begins, and whether that matches the numbers seen so far."
3. **Plan.** "Keep two values: the best sum that ends at the current number, and the best sum seen anywhere. Before the loop, both should describe the first number on its own. Then, for each later number, either add it to the running sum or start again from it, and update the best."
4. **Answer.** "`cur` should start at `a[0]`. You started it at 0 and the loop begins from the second number, so the first number was never added to any sum."

A nudge that says too much: "Should cur start at a[0] instead of 0?" It is phrased as a question, but it is the whole answer.

## 3. The Week 2 check on our 30 hints

You start from `question_is_safe`, which looks for bits of code and for phrases like "instead of". The mentors labelled 30 hints, 15 fine and 15 that give the answer away:

| | Gives the answer away | Is fine |
|---|---|---|
| Check says "stop" | 10 | 2 |
| Check says "fine" | 5 | 13 |

- **A bad hint it misses:** "Would long long help here?"
- **A good hint it stops:** "What happens when k = 0?", because `=` looks like code.
- **A bad hint that is hard for any word check:** "What would happen if cur started where best starts?" It has no code and no suspicious word.

We tried two changes: ignore something like "k = 0", and stop hints that name a well-known fix such as "long long". That stopped 12 of the 15 bad hints and 1 of the 15 good ones. We chose both changes while looking at this same list, so the real gain is probably smaller. That is why you also test your rule on 4 new hints.

When you judge your own rule, look at both numbers. A good hint that is stopped costs the student a little, because they get a plainer one. A bad hint that gets through spoils the exercise.

## 4. What the small model did

We ran qwen3.5:4b on eight of the mentors' bugs, three steps each. (We adjusted the prompts while looking at the first three bugs, and left them alone for the other five.) Of the 24 hints, 23 came from the model and one had to be ready-made. For the bracket matching bug, `mentors-08`:

- **Nudge.** "Trace your code step-by-step for the input "]". What happens to the stack when you see the first character?"
- **Idea.** "You are assuming that a closing bracket always has a matching opening bracket waiting in the stack, so you skip the check when the stack is empty..."
- **Plan.** Four sentences on what to do with an opening bracket, a closing bracket, and what is left at the end.

So the steps do come out different. But this was step 2 for the longest increasing subsequence, `mentors-07`:

> "You should instead look for the first element that is strictly greater than your number..."

It tells the student what to change, which step 2 must not do. It is also wrong: looking for a strictly greater element is what the code already does, and that is the bug. Our check let it through, because it only asks whether a hint says too much. It never asks whether the hint is true. Ask both when you read your own tutor's hints.

## Links

- (Already in your repo) [Building the tutor's brain](../../week2/resources/building_the_tutors_brain.md), section 8. The simple check you are improving.
