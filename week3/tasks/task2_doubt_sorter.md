# Task 2: Work out what kind of doubt it is

**Time:** about 3 hours
**You edit:** `tutor/doubt_sorter.py`
**You add:** `benchmark/doubt_set/<your-github-name>.jsonl`
**Check your work:** `pytest tests/week3/test_task2_sorter.py -v`
**Marks:** 10
**Read first:** [Understanding what the student is asking](../resources/understanding_the_doubt.md)

The tutor should time the code when a student says "TLE" and look for a breaking input when a student says "fails a hidden test". For that it has to know which kind of doubt it is looking at. There are seven, listed in section 1 of the notes.

## Step 1: Write 5 doubts first

Do this before you write any code, so that you can't fit your rules to them.

Write 5 doubts the way you would type them in the group chat. Cover at least 4 of the 7 kinds, and make at least 2 of them tricky. A tricky one doesn't use the obvious words, or sounds like two kinds at once. Use your own words, not the examples from the notes.

One doubt per line:

```json
{"id": "yourname-01", "doubt": "It just sits there and never prints anything for big inputs", "kind": "too_slow"}
```

For each tricky one, also note which other kind it could be mistaken for. You will compare that with what your sorter says.

## Step 2: Write three functions

**`sort_by_rules(doubt)`**
Goes through your rules in order and returns the kind for the first one that matches. Ignore capital letters. If nothing matches, return `"fails_hidden_test"`, the most common kind.

You write the rules in the `RULES` list at the top of the file. Two are filled in to show you the format.

**`read_kind(reply)`**
Takes the model's reply and returns one of the seven names. It should cope with extra words, capital letters, quotes and full stops, so `"Kind: Too_Slow."` gives `"too_slow"`. If the reply contains no valid name, or more than one, return `None`.

**`sort_doubt(doubt, chat)`**
Asks the model and reads its reply. Returns the kind and who decided, for example `("too_slow", "model")`. If there is no model (`chat` is `None`), or the call fails, or the reply can't be read, use your rules and return `"rules"` as the second part.

The tests use a pretend model, so you don't need Ollama for them.

## Step 3: Measure it

```bash
python scripts/sort_doubts.py --mode rules
python scripts/sort_doubts.py --mode model      # skip this if you have no model
```

Each run shows two results: one for the mentors' 30 doubts and one for your own 5. It also lists every doubt it got wrong. The tables are saved in `reports/tables/`. To keep a second version, add a name, for example `--name version2`.

Your own 5 are the fairer test. Don't change your rules or your prompt to fix them after you have seen the result.

## Step 4: Make your choice

Pick **one** of these and try two versions of it:

- the order of your rules
- which examples you put in the prompt
- whether the tutor asks the model first, or tries the rules first and asks the model only when no rule matches

Keep the version you prefer, and note the numbers for both. You will explain your choice in the report. Choosing the simpler one because the numbers were the same is a good reason.

## Marks

| | Marks |
|---|---|
| Tests pass (part marks for some of them) | 6 |
| Your choice, with what happened in both versions (question 1 below) | 2 |
| Questions 2 and 3 below, 1 mark each | 2 |

Your 5 doubts need to be in your fork, because question 3 uses them. You are not marked on how many doubts the sorter gets right.

## Questions for your report

These are the same questions as in the report template. Answer in full sentences, in your own words. A short paragraph each is enough.

1. Which two versions of your sorter did you compare, and what happened to the numbers? Which one did you keep, and why? (2 marks)
2. When the model's reply can't be read, we go straight to the rules. We could have kept asking the model until it gave a valid name. What do we gain by not doing that, and what do we lose? (1 mark)
3. Suppose the model gets a few more doubts right than your rules do. Why might you still choose the rules? Which of your 5 doubts shows where the rules would let you down? (1 mark)

## If you get stuck

| What you see | What to try |
|---|---|
| Doubts about ideas come out as `fails_hidden_test` | Look at the order of your rules. The more specific ones should come first. |
| "tle" matches inside "little" | Match whole words. In a regular expression, `\b` marks the edge of a word. |
| The model writes a paragraph | Ask for the name only, and end your prompt with `Kind:`. |
| The model invents a kind | That is what `None` is for. Fall back to the rules. |

## If you want more (no marks)

Let the tutor say "I'm not sure" and ask the student one short question. When should it do that, and what should it ask?
