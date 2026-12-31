# Understanding what the student is asking

Goes with [Task 2](../tasks/task2_doubt_sorter.md).

"I'm getting TLE" and "is my idea even right?" need different help. The tutor should time the code for the first one, and look for an input that breaks the idea for the second. This week it learns to tell them apart.

**Watch first:** [Zero-shot, One-shot and Few-shot Prompting Explained](https://www.youtube.com/watch?v=sW5xoicq5TY) (Analytics Vidhya). Few-shot is the one we use: the prompt in `doubt_sorter.py` shows the model a few solved doubts before it asks about a new one.

## 1. Our seven kinds of doubt

These came from the doubts you wrote about when you applied for this project. They are the same names as in the Week 2 bug set.

| Kind | What it sounds like | What the tutor should do first |
|---|---|---|
| `fails_hidden_test` | "My Kadane solution passes both samples but fails a hidden test." | look for a small input that breaks it |
| `approach` | "I take the biggest coin each time... Is my idea wrong?" | look for an input that breaks the idea |
| `too_slow` | "My nested loops give the right answer but Time Limit Exceeded." | time the code |
| `crash` | "IndexError on the first sample. Where does it go wrong?" | run the samples and read the error |
| `recursion_or_pointers` | "I get confused about when to pop the front." | run it and follow the values |
| `why_it_works` | "Is it really correct, or did I get lucky?" | try hard to break it, then explain |
| `wants_hints` | "Please give me only a hint, not the answer." | give a small hint and stop |

A question with no code ("Why does Dijkstra fail with negative edges?") doesn't need sorting. It goes to the notes search, as in the midterm.

## 2. What sorting saves

We ran the Week 2 tools on 13 of the mentors' bug-set entries (the two that don't compile were left out). First every doubt got the same order: samples, random tests, timing. Then the order was picked from the kind of doubt.

| | Same order for everyone | Order picked from the doubt |
|---|---|---|
| Real problems found | 11 of 11 | 11 of 11 |
| Total time | 112 seconds | 81 seconds |
| `mentors-11`, a "too slow" doubt | 26.7 seconds | 14.1 seconds |
| `mentors-13`, a slow recursion | 17.3 seconds | 4.3 seconds |

Sorting found no extra bugs. It saved time, nearly all of it on the slow programs.

## 3. Rules against the model

We wrote our rules while looking at 15 doubts from the bug set. Then we wrote 15 new doubts that avoid the obvious words, and sorted all 30 with the rules and with qwen3.5:4b.

| | The 15 doubts we wrote the rules from | 15 new doubts | Time for all 30 |
|---|---|---|---|
| Our rules | 15 of 15 | 2 of 15 | almost none |
| The model | 12 of 15 | 15 of 15 | about 2.4 minutes on our computer |

The first 15 of 15 tells us very little, because the rules were made to fit those doubts. This is why you write your own 5 doubts before any code, and keep them out of your rules and your prompt.

**Where rules go wrong**

- **Order.** "It works for normal coins but fails hidden tests. Is my idea wrong?" is an `approach` doubt. A rule for "hidden test" that comes first gets it wrong.
- **Different words.** "It just keeps running and never stops" is `too_slow`, with none of the usual words in it.

**Where the model goes wrong**

- It may answer in a sentence, or invent an eighth kind. `read_kind` has to handle both.
- It may be switched off, or not installed. `sort_doubt` then uses the rules, so every doubt still gets an answer.

## 4. Read the misses, not only the score

`sort_doubts.py` lists every doubt it got wrong. Some mix-ups matter more than others:

- An `approach` doubt called `fails_hidden_test` still leads to a search for a failing input, so little is lost.
- A `wants_hints` doubt called anything else could tell the student more than they asked for.

Some doubts really are two kinds at once, such as "My recursive solution takes forever". If you think the sorter had a point, say so in your report.

## Links

- (Read this) [What is few-shot prompting?](https://www.ibm.com/think/topics/few-shot-prompting), IBM. The first figure is a sorting task like ours.
- (Already in your repo) [Measuring the tutor honestly](../../week2/resources/measuring_the_tutor.md), from Week 2. Section 4 is about small numbers and applies here too.
