"""The follow-up state of this skill is a private OVOS-CONTEXT-1 §3 entry:
stored under ``<skill_id>:prev_wod_word`` with a string value, so the intents of
another skill cannot see it and the shared entry of another skill cannot
stand in for it."""
from unittest.mock import patch

import pytest
import ovos_skill_word_of_the_day
from ovos_bus_client.message import Message
from ovos_bus_client.session import Session
from ovoscope import CaptureSession
from ovoscope.routing import PIPELINE, get_prototype_minicroft


SKILL_ID = "ovos-skill-word-of-the-day.openvoiceos"
LANG = "en-US"
KEY = "prev_wod_word"
ASK = "what is the word of the day"
FOLLOW_UP = "spell that"
FOLLOW_UP_INTENT = f"{SKILL_ID}:spell_wod"


@pytest.fixture(scope="module")
def minicroft():
    with patch.object(ovos_skill_word_of_the_day, "get_wod", return_value=("book", "pages to read")):
        mc = get_prototype_minicroft([SKILL_ID], lang=LANG)
        yield mc
        mc.stop()


def _session(session_id):
    session = Session(session_id)
    session.lang = LANG
    session.pipeline = list(PIPELINE)
    return session


def _turn(minicroft, session, text):
    """Say ``text``. Returns the message types, the spoken lines and the
    session as the client gets it back at the end of the turn."""
    capture = CaptureSession(minicroft)
    capture.capture(Message("recognizer_loop:utterance",
                            {"utterances": [text], "lang": LANG},
                            {"session": session.serialize(), "source": "A", "destination": "B"}),
                    timeout=30)
    messages = capture.finish()
    spoken = [m.data["utterance"] for m in messages if m.msg_type == "ovos.utterance.speak"]
    carried = [m.context["session"] for m in messages if m.context.get("session")]
    return [m.msg_type for m in messages], spoken, Session.deserialize(carried[-1])


@pytest.mark.timeout(90)
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="ovos-skill-word-of-the-day#96")
def test_the_answer_leaves_a_private_string_entry(minicroft):
    _, spoken, session = _turn(minicroft, _session("private-entry"), ASK)
    assert spoken, "setup: the skill did not answer"
    entries = {k: v for k, v in session.intent_context.items() if v}
    assert KEY not in entries, "the state is shared with every skill"
    assert isinstance(entries[f"{SKILL_ID}:{KEY}"]["value"], str)


@pytest.mark.timeout(90)
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="ovos-skill-word-of-the-day#96")
def test_a_shared_entry_of_another_skill_is_not_the_state(minicroft):
    session = _session("foreign-shared-entry")
    session.set_intent_context(KEY, "carrot", scope="shared", turns_remaining=3)
    types, _, _ = _turn(minicroft, session, FOLLOW_UP)
    assert FOLLOW_UP_INTENT not in types


@pytest.mark.timeout(90)
def test_the_follow_up_works_for_the_session_that_asked(minicroft):
    _, _, session = _turn(minicroft, _session("asked"), ASK)
    types, spoken, _ = _turn(minicroft, session, FOLLOW_UP)
    assert FOLLOW_UP_INTENT in types
    assert any("b. o. o. k." in line for line in spoken)

    types, spoken, _ = _turn(minicroft, _session("never-asked"), FOLLOW_UP)
    assert FOLLOW_UP_INTENT not in types
