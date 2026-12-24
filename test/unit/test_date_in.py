"""date_in reads the day of a past-word request, in several locales.

Expected dates come from the calendar: a past-word request names a day before the anchor.
"""
import datetime
import importlib.util
from pathlib import Path

import pytest

_spec = importlib.util.spec_from_file_location(
    "wod_skill", Path(__file__).resolve().parents[2] / "__init__.py")
wod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(wod)

ANCHOR = datetime.datetime(2026, 12, 14, 10, 0)
NO_PAST = pytest.mark.xfail(
    strict=True,
    reason="extract_timespan has no past orientation: TigreGotico/chronologia#1888")


@pytest.mark.parametrize("text,lang,expected", [
    ("yesterday", "en-US", (2026, 12, 13)),
    ("ontem", "pt-PT", (2026, 12, 13)),
    ("gestern", "de-DE", (2026, 12, 13)),
    ("ieri", "it-IT", (2026, 12, 13)),
    ("ayer", "es-ES", (2026, 12, 13)),
    ("hier", "fr-FR", (2026, 12, 13)),
    pytest.param("on the 12th", "en-US", (2026, 12, 12), marks=NO_PAST),
    pytest.param("december 3rd", "en-US", (2026, 12, 3), marks=NO_PAST),
])
def test_date_in(text, lang, expected):
    assert wod.date_in(text, lang, ANCHOR) == datetime.date(*expected)


@pytest.mark.parametrize("text,lang", [("banana", "en-US"), ("am 12", "de-DE")])
def test_date_in_none(text, lang):
    with pytest.raises(ValueError):
        wod.date_in(text, lang, ANCHOR)
