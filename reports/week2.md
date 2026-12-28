# Week 2 Report: Tanmay Dhule (tanmayy9)

Copy this file to `reports/week2.md` and fill it in as you finish each task.
Write it yourself, in your own words. Do not paste AI-written text.
It is about your experience, not about being right. Failed attempts are welcome, and so is "I asked AI to explain X".
A few honest lines per question is enough.

## Setup
- Laptop OS (and WSL or Colab?):
- Ollama model I used:

## Task 1: Running code safely
1. What I tried first:
2. What went wrong or confused me:
3. What I did about it (docs, a friend, AI):
4. One thing I understand now:

## Task 2: The bug set
1. What I tried first:
2. What went wrong or confused me:
3. What I did about it (docs, a friend, AI):
4. One thing I understand now:

## Task 3: The stress tester
1. What I tried first:
2. What went wrong or confused me:
3. What I did about it (docs, a friend, AI):
4. One thing I understand now:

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