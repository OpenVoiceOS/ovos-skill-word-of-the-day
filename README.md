# Word Of The Day
<!-- agent-hint
covers: what the skill does, how to install it, and what to say to it
source: __init__.py, locale/en-US/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill speaks the word of the day and its definition. It also repeats the word that it gave on an earlier day, and it spells that word.

The word comes from a dictionary site for the language of your request:

| Language | Site |
| :--- | :--- |
| Portuguese | [Dicionário Priberam](https://dicionario.priberam.org/) |
| French | [Wiktionnaire](https://fr.wiktionary.org/) |
| Catalan | [RodaMots](https://rodamots.cat/) |
| English | [Dictionary.com](https://www.dictionary.com/e/word-of-the-day) |
| Galician | [Portal das Palabras](https://portaldaspalabras.gal/) |

The Priberam parser does not read the pages of the site, so a Portuguese request gets the answer "I don't know the word of the day" in Portuguese ([issue #99](https://github.com/OpenVoiceOS/ovos-skill-word-of-the-day/issues/99)).

The skill has sentences in more languages than these. In those languages it answers that it does not know the word of the day. To add a language, open an issue or a pull request with a site that publishes a word of the day.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-word-of-the-day
```

The stable release on PyPI answers only the word of the day. The past words and the spelling are in the prereleases, so the command allows them.

Run the command in the environment that runs OpenVoiceOS, then restart OpenVoiceOS. The word of the day needs an internet connection. It needs no API key.

## What to say

| You say | Result | It answers |
| :--- | :--- | :--- |
| "what is the word of the day" | reads the word from the site, and shows the definition on a screen | "The word of the day is {word}", then the definition |
| "spell that" | spells the last word that the skill gave you | "{word} is spelled {letters}" |
| "what was yesterday's word" | repeats the word that the skill gave yesterday | "The word of the day is {word}" |
| "what was the word of the day on {date}" | repeats the word that the skill gave on that date. Say a calendar date with its year | "The word of the day is {word}" |

"spell that" works only as a follow-up, after the skill gave you a word. The past words are only those that someone asked for on that day. With no word for the date, the skill says "I don't have a word recorded for that day" or "I only know words from days I was asked".

A date without a year, such as "december 3rd", means the next such date. A weekday name alone, such as "Monday", means today or the next such day. So the skill does not find the word of the past day that you mean ([chronologia issue #1888](https://github.com/TigreGotico/chronologia/issues/1888)). "yesterday" and "last Monday" work.

You can ask in other languages too: "diz-me a palavra do dia" (pt-PT), "quel est le mot du jour" (fr-FR), "quin és el mot del dia" (ca-ES). [Voice commands](docs/voice-commands.md) has a sentence for each language.

## Settings

The skill has no settings for you to set. It keeps the words that it gave under the `word_history` key of its settings.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Voice commands](docs/voice-commands.md) | every intent, the follow-up rules, and the support for each language |
| [Word sources](docs/word-sources.md) | where each word comes from, what the skill stores, and what happens when a site fails |
| [Technical manual](https://openvoiceos.github.io/beta-technical-manual/ecosystem-index/) | the list of OpenVoiceOS repositories, which includes this skill |

## Credits

* [Fatima Mohamed](https://github.com/adropofilm/word-of-the-day-skill): the idea for the skill

## License

[Apache License 2.0](LICENSE)
