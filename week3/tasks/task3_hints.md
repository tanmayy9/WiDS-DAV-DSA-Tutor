# Task 3: Give hints, not answers

**Time:** about 4 hours
**You edit:** `tutor/hints.py`
**Check your work:** `pytest tests/week3/test_task3_hints.py -v`
**Marks:** 10
**Read first:** [Helping without giving the answer](../resources/giving_good_hints.md)

In Week 2 the tutor asked one question and stopped. Now a student can ask for more help, and gets a little more each time. Before any hint goes out, the tutor checks that it doesn't say too much.

The four steps are the new part. The check starts from `question_is_safe` in Week 2: you keep its lists and extend it so that it knows which step the hint is for.

## Step 1: Write hints by hand

Look at one bug and the input that breaks it:

```bash
python scripts/show_entry.py mentors-04
```

Write the first three hints for this student yourself: a nudge, the idea, and the plan. Then check your nudge. Cover the code and read only the nudge. If it tells you which line to change, or what to change it to, it says too much, so rewrite it.

Put your three hints in your report. They have no separate marks, but question 4 uses them. Writing them first makes the rest of the task much easier, because you will know what you are asking the model for.

## Step 2: Write three functions

**`next_step(last_step, wants_answer=False)`**
Returns the step to give now. `last_step` is 0 if the student has had no hints yet. Go up by one each time and stay at 3 once you get there. Step 4 is returned only if the student has already had step 3 and `wants_answer` is true. A student who has had step 4 stays at 4.

**`says_too_much(hint, step, student_code="", correct_code="")`**
Returns `True` if the hint should not be sent.

- Step 4: always `False`. The answer is allowed here.
- Steps 1, 2 and 3: `True` if the hint is empty, or if it contains a line from the correct code that is not in the student's code. Ignore lines shorter than 8 characters.
- Steps 1 and 2: also `True` if the hint contains code or words that give the fix. The lists from Week 2 are at the top of the file to start you off.
- Step 1: also `True` if it has no question mark. A nudge should ask something.

**`give_hint(step, facts, chat)`**
Asks the model for a hint for this step, using the prompt in `PROMPTS[step]`. If `says_too_much` says no to it, asks once more and tells the model what was wrong. If the second one is also no good, or there is no model, or the call fails, returns the ready-made hint from `plain_hint(step, facts)`, which is given.

`facts` holds the failing input, the expected answer, what the code printed, and both versions of the code. The correct code is used only for checking. Never put it in the prompt for steps 1 to 3: a model can't give away what it has not seen.

The tests use a pretend model.

## Step 3: Try it

```bash
python scripts/get_hint.py --bug mentors-01 --step 1
python scripts/get_hint.py --bug mentors-01 --step 2
python scripts/get_hint.py --bug mentors-01 --step 3
```

Add `--no-model` if you have no model. Add `--show-stopped` to see the hints your check stopped. Leave out `--step` to get the hints one at a time, the way a student would. Read the three hints as if you were the student. Does each one tell you a little more than the last? Is each one true?

## Step 4: Improve the check and measure it

```bash
python scripts/check_hints.py
```

This runs your check at step 1 on 30 hints that the mentors have labelled. It tells you how many of the 15 bad ones you stopped, how many of the 15 good ones you stopped by mistake, and which ones you got wrong. The Week 2 check stops 10 bad ones and 2 good ones.

Add **one** rule of your own to `says_too_much`. Run the command again and compare. The table is saved in `reports/tables/week3_hints.md`.

If you did the leak check option in the midterm, you may start from that rule. Improve it or replace it, and say which.

Then write 4 new hints of your own, 2 good and 2 bad, and try your rule on them:

```bash
python scripts/check_hints.py --hint "Would a stack help here?"
```

Note both numbers before and after, how your rule did on the 4 new hints, and one bad hint that still gets through. Your report asks about all of these.

## Marks

| | Marks |
|---|---|
| Tests pass (part marks for some of them) | 6 |
| Your rule, with both numbers before and after (question 2 below) | 2 |
| Questions 3 and 4 below, 1 mark each | 2 |

If your rule didn't work and you explain why, you get the 2 marks.

## Questions for your report

These are the same questions as in the report template. Answer in full sentences, in your own words. A short paragraph each is enough.

1. What nudge, idea and plan did you write by hand for `mentors-04`? How did you make sure the nudge doesn't say too much? (no marks, but question 4 uses them)
2. What rule did you add to the check, and why that one? How many bad hints and good hints did the check stop before and after, how did it do on your 4 new hints, and which bad hint still gets through? (2 marks)
3. The model never sees the correct code for steps 1 to 3. How can that make its hints worse, and why do we accept that? (1 mark)
4. Why is the check stricter at step 1 than at step 3? What would happen if your handwritten plan were checked by the step 1 rules? (1 mark)

## If you get stuck

| What you see | What to try |
|---|---|
| Good hints like "What happens when k = 0?" are stopped | `=` is not always code. Look at what is on each side of it. |
| A hint with the word "print" or "point" is stopped | The Week 2 list contains `int ` with a space, and "print " ends the same way. Match it as a whole word. |
| "...but the answer is 2" is stopped | The Week 2 list treats "the answer is" as giving away the fix. Decide whether you agree. |
| The model gives the answer at step 1 | Shorten the prompt and give it one example of a good nudge. |
| You always get the ready-made hint | Print the hints that were stopped, and see which rule stopped them. |
| Step 4 appears too early | Check that the student has had step 3, not only that they asked. |

## If you want more (no marks)

Ask the model to judge whether a hint says too much, and run it on the same 30 hints. Does it do better than your rules? How long does it take?
