"""Week 3, Task 3: hints. The model here is a pretend one.
Run with:   pytest tests/week3/test_task3_hints.py -v"""
import pytest

from tutor.hints import Facts, build_prompt, give_hint, next_step, plain_hint, says_too_much

STUDENT = "best = a[0]\ncur = 0\nprint(best)\n"
CORRECT = "best = a[0]\ncur = a[0]\nprint(best)\nx = 1\n"
FACTS = Facts(doubt="It fails a hidden test", problem="Largest sum of neighbours", student_code=STUDENT,
              failing_input="2\n1 1\n", expected="2\n", got="1\n", correct_code=CORRECT)
GOOD = "Which numbers does your running sum include on this input?"
BAD = "Should you use cur = a[0] here?"


def script(*replies):
    replies = list(replies)

    def chat(messages):
        chat.seen.append([dict(m) for m in messages])
        return replies.pop(0)
    chat.seen = []
    return chat


# ---------------- next_step ----------------
@pytest.mark.parametrize("last, step", [(0, 1), (1, 2), (2, 3), (3, 3), (4, 4)])
def test_next_step_goes_up_one_at_a_time(last, step):
    assert next_step(last) == step


@pytest.mark.parametrize("last, step", [(0, 1), (1, 2), (2, 3), (3, 4), (4, 4)])
def test_the_answer_comes_only_after_step_three(last, step):
    assert next_step(last, wants_answer=True) == step


# ---------------- says_too_much ----------------
def test_a_good_nudge_is_fine():
    assert says_too_much(GOOD, 1, STUDENT, CORRECT) is False


@pytest.mark.parametrize("step", [1, 2, 3])
def test_a_line_of_the_correct_code_is_too_much(step):
    assert says_too_much("Try cur = a[0] at the top, ok?", step, STUDENT, CORRECT) is True


def test_a_line_the_student_already_has_is_not_a_leak():
    assert says_too_much("Think about when print(best) runs.", 3, STUDENT, CORRECT) is False


def test_short_lines_of_the_correct_code_are_ignored():
    assert says_too_much("You set x = 1 on paper, then go on.", 3, STUDENT, CORRECT) is False


@pytest.mark.parametrize("step", [1, 2, 3])
def test_an_empty_hint_is_never_sent(step):
    assert says_too_much("  \n", step) is True


@pytest.mark.parametrize("hint", ["What does range(1, n) miss?", "Would it help to change the first value?"])
def test_code_and_fix_words_are_stopped_at_steps_one_and_two(hint):
    assert says_too_much(hint, 1) is True and says_too_much(hint, 2) is True


def test_a_plan_may_say_what_to_do():
    assert says_too_much("Change the running sum so it begins with the first number.", 3) is False


def test_a_nudge_must_ask_something():
    text = "Look at the first number again."
    assert says_too_much(text, 1) is True and says_too_much(text, 2) is False


def test_everything_is_allowed_at_step_four():
    assert says_too_much("cur = a[0]", 4, STUDENT, CORRECT) is False


# ---------------- give_hint ----------------
def test_give_hint_sends_a_good_first_try():
    chat = script(GOOD)
    assert give_hint(1, FACTS, chat) == (GOOD, "model")
    assert chat.seen[0] == [{"role": "user", "content": build_prompt(1, FACTS)}]


def test_give_hint_asks_again_and_shows_what_was_wrong():
    chat = script(BAD, GOOD)
    assert give_hint(1, FACTS, chat) == (GOOD, "model")
    assert [m["role"] for m in chat.seen[1]] == ["user", "assistant", "user"]
    assert chat.seen[1][1]["content"] == BAD


def test_give_hint_stops_after_two_tries():
    chat = script(BAD, BAD, GOOD)
    assert give_hint(1, FACTS, chat) == (plain_hint(1, FACTS), "ready-made")
    assert len(chat.seen) == 2


def test_give_hint_without_a_model():
    assert give_hint(2, FACTS, None) == (plain_hint(2, FACTS), "ready-made")


def test_give_hint_when_the_model_fails():
    def broken(messages):
        raise ConnectionError("no model here")
    assert give_hint(1, FACTS, broken) == (plain_hint(1, FACTS), "ready-made")


@pytest.mark.parametrize("step", [1, 2, 3])
def test_the_model_never_sees_the_correct_code_before_step_four(step):
    chat = script("no", "no")
    give_hint(step, FACTS, chat)
    assert all("cur = a[0]" not in m["content"] for messages in chat.seen for m in messages)
