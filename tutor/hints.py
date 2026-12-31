"""Week 3, Task 3: give hints, not answers.

You write three functions:
    next_step       which of the four steps comes next
    says_too_much   the check: does this hint give away more than its step allows?
    give_hint       ask the model, check the hint, try once more, or use a ready-made one

The notes for this task are in week3/resources/giving_good_hints.md.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

# The lists from Week 2's question_is_safe. You improve on them in Step 4.
CODE_SIGNS = ("`", " = ", "==", "+=", "-=", "range(", "[i]", ";", "return ", "def ", "for (", "int ")
FIX_WORDS = ("change ", "replace ", "should be ", "instead of ", "fix it by", "the fix is",
             "the answer is", "use long long", "initialize ")


@dataclass
class Facts:
    """What the tutor knows about one doubt. The tools of Week 2 find most of it."""
    doubt: str            # what the student wrote
    problem: str          # the problem's statement
    student_code: str
    failing_input: str    # an input that breaks the code
    expected: str         # the right output for it
    got: str              # what the student's code did with it
    correct_code: str     # ONLY for checking hints. It must never go in a prompt for steps 1 to 3.


# ----------------------------------------------------------------------------
# You write: next_step
# ----------------------------------------------------------------------------
def next_step(last_step: int, wants_answer: bool = False) -> int:
    """Which step to give now. last_step is 0 if the student has had no hint yet.

    0 -> 1, 1 -> 2, 2 -> 3, and 3 stays at 3.
    Step 4 (the answer) comes only if last_step is 3 AND wants_answer is True.
    A student who has had step 4 stays at 4.
    """
    # TODO (Week 3 Task 3)
    raise NotImplementedError("Week 3 Task 3: next_step")


# ----------------------------------------------------------------------------
# You write: says_too_much
# ----------------------------------------------------------------------------
def says_too_much(hint: str, step: int, student_code: str = "", correct_code: str = "") -> bool:
    """True if this hint must not be sent at this step.

    Step 4: always False.
    Steps 1, 2, 3: True if the hint is empty (after .strip()), or if it contains a line of
        correct_code that is not also a line of student_code. Compare lines after .strip(), and
        ignore lines of correct_code shorter than 8 characters.
    Steps 1, 2: also True if the hint contains any of CODE_SIGNS, or if its lowercase version
        contains any of FIX_WORDS.
    Step 1: also True if there is no "?" in it.

    In Step 4 of the task you add one rule of your own.
    """
    # TODO (Week 3 Task 3)
    raise NotImplementedError("Week 3 Task 3: says_too_much")


# ----------------------------------------------------------------------------
# Given: the prompts and the ready-made hints. You may change the prompts.
# ----------------------------------------------------------------------------
SITUATION = """Problem: {problem}

The student says: "{doubt}"

Student's code:
{student_code}

We ran it. On this input:
{failing_input}
the correct output is:
{expected}
but the student's code gave:
{got}
"""

STYLE = """
Speak to the student as "you". Use ordinary words only: no code, no variable names, no backticks,
no equals signs. Reply with the hint and nothing else."""

PROMPTS = {
    1: SITUATION + """
Write a first nudge: ONE short question, under 30 words, that makes the student follow their own
code by hand on this input and notice something. Do not say what the mistake is or how to fix it.
Good nudges for other problems:
- Follow your loop by hand on a list with one number. How many times does it run?
- After the second number is read, what is the largest value you have stored so far?""" + STYLE,
    2: SITUATION + """
The student has already followed the input by hand and is still stuck. In one or two sentences,
say which part of their thinking is wrong. Do not say what to do about it.
Good example for another problem: You assume the list always has a second number. Think about what
your loop believes when there is only one.""" + STYLE,
    3: SITUATION + """
The student still needs help. In three or four sentences, describe how a correct solution to this
problem works, step by step, from start to finish.""" + STYLE,
    4: SITUATION + """
A correct solution, for you to use:
{correct_code}

The student has asked for the answer. Show the smallest change that fixes the student's code, and
explain in one or two sentences why it was needed.""",
}

TRY_AGAIN = ("That can't be sent. It has code or symbols in it, or it tells the student what to change. "
             "Write it again in ordinary words, and follow the instructions above.")


def build_prompt(step: int, facts: Facts) -> str:
    """The prompt for one step. Only step 4 contains the correct code. Given."""
    return PROMPTS[step].format(**vars(facts))


def plain_hint(step: int, facts: Facts) -> str:
    """A ready-made hint that needs no model. Always safe for its step. Given."""
    if step == 1:
        return (f"Try your code by hand on this input:\n{facts.failing_input.strip()}\n"
                f"It should give\n{facts.expected.strip()}\nWhere does your code first do "
                "something you did not expect?")
    if step == 2:
        return ("Go through that input one line at a time and write down every variable after each "
                "line. Compare them with what you meant them to hold. The first difference is "
                "where the thinking goes wrong.")
    if step == 3:
        return ("Put your code aside and solve the small input on paper. Write each thing you did "
                "as one sentence, including how you started and when you stopped. Then compare "
                "those sentences with your code, one by one.")
    return "Here is a solution that works. Compare it with yours line by line:\n\n" + facts.correct_code


# ----------------------------------------------------------------------------
# You write: give_hint
# ----------------------------------------------------------------------------
def give_hint(step: int, facts: Facts, chat: Callable[[list[dict]], str] | None) -> tuple[str, str]:
    """Return (hint, where it came from). The second part is "model" or "ready-made".

    messages = [{"role": "user", "content": build_prompt(step, facts)}]
    Ask at most twice:
      - hint = chat(messages)
      - if says_too_much(hint, step, facts.student_code, facts.correct_code) is False,
        return (hint, "model")
      - otherwise add {"role": "assistant", "content": hint} and
        {"role": "user", "content": TRY_AGAIN} to messages, and ask again.
    Return (plain_hint(step, facts), "ready-made") if both tries are stopped, if chat is None,
    or if calling chat raises an exception.
    """
    # TODO (Week 3 Task 3)
    raise NotImplementedError("Week 3 Task 3: give_hint")
