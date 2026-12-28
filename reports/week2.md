# Week 2 Report: Tanmay Dhule (tanmayy9)


## Setup
- Laptop OS (and WSL or Colab?): Windows __, with WSL (Ubuntu 26.04)
- Ollama model I used:

## Task 1: Running code safely
1. What I tried first: 
2. What went wrong or confused me:
3. What I did about it (docs, a friend, AI):
4. One thing I understand now:

## Task 2: The bug set
1. What I tried first: I did not attempt the optional ones. For `check_logic` I followed the instructions and wrote the code. For `check_correct`, I first did a mistake of calling check_logic instead of run_code. I made 4 entries i.e 1 correct & 3 buggy codes on the problems already listed(knapsack-01 , count-inversions , lis-length , sliding-window-max).
2. What went wrong or confused me: My `check_correct` code was wrong and it won't compile.
3. What I did about it (docs, a friend, AI): For `check_correct` I finally used AI to understand the mistake and then proceed from it.
4. One thing I understand now: A test set needs correct code as well as buggy code, otherwise a tutor that always says "bug" would score 100%.

## Task 3: The stress tester
1. What I tried first: I implemented `stress_test` and `shrink`by following the instructions given in docstrings of the respective functions. I did not try the optional ones.
2. What went wrong or confused me: I looped over range(n_tests - 1), which skips one test. On Windows, the C++ test failed with a compile (linker) error, 11/12 passed.
3. What I did about it (docs, a friend, AI): Used AI to find the mistakes in code. Also, the reason for 11/12 was that I was running it on windows and not on WSL so later I switched on it. Similar mistake I did on earlier tasks.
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
1. What I tried first:
2. What went wrong or confused me:
3. What I did about it (docs, a friend, AI):
4. One thing I understand now:

## Task 6: Measuring the tutor
1. What I tried first:
2. What went wrong or confused me:
3. What I did about it (docs, a friend, AI):
4. One thing I understand now: