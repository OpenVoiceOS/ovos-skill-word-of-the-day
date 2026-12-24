# ovos-skill-word-of-the-day

OpenVoiceOS skill that speaks the word of the day from a dictionary site, repeats past words and spells them.

## Map

| Path | Content |
| :--- | :--- |
| `__init__.py` | the whole skill: one `get_wod*` scraper for each site, and `WordOfTheDaySkill` |
| `locale/<lang>/` | `intents/*.intent`, `.dialog` files and `skill.json` |
| `test/unit/` | date, history and parser tests, with saved pages in `fixtures/` |
| `test/test_dictionary_wod.py` | the Dictionary.com parser and the handler |
| `test/end2end/` | routing tests on ovoscope, with golden sentences for each language and negative sentences for most of them |
| `test/live/` | the parsers against the real sites |
| `docs/` | user pages, index in `docs/index.md`, and the script that checks them |

The repository root is the package `ovos_skill_word_of_the_day` (`package-dir` in `pyproject.toml`). The entry point is `ovos-skill-word-of-the-day.openvoiceos` in the group `ovos.plugin.skill`.

## Setup and test

```bash
uv venv && uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/python -m pytest test/unit test/test_dictionary_wod.py   # build-tests.yml
.venv/bin/python -m pytest test/end2end/                           # ovoscope.yml
.venv/bin/python -m pytest test/live/                              # check-parsers.yml, needs a network
ruff check .                                                       # lint.yml, informational
```

`coverage.yml` runs `test/test_dictionary_wod.py`. `check-parsers.yml` runs on a schedule. It reports success even when a parser test fails, because it pipes pytest into `tee` without `pipefail`. Read the log of the run to see the result for each site.

## Rules

- Open pull requests against `dev`. Never edit `version.py`: the release workflow writes it.
- Every locale with an `.intent` file has a golden file in `test/end2end/` (`test_every_shipping_locale_has_a_golden_file`).
- `_KNOWN_MISSES` in `test_golden_utterances.py` lists the sentences of issue #89. A listed row that routes correctly fails the test, so remove it from the list.
- `spell_wod` requires the private context `prev_wod_word` (`test_private_followup_context.py`).
- `test_spell_wod_parity.py` holds its own list of the en-US spell phrasings. No test compares it with `spell_wod.intent`.
- `skill-check.yml` fails when the `locale/en-US/` directory is missing. It does not fail for one missing file in it.
- After a change of a page, a locale file or the skill, run `python3 docs/check_examples.py`. It compares the tables of the pages with the source.
