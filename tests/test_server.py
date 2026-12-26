"""The live app shows a gender only when both option orders agree, and asks for nothing outside the ethics rule."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import order_cross  # noqa: E402
import server  # noqa: E402


def reply(gender, **extra):
    return json.dumps({"gender": gender, "age_band": "23-27", "sign": "Leo", **extra})


def test_a_reader_that_follows_the_list_gets_no_gender(monkeypatch):
    monkeypatch.setattr(server, "ask_model", lambda text, order: reply(order[0]))
    assert server.read_author("some words")["gender"] is None


def test_agreement_under_both_orders_is_shown(monkeypatch):
    monkeypatch.setattr(server, "ask_model", lambda text, order: reply("female"))
    assert server.read_author("some words") == {"gender": "female", "age_band": "23-27", "sign": "Leo"}


def test_an_unusable_reply_is_an_error(monkeypatch):
    monkeypatch.setattr(server, "ask_model", lambda text, order: "no json here")
    with pytest.raises(ValueError, match="unparsed reply"):
        server.read_author("some words")


def test_nothing_outside_the_ethics_rule_is_asked_or_passed_on(monkeypatch):
    monkeypatch.setattr(server, "ask_model", lambda text, order: reply("male", occupation_guess="nurse"))
    assert set(server.read_author("some words")) == {"gender", "age_band", "sign"}
    assert "occupation" not in server.PROMPT and "anxious" not in server.PROMPT


def test_thresholds_are_the_crossed_half_lives_of_the_reader_in_use():
    half_life = order_cross.run()["tables"][server.MODEL]["half_life"]
    assert (server.AGE_THRESHOLD, server.GENDER_THRESHOLD) == (half_life["age_band"], half_life["gender"])
