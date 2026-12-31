"""Week 3, Task 2: the doubt sorter. The model here is a pretend one.
Run with:   pytest tests/week3/test_task2_sorter.py -v"""
import pytest

from tutor import doubt_sorter
from tutor.doubt_sorter import KINDS, read_kind, sort_by_rules, sort_doubt


def says(reply):
    def chat(messages):
        chat.seen.append(messages)
        return reply
    chat.seen = []
    return chat


@pytest.fixture
def rules(monkeypatch):
    """Fixed rules, so these tests don't depend on the rules you wrote."""
    monkeypatch.setattr(doubt_sorter, "RULES", [
        ("approach", ["is my idea"]), ("too_slow", ["tle", "Time Limit"]),
        ("fails_hidden_test", ["hidden test"]), ("crash", ["crash"])])


# ---------------- sort_by_rules ----------------
def test_rules_find_a_phrase_and_ignore_capitals(rules):
    assert sort_by_rules("Got TIME LIMIT exceeded again") == "too_slow"


def test_rules_first_match_wins(rules):
    assert sort_by_rules("It fails a hidden test. Is my idea wrong?") == "approach"


def test_rules_match_whole_words_only(rules):
    assert sort_by_rules("I changed it a little and now it crash") == "crash"


def test_rules_match_a_word_next_to_punctuation(rules):
    assert sort_by_rules("Why TLE?") == "too_slow"


def test_rules_have_a_default(rules):
    assert sort_by_rules("please have a look") == "fails_hidden_test"


def test_your_rules_cover_all_seven_kinds():
    assert {kind for kind, _ in doubt_sorter.RULES} == set(KINDS)


# ---------------- read_kind ----------------
@pytest.mark.parametrize("reply", ["too_slow", " Too_Slow.\n", 'Kind: "too_slow"', "**too_slow**",
                                   "This is a too_slow doubt, so too_slow."])
def test_read_kind_copes_with_extra_text(reply):
    assert read_kind(reply) == "too_slow"


@pytest.mark.parametrize("reply", ["", "slow_code", "I am not sure", "crash or too_slow"])
def test_read_kind_returns_none_when_it_cannot_tell(reply):
    assert read_kind(reply) is None


# ---------------- sort_doubt ----------------
def test_sort_doubt_uses_the_model():
    chat = says("Kind: why_it_works")
    assert sort_doubt("Why is this accepted?", chat) == ("why_it_works", "model")
    assert "Why is this accepted?" in chat.seen[0][-1]["content"]


def test_sort_doubt_without_a_model_uses_the_rules(rules):
    assert sort_doubt("TLE on test 5", None) == ("too_slow", "rules")


def test_sort_doubt_uses_the_rules_when_the_reply_is_unreadable(rules):
    assert sort_doubt("TLE on test 5", says("It is slow_code")) == ("too_slow", "rules")


def test_sort_doubt_uses_the_rules_when_the_model_fails(rules):
    def broken(messages):
        raise ConnectionError("no model here")
    assert sort_doubt("TLE on test 5", broken) == ("too_slow", "rules")
