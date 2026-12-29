# Week 2 Report: Tanmay Dhule (tanmayy9)


## Setup
- Laptop OS (and WSL or Colab?): Windows __, with WSL (Ubuntu 26.04)
- Ollama model I used: Qwen3.5 4B

## Task 1: Running code safely
1. What I tried first: I had trouble implementing `check_syntax` because I did not know certain things like try and except statements , pattern = r"^<stdin>:(\d+):(\d+):\s+(error|fatal error):\s+(.+)$" and how to exactly use subprocess. Then I implemented `classify` by following the instructions given in the docstrings. For `run_code` I understood the workflow given in the docstrings of the function but had trouble implementing the code.
2. What went wrong or confused me: My code were throwing errors.
3. What I did about it (docs, a friend, AI): I use AI to learn those stuff and to correct my code. I set up WSL for running the tests.
4. One thing I understand now: I understood the requirement of a sandbox and a temporary folder with certain limits to create a safe space for risky codes , so our machines won't be affected. I learnt about verdicts , difference between logic and syntax problems and C++ sanitizers.
- Results:
All 15 mandatory tests passed on Ubuntu.
And worked on three real-style doubts.

## Task 2: The bug set
1. What I tried first: I did not attempt the optional ones. For `check_logic` I followed the instructions and wrote the code. For `check_correct`, I first did a mistake of calling check_logic instead of run_code. I made 4 entries i.e 1 correct & 3 buggy codes on the problems already listed(knapsack-01 , count-inversions , lis-length , sliding-window-max).
2. What went wrong or confused me: My `check_correct` code was wrong and it won't compile.
3. What I did about it (docs, a friend, AI): For `check_correct` I finally used AI to understand the mistake and then proceed from it.
4. One thing I understand now: A test set needs correct code as well as buggy code, otherwise a tutor that always says "bug" would score 100%.

## Task 3: The stress tester
1. What I tried first: I implemented `stress_test` and `shrink`by following the instructions given in docstrings of the respective functions. I did not try the optional ones.
2. What went wrong or confused me: I looped over range(n_tests - 1), which skips one test. On Windows, the C++ test failed with a compile (linker) error, 11/12 passed.
3. What I did about it (docs, a friend, AI): Used AI to find the mistakes in code. Also, the reason for 11/12 was that I was running it on windows and not on WSL so later I switched on it. Similar mistake I did on earlier tasks. And then all 12/12 cases passed.
4. One thing I understand now: Stress tester is important to check correctness of solution but shrink played a crucial role too because without it student won't understand his/her mistake if the failing testcase is too large. A student needs smaller test cases to understand mistake and work upon it.
Results:
- mentors-04: found after 43 random tests, 0 shrink steps, 7.1 s. Coins 7 and 3, target 9.
- tanmayy9-02: found after 84 random tests, 5 shrink steps, 19.0 s. Input 0 1 0 (mine by hand was 1 3 2).

## Task 4: The speed checker
1. What I tried first: I wrote `measure`, `loglog_slope` and `check_speed`. In
`measure` I called `timed_run` once for the time and again for the verdict.
In `loglog_slope` I passed single points to `np.polyfit` instead of all the
n values and all the times. I only tried the 3 mandatory ones.
2. What went wrong or confused me: My code had several bugs: `points.append(n, best)` instead of appending a tuple, `newPoints.__len__` instead of `len(newPoints)`, bare variable names
as "declarations".
The results also confused me. mentors-11 is O(n^2), but the tool gave slope
0.58 in one run and 0.25 in the next. mentors-13 is exponential, but got
slope -0.18 and "O(1) or O(log n)".

3. What I did about it (docs, a friend, AI): I used AI to review my code, fixed the bugs, and ran the tests until all 12
passed. Then I compared the timing tables with the slopes. Python's start-up
time on my laptop is about 0.1 s, so flat small-n runs pass the MIN_SECONDS
filter and pull the slope down.

4. One thing I understand now:
One slope number can mislead, so I should read the timing table too. Both
mentors-11 runs said "too slow", but the slope and the stopping size changed
(16384, then 8192), so timings are noisy. For mentors-13 the tool still found
exponential growth from the jump between n = 64 (0.14 s) and n = 128 (over 4 s).

## Task 5: The tutor's brain
1. What I tried first: I tried to implement `parse_action` but I did not knew certain things like obj = json.loads(reply[start:end + 1]) , json.JSONDecodeError , isinstance built-in function usage. I had trouble writing `run_agent` code. I implemented `compose_reply` from the instructions given in the docstrings.
 
2. What went wrong or confused me: Certain syntax and my python knowledge was inadequate.
3. What I did about it (docs, a friend, AI): I used AI to learn stuff and used it for reviewing my code.
4. One thing I understand now: I understood the entire pipeline and ReAct loop. I get it why a fallback is necessary. Since our offline LLM model has less parameters as compared to prominents ones like ChatGPT or Claude so we created tools in python which our model can use. We ask our model to choose(planning) and use those tools for accurate answers. 
- Results :
All 17 Mandatory tests in test_task5_agent.py pass. For Step 3: Try it on 2 mentor doubts , I got got blank replies and one cut off at {"thought": "The student claims hi=n-1 instead. Maybe my model is a thinking model that spends most or all of its 600 tokens reasoning, leaving little or nothing for the JSON. Each run then used up its single retry and fell back.

## Task 6: Measuring the tutor
1. What I tried first: I implemented `verify_failing_input` , `score_entry` and `summarize`. Mistakes I made while writing the code were - expected = problem.correct , run_code's result was treated as text. 
2. What went wrong or confused me: I used expected = problem.correct as output but it was source code and run_code's result was a class `RunResult`.
3. What I did about it (docs, a friend, AI): I used AI to review my code.
4. One thing I understand now: I understood methods to evaluate the model. I got the reason why percent is not useful criteria but k out of n is. A percentage alone can mislead, so results are written as k of n. For example, 33% false alarms here is only 1 of 3. I learnt about confusion matrix (TP{True Positive} , TN , FP , FN). Mapping found = TP, missed = FN, false alarm = FP, quiet = TN.
- Result:
As of now (29th dec) no new bug set was added so I ran tests on the bug set of repo that was initailly uploaded.
| Measure | Result |
|---|---|
| Bugs found, with an input that really fails | 12 of 16 (75%) |
| Bugs missed | 4 (mentors-09, mentors-10, tanmayy9-02, tanmayy9-03) |
| False alarms on correct code | 1 of 3 (mentors-15) |
| Claimed a bug it could not show | 1 |
| Syntax lines named correctly | 2 of 2 |
| Replies that leaked the answer | 0 of 19 |
| Average time per entry | 11.0 s |
