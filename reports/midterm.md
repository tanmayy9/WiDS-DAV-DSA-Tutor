# Midterm report

- Name: Tanmay Dhule
- Roll number: 25B4208
- Improvement option (A, B, C or D): skipped

<!-- About one page in total, in your own words. Mentioning that AI helped you understand something is fine. -->

## 1. How my tutor answered one doubt
- I am taking hidden-03 as an example. So the doubt type was crash. Question was "first-occurrence" in python which was solved using binary search. The problem was in the last line, which reads `a[lo]` without first checking that `lo` is inside the list. `hi = n` is not the bug, it is the correct start for this search, since `lo = n` means "no element is ≥ x". So when x is bigger than every element, `lo` becomes n, which is out of bound for the list and caused the program to crash.

- Then I ran `scripts/agent.py` with `--show-steps` on hidden-03 to look through what my tutor went through exactly. The tool order was:
  1. `run_samples`: sample 1 passed, sample 2 failed with RE (IndexError).
  2. `stress_test`: found a smaller failing input (size 2) with the same IndexError.
  3. `finish`: found_bug = true, with a question for the student.

This was the final reply:


```
What I found:
On the sample input
3 5
1 2 4
the expected output is '-1', but your code ended with RE: IndexError: list index out of range.

A question to think about:
Look at the error and the line it points to. What values do the variables on that line have for this input?

To read: Suffix Array > Applications > Finding a substring in a string; Suffix Automaton > Applications > First occurrence position

```

- From above message it can be seen that model accurately identified the problem and gave hints instead of directly telling the answer, though the hint was generic. One thing the model thought says the crash happens when x doesn't exist in the array. That isn't quite right. It happens only when x is bigger than every element. A missing x in the middle just prints -1.


## 2. My improvement and its numbers

<!-- Skipped the optional Part 2? Write instead: one weakness you saw in your tutor, and what you would change. -->
I haven't implemented the optional ones such as `question_is_safe` which by default always returns False and thus it removes every question the model writes, even a good one.

On hidden-03 the model's question was "Trace through sample 2 with n=3: after the while loop ends, what value does lo have? Why can't you access a[lo]?" But the student got "Look at the error and the line it points to. What values do the variables on that line have for this input?" which is generic.

I would change `question_is_safe` so that it rejects only the questions which give away the fix, and lets the other ones reach the student.


## 3. One failure I could not fix
For this I took `hidden-10` which tutor failed to give correct answer. So the chain of events happened were - 
1. It found out syntax error ({"id": "hidden-10", "mode": "agent", "found_bug": false, "failing_input": null, "too_slow": false, "syntax_lines": [9], "question_safe": null, "reply": "I could not run your code until the syntax errors below are fixed, so I could not check the logic yet.)
2. It asked the model to write the syntax correct code to review the logic.
3. I had not implemented `verify_repair` from my week 2 tasks(it was optional) so the code LLM gave was never verified and it return false.
4. It found only the syntax error and never tested the logic. So it missed the logic bug, which was `<=` (shown by input `1 1`).

## 4. What I would try next
I can try implementing `verify_repair` so that it will work on cases like `hidden-10` where agent has to first correct the syntax and then use tools to verify the logic. To measure it, on `hidden-10` the `found_bug` should change from false to true with a failing input instead of null, while `syntax_lines` should still be [9]. To check that nothing else broke, I would run all the hidden doubts before and after the change and compare the results one by one.