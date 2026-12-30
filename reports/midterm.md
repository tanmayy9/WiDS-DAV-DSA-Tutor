# Midterm report

- Name: Tanmay Dhule
- Roll number: 25B4208
- Improvement option (A, B, C or D):

<!-- About one page in total, in your own words. Mentioning that AI helped you understand something is fine. -->

## 1. How my tutor answered one doubt
- I am taking hidden-03 as an example. So the doubt type was crash. Question was "first-occurrence" in python which was solved using binary search. The problem was initialization of hi(means high or upper limit for binary search algo). It was initialize as hi = n which is a problem since then lo can reach hi if element is not found and lo = n is out of bound for the list which caused the progrom to crash. 

- Then I ran this ($e = Get-Content midterm\hidden\hidden_doubts.jsonl | ConvertFrom-Json | Where-Object id -eq "hidden-03"
$e.code | Set-Content -Encoding ascii outputs\hidden03.py
python scripts/agent.py --problem first-occurrence --file outputs\hidden03.py --doubt $e.question --show-steps) to look through what my tutor went through exactly. This was model response :
--- MODEL ---
{"thought": "Running samples to confirm the IndexError on sample 2.", "tool": "run_samples", "args": {}}

--- TOOL / CHECK ---
Result: Sample 1: PASS (verdict OK)
Sample 2: FAIL (verdict RE)
First failing sample input:
3 5
1 2 4
Expected: -1
The code ended with RE: IndexError: list index out of range

--- MODEL ---
{"thought": "Running stress test to confirm the IndexError pattern on multiple failing cases.", "tool": "stress_test", "args": {}}

--- TOOL / CHECK ---
Result: Stress test FOUND a failing input (random small inputs, after 3 tests, shrunk to size 2):
Input:
1 1
0
Expected output:
-1
Your code ended with RE: IndexError: list index out of range

--- MODEL ---
{"thought": "Stress test confirmed the IndexError pattern - when n=1 and x doesn't exist in array, lo becomes 1 which is out of bounds.", "tool": "finish", "args": {"found_bug": true, "question": "Trace through sample 2 with n=3: after the while loop ends, what value does lo have? Why can't you access a[lo]?"}}

Doubt: Binary search for the first occurrence. IndexError on the second sample, why?
Tools used: run_samples, stress_test   model replies: 3   retries: 0   fallback: no   122.2 s
Notes query: First occurrence in a sorted array Binary search for the first occurrence. IndexError on the second sample, why?

========== REPLY TO THE STUDENT ==========
What I found:
On the sample input
3 5
1 2 4
the expected output is '-1', but your code ended with RE: IndexError: list index out of range.

A question to think about:
Look at the error and the line it points to. What values do the variables on that line have for this input?

To read: Suffix Array > Applications > Finding a substring in a string; Suffix Automaton > Applications > First occurrence position

- From above message it can be seen that model accurately identified the problem and gave hints instead of directly telling the answer. One thing the model thought says the crash happens when x doesn't exist in the array. That isn't quite right. It happens only when x is bigger than every element. A missing x in the middle just prints -1.


## 2. My improvement and its numbers

<!-- Skipped the optional Part 2? Write instead: one weakness you saw in your tutor, and what you would change. -->
I haven't implemented the optional ones such as `question_is_safe` which by default always returns False and thus maybe it can remove a good question too.


## 3. One failure I could not fix
For this I took `hidden-10` which tutor failed to give correct answer. So the chain of events happeded were - 
1. It found out syntax error ({"id": "hidden-10", "mode": "agent", "found_bug": false, "failing_input": null, "too_slow": false, "syntax_lines": [9], "question_safe": null, "reply": "I could not run your code until the syntax errors below are fixed, so I could not check the logic yet.)
2. It gave the model to prepare the syntax correct code to review the logic.
3. I had not implemented `verify_repair` from my week 2 tasks(it was optional) so the code LLM gave was never verified and it return false.
4. It spotted the bug but was not able to verify the logic. 

## 4. What I would try next
I can try implementing `verify_repair` so that it will work on cases like `hidden-10` where agent has to first correct the syntax and then use tools to verify the logic.