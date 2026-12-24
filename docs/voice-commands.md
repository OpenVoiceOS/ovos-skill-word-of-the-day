# Voice commands
<!-- agent-hint
covers: the three intents, example sentences and answers, the follow-up rules, and the support for each language
source: __init__.py, locale/
generated: no
verify: python3 docs/check_examples.py
see: word-sources.md
-->

This page shows what you can say to the skill, what it answers, and which languages it supports.

## Intents

| Intent | You say | It answers |
| :--- | :--- | :--- |
| `word_of_the_day` | "tell me the word of the day" | "The word of the day is {word}" |
| `word_of_the_day` | "what is the word of the day" | "The word of the day is {word}" |
| `word_of_the_day` | "what's today's word" | "I don't know the word of the day" |
| `past_word` | "what was yesterday's word" | "The word of the day is {word}" |
| `past_word` | "what was the word of the day on {date}" | "I don't have a word recorded for that day" |
| `past_word` | "tell me yesterday's word" | "I only know words from days I was asked" |
| `spell_wod` | "spell that" | "{word} is spelled {letters}" |
| `spell_wod` | "how do you spell it" | "{word} is spelled {letters}" |

Each row shows one possible answer:

- `word_of_the_day` speaks the word, then the definition from the site. It also shows the definition on a screen, with the word as the title. When it cannot get a word, it says "I don't know the word of the day".
- `past_word` speaks only the word. With no word for the date, it picks one of the two "no word" answers at random.
- `spell_wod` says each character of the word with a full stop after it, for example "b. o. o. k." for "book".

The `.intent` files in `locale/<lang>/intents/` hold all the sentences.

## The date of a past word

`past_word` reads the date from your sentence in the language of the request. When the sentence names no date, the skill answers for yesterday. When the intent matcher fills the `{date}` slot and the skill cannot read that date, it answers that it has no word. The `ovos-m2v-pipeline` matcher does not fill the slot. With it, a date that the skill cannot read gets the answer for yesterday.

A date without a year means the next such date. On December 14, "december 3rd" is a day in the next year, so the skill has no word for it. Say the year too. A weekday name alone, such as "Monday", means today when today is that day, and the next such day otherwise. Say "last Monday". [chronologia issue #1888](https://github.com/TigreGotico/chronologia/issues/1888) tracks this limit.

## Follow-up: spell the word

`spell_wod` works only when the session holds a word from this skill. `word_of_the_day` and `past_word` put the word in the session context. The context stays for the next 3 sentences of the same session. Without it, "spell that" does not reach this skill.

## Other wordings

With the `ovos-m2v-pipeline` intent matcher, many wordings of the spell request that are not in the `.intent` files reach `word_of_the_day`, or no skill. A question about the meaning of a word can reach `word_of_the_day`. [Issue #89](https://github.com/OpenVoiceOS/ovos-skill-word-of-the-day/issues/89) lists the sentences.

## Languages

The skill loads its sentences for the `lang` and the `secondary_langs` of `mycroft.conf`. A language with a site gets a word, except Portuguese. A language with sentences and no site gets the "I don't know" answer in that language.

| Language | You say | Word site |
| :--- | :--- | :--- |
| pt-PT | "qual é a palavra do dia" | dicionario.priberam.org |
| pt-BR | "qual é a palavra do dia" | dicionario.priberam.org |
| es-CO | "cuál es la palabra del día" | none |
| fr-FR | "quel est le mot du jour" | fr.wiktionary.org |
| it-IT | "qual è la parola del giorno" | none |
| de-DE | "was ist das wort des tages" | none |
| nl-NL | "wat is het woord van de dag" | none |
| da-DK | "hvad er dagens ord" | none |
| kab | "dacu-t wawal n wass" | none |
| hi-IN | not supported | none |
| bn-IN | not supported | none |
| mwr | not supported | none |
| ca-ES | "quin és el mot del dia" | rodamots.cat |
| en-US | "what is the word of the day" | www.dictionary.com |
| es-ES | "cuál es la palabra del día" | none |
| eu-ES | "zein da eguneko hitza" | none |
| fa-IR | "کلمه روز چیست" | none |
| gl-ES | "cal é a palabra do día" | portaldaspalabras.gal |
| pl-PL | "jakie jest słowo dnia" | none |
| ru-RU | "какое слово дня" | none |
| sv-SE | "vad är dagens ord" | none |

The site depends only on the language part of the tag, so `en-GB` uses the same site as `en-US`. Portuguese is the exception: the parser looks for the Brazilian form of the word for `pt-BR`, and for the European form for every other `pt` tag. The Priberam parser does not read the pages of the site, so a `pt` request gets the "I don't know" answer ([issue #99](https://github.com/OpenVoiceOS/ovos-skill-word-of-the-day/issues/99)).

A machine wrote some of the sentences:

- all the sentences of pt-BR, it-IT, nl-NL, eu-ES, fa-IR, pl-PL, ru-RU and sv-SE
- the `past_word` and `spell_wod` sentences of pt-PT, fr-FR, de-DE, da-DK, ca-ES, es-ES and gl-ES
- most `spell_wod` sentences of kab

The es-CO sentences are a copy of es-ES. A native speaker can correct the sentences through OVOS Localize.

---
[Home](index.md) · [Next →](word-sources.md)
