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

`past_word` reads the date from your sentence in the language of the request. When the sentence names no date, the skill answers for yesterday. When a sentence with a `{date}` gives a date that the skill cannot read, it answers that it has no word.

## Follow-up: spell the word

`spell_wod` works only when the session holds a word from this skill. `word_of_the_day` and `past_word` put the word in the session context. The context stays for the next 3 sentences of the same session. Without it, "spell that" does not reach this skill.

## Other wordings

With the `ovos-m2v-pipeline` intent matcher, many wordings of the spell request that are not in the `.intent` files reach `word_of_the_day`, or no skill. A question about the meaning of a word can reach `word_of_the_day`. [Issue #89](https://github.com/OpenVoiceOS/ovos-skill-word-of-the-day/issues/89) lists the sentences.

## Languages

The skill loads its sentences for the `lang` and the `secondary_langs` of `mycroft.conf`. A language with a site gets a word. A language with sentences and no site gets the "I don't know" answer in that language.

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

The site depends only on the language part of the tag, so `en-GB` uses the same site as `en-US`. Portuguese is the exception: `pt-BR` gets the Brazilian form of the word, and every other `pt` tag gets the European form.

Some sentences are machine translations: all of es-CO, fa-IR, pl-PL and ru-RU, and the `past_word` and `spell_wod` sentences of ca-ES, da-DK, de-DE, es-ES, fr-FR, gl-ES and pt-PT. A native speaker can correct them through OVOS Localize.

---
[Home](index.md) · [Next →](word-sources.md)
