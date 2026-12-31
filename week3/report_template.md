# Week 3 report

| | |
|---|---|
| Name | |
| Roll number | |
| GitHub name | |
| Laptop | |
| Model, if you used one | |

Copy this file to `reports/week3.md` and write your answer under each question. Answer in full sentences and in your own words, as if you were explaining it to someone who hasn't done the task. A short paragraph is enough for most questions.

Use the numbers from your own tables. It is fine to say that something didn't work, or that you asked AI to explain an idea.

## Task 1: Better search

### Question 1

Which question made your two Week 1 searches disagree? Why do you think each search ranked the pages the way it did? (no marks)

<!-- Write your answer here -->

### Question 2

What did you set `HOW_MANY` to, and why? Use the scores and the seconds per question from your own table. If the numbers were too close to call, how did you decide? (2 marks)

<!-- Write your answer here -->

### Question 3

We join the lists by position. Another way is to squeeze both sets of scores into the range 0 to 1 and add them. What could go wrong with that if one chunk has a much higher keyword score than all the others? (1 mark)

<!-- Write your answer here -->

### Question 4

Why do we search first and only then take the second look, when we could skip the search and give the second look every chunk? Use your own seconds per question to work out roughly how long all 1,100 chunks would take. (1 mark)

<!-- Write your answer here -->

## Task 2: What kind of doubt is it?

### Question 1

Which two versions of your sorter did you compare, and what happened to the numbers? Which one did you keep, and why? (2 marks)

<!-- Write your answer here -->

### Question 2

When the model's reply can't be read, we go straight to the rules. We could have kept asking the model until it gave a valid name. What do we gain by not doing that, and what do we lose? (1 mark)

<!-- Write your answer here -->

### Question 3

Suppose the model gets a few more doubts right than your rules do. Why might you still choose the rules? Which of your 5 doubts shows where the rules would let you down? (1 mark)

<!-- Write your answer here -->

## Task 3: Hints, not answers

### Question 1

What nudge, idea and plan did you write by hand for `mentors-04`? How did you make sure the nudge doesn't say too much? (no marks, but question 4 uses them)

<!-- Write your answer here -->

### Question 2

What rule did you add to the check, and why that one? How many bad hints and good hints did the check stop before and after, how did it do on your 4 new hints, and which bad hint still gets through? (2 marks)

<!-- Write your answer here -->

### Question 3

The model never sees the correct code for steps 1 to 3. How can that make its hints worse, and why do we accept that? (1 mark)

<!-- Write your answer here -->

### Question 4

Why is the check stricter at step 1 than at step 3? What would happen if your handwritten plan were checked by the step 1 rules? (1 mark)

<!-- Write your answer here -->

## Task 4: What actually helped?

### Your guesses

Fill this in before you run anything.

| Switched off | What I think will happen |
|---|---|
| Joined search (words only) | |
| The second look | |
| The doubt sorter | |
| The hint check | |

### Your results

Paste your table from `reports/tables/week3_what_helped.md` here. The empty one below shows what it should look like.

| Version | Right page in the top 5 | Problems found | Average seconds to find one | Bad hints let through | Good hints stopped |
|---|---|---|---|---|---|
| Everything on | | | | | |
| Without joined search | | same | same | same | same |
| Without the second look | | same | same | same | same |
| Without the sorter | same | | | same | same |
| Without the hint check | same | same | same | | |

Which laptop and settings did you use, and how many examples is each number based on? If any row came from the mentors' saved results, which one? (1 mark)

<!-- Write your answer here -->

### Question 1

Which part helped the most and which helped the least? Which number tells you that, for each? (1 mark)

<!-- Write your answer here -->

### Question 2

Which result was furthest from your guess? What do you think explains it? (1 mark)

<!-- Write your answer here -->

### Question 3

We started with everything on and switched off one part at a time. We could have started with nothing and added parts one by one. Would the second look seem as useful if you added it before joined search? Why, or why not? (1 mark)

<!-- Write your answer here -->

### Question 4

If you could keep only two of the four parts, which two would you keep, and what would the student lose? (1 mark)

<!-- Write your answer here -->

## Looking back at the week

What went wrong or confused you the most this week, and what did you do about it? (no marks, but it helps us fix the course)

<!-- Write your answer here -->
