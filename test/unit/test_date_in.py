"""date_in reads the day of a past-word request, in several locales.

Expected dates come from ovos_date_parser.extract_datetime 0.45.2a2 with the same anchor.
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


@pytest.mark.parametrize("text,lang,expected", [
    ("yesterday", "en-US", (2026, 12, 13)),
    ("ontem", "pt-PT", (2026, 12, 13)),
    ("gestern", "de-DE", (2026, 12, 13)),
    ("ieri", "it-IT", (2026, 12, 13)),
    ("ayer", "es-ES", (2026, 12, 13)),
    ("hier", "fr-FR", (2026, 12, 13)),
    ("on the 12th", "en-US", (2027, 1, 12)),
    ("december 3rd", "en-US", (2027, 12, 3)),
])
def test_date_in(text, lang, expected):
    assert wod.date_in(text, lang, ANCHOR) == datetime.date(*expected)


@pytest.mark.parametrize("text,lang", [("banana", "en-US"), ("am 12", "de-DE")])
def test_date_in_none(text, lang):
    with pytest.raises(ValueError):
        wod.date_in(text, lang, ANCHOR)
