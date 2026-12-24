# Word sources
<!-- agent-hint
covers: the dictionary sites, the word history, the session context and the failure behaviour
source: __init__.py
generated: no
verify: python3 docs/check_examples.py
see: voice-commands.md
-->

This page says where each word comes from, what the skill keeps, and what happens when a site fails.

## Sites

| Site | Language of the request | Web requests for one word |
| :--- | :--- | :--- |
| www.dictionary.com | en | 1 |
| fr.wiktionary.org | fr | 1 |
| dicionario.priberam.org | pt | 2 |
| portaldaspalabras.gal | gl | 2 |
| rodamots.cat | ca | 2 |

For French, the skill reads the main page of the French Wiktionary through its API. For English, it reads the word of the day page. For the other three sites, it reads the front page, follows the link to the word, and reads that page.

The definition is in the language of the site. The skill reads the HTML of each page, so a change of a site can stop that language. The parser for dicionario.priberam.org does not read the pages of that site, so Portuguese requests get no word ([issue #99](https://github.com/OpenVoiceOS/ovos-skill-word-of-the-day/issues/99)).

## When a site fails

A request has a timeout of 20 seconds. When a request or the reading of a page fails, the skill says that it does not know the word of the day. The log holds the error, with the text "Failed to retrieve word of the day".

## Word history

`word_of_the_day` stores each word under the date of the request, in the `word_history` key of the skill settings. The history has these limits:

- It keeps 30 dates. The oldest date goes first.
- It keeps one word for each date. A second request on the same day replaces the word, also in another language.
- All sessions and languages of one skill install share it.
- It holds only words that the skill spoke. The skill does not fetch the word of a past day from a site.

## Session context

`word_of_the_day` and `past_word` write the word to the private context key `ovos-skill-word-of-the-day.openvoiceos:prev_wod_word` of the session, for 3 turns. `spell_wod` requires that key. Each session has its own word to spell.

---
[← Prev](voice-commands.md) · [Home](index.md)
