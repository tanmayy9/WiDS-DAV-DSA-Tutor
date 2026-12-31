# Task 4: What actually helped?

**Time:** about 1 hour
**You edit:** nothing. There is no code to write in this task.
**You run:** `scripts/switch_off.py`
**Marks:** 10
**Read first:** [Which part actually helped?](../resources/what_helped.md)

You have added four things to your tutor this week: joined search, the second look, the doubt sorter and the hint check. Now you switch them off one at a time to see what each one was doing.

## Step 1: Guess

Before you run anything, copy this table into your report and fill in your guesses. "Much worse", "a bit worse" and "no change" are fine.

| Switched off | What I think will happen |
|---|---|
| Joined search (words only) | |
| The second look | |
| The doubt sorter | |
| The hint check | |

Don't change your guesses afterwards. You get no fewer marks for a wrong guess.

## Step 2: Run the five versions

```bash
python scripts/switch_off.py --only search
python scripts/switch_off.py --only sorter
python scripts/switch_off.py --only hints
python scripts/switch_off.py --table
```

The first three do the measuring. The last one puts everything into one table and saves it as `reports/tables/week3_what_helped.md`. No model is needed.

The `sorter` run is the longest, a few minutes, because it times slow programs twice.

Plug your laptop in and don't use it for other things during the `sorter` run, because that one measures time.

The table has one row for the full tutor and one for each part you switch off:

| Version | Right page in the top 5 | Problems found | Average seconds to find one | Bad hints let through | Good hints stopped |
|---|---|---|---|---|---|
| Everything on | | | | | |
| Without joined search | | same | same | same | same |
| Without the second look | | same | same | same | same |
| Without the sorter | same | | | same | same |
| Without the hint check | same | same | same | | |

"Same" means that part can't affect that number, so the script doesn't measure it again.

Didn't finish Task 1, 2 or 3, or your Week 2 tools? Add `--saved` to the command for that part, for example `python scripts/switch_off.py --only sorter --saved`, and the script uses the mentors' results. Say in your report which rows are not yours.

## Step 3: Explain it

Answer these in your report, in full sentences and in your own words:

1. Which part helped the most and which helped the least? Which number tells you that, for each? (1 mark)
2. Which result was furthest from your guess? What do you think explains it? (1 mark)
3. We started with everything on and switched off one part at a time. We could have started with nothing and added parts one by one. Would the second look seem as useful if you added it before joined search? Why, or why not? (1 mark)
4. If you could keep only two of the four parts, which two would you keep, and what would the student lose? (1 mark)

Be careful with small differences. There are 30 mentor questions for search, so one question moves that number by about 0.03. If a result depends on one or two examples, say so.

## Marks

| | Marks |
|---|---|
| The full table, all five rows, saved in `reports/tables/` | 5 |
| A line saying which laptop, which settings, and how many examples | 1 |
| Your four answers, 1 mark each | 4 |

You are marked on whether your answers fit your own table. A part that didn't help loses no marks.

## If you get stuck

| What you see | What to try |
|---|---|
| Two runs give different times | That is normal. Run it twice and report both. |
| Every row shows the same number in a column | Check that you are looking at the column that part can change. |
| The search run takes more than a few minutes | Check that only `HOW_MANY` chunks go to the second look, not the whole corpus. |
| The table has an empty row | One of the first three commands didn't finish. Run it again. |

## If you want more (no marks)

Switch off two parts together. Is the damage the same as adding up the two single results?
