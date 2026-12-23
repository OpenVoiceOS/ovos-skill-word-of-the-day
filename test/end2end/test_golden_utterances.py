"""Golden rows route to their intent on the m2v prototype pipeline, and
negative rows reach no intent of this skill."""
import json
from pathlib import Path

import pytest
from ovos_bus_client.message import Message
from ovos_bus_client.session import Session
from ovoscope.routing import TALLY, get_prototype_minicroft

SKILL_ID = "ovos-skill-word-of-the-day.openvoiceos"
END2END_DIR = Path(__file__).parent


def _rows(prefix):
    rows = []
    for path in sorted(END2END_DIR.glob(f"{prefix}*.jsonl")):
        rows += [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()
                 if line.strip()]
    return rows


GOLDEN = _rows("golden_utterances_")
NEGATIVE = _rows("negative_utterances_")
_booted = {}

_ISSUE_89 = "OpenVoiceOS/ovos-skill-word-of-the-day#89"

# Rows that m2v routes wrong (issue #89). They are expected failures, so they stay out of the routing tally.
_KNOWN_MISSES = {
    ("ca-ES", "com s'escriu aquesta paraula"): _ISSUE_89,
    ("ca-ES", "com s'escriu la paraula del dia"): _ISSUE_89,
    ("ca-ES", "em pots lletrejar aquesta paraula, si et plau"): _ISSUE_89,
    ("ca-ES", "lletreja-la lletra per lletra"): _ISSUE_89,
    ("ca-ES", "què vol dir la paraula serendipitat"): _ISSUE_89,
    ("da-DK", "hvad betyder ordet fornuft"): _ISSUE_89,
    ("da-DK", "hvordan skriver man dagens ord"): _ISSUE_89,
    ("da-DK", "hvordan staves det"): _ISSUE_89,
    ("da-DK", "kan du stave det ord for mig"): _ISSUE_89,
    ("da-DK", "stav ordet bogstav for bogstav"): _ISSUE_89,
    ("de-DE", "buchstabiere es mir bitte buchstabe für buchstabe"): _ISSUE_89,
    ("de-DE", "kannst du mir dieses wort buchstabieren"): _ISSUE_89,
    ("de-DE", "was bedeutet das wort sehnsucht"): _ISSUE_89,
    ("de-DE", "wie schreibe ich das heutige wort richtig"): _ISSUE_89,
    ("de-DE", "wie wird das geschrieben"): _ISSUE_89,
    ("en-US", "ask wordnet about word"): _ISSUE_89,
    ("en-US", "could you spell that word for me please"): _ISSUE_89,
    ("en-US", "how is that word spelled"): _ISSUE_89,
    ("en-US", "please spell the word out letter by letter"): _ISSUE_89,
    ("en-US", "which letters make up that word"): _ISSUE_89,
    ("en-US", "which word did you pick for the 12th"): _ISSUE_89,
    ("es-CO", "cómo es que se escribe esa palabra"): _ISSUE_89,
    ("es-CO", "cómo se escribe bien la palabra de hoy"): _ISSUE_89,
    ("es-CO", "deletréemela letra por letra"): _ISSUE_89,
    ("es-CO", "me puede deletrear esa palabra"): _ISSUE_89,
    ("es-CO", "qué significa la palabra efímero"): _ISSUE_89,
    ("es-ES", "cómo se escribe correctamente la palabra de hoy"): _ISSUE_89,
    ("es-ES", "cómo se escribe esa palabra"): _ISSUE_89,
    ("es-ES", "deletréamela letra por letra"): _ISSUE_89,
    ("es-ES", "me puedes deletrear esa palabra"): _ISSUE_89,
    ("es-ES", "qué significa la palabra efímero"): _ISSUE_89,
    ("eu-ES", "hitza letraz letra esan iezadazu"): _ISSUE_89,
    ("eu-ES", "letreiatuko zenuke hitz hori"): _ISSUE_89,
    ("eu-ES", "nola idazten da eguneko hitza"): _ISSUE_89,
    ("eu-ES", "nola idazten da hitz hori"): _ISSUE_89,
    ("fa-IR", "آن کلمه را برایم هجی کن"): _ISSUE_89,
    ("fa-IR", "این کلمه چطور نوشته می‌شود"): _ISSUE_89,
    ("fa-IR", "معنی کلمه آرامش چیست"): _ISSUE_89,
    ("fa-IR", "می‌شود کلمه روز را هجی کنی"): _ISSUE_89,
    ("fa-IR", "کلمه ای که دوازدهم گفتی چه بود"): _ISSUE_89,
    ("fa-IR", "کلمه را حرف به حرف بگو"): _ISSUE_89,
    ("fr-FR", "comment on écrit le mot d'aujourd'hui"): _ISSUE_89,
    ("fr-FR", "comment s'écrit ce mot"): _ISSUE_89,
    ("fr-FR", "peux-tu m'épeler ce mot"): _ISSUE_89,
    ("fr-FR", "épelle-moi ce mot lettre par lettre"): _ISSUE_89,
    ("gl-ES", "como se escribe a palabra do día"): _ISSUE_89,
    ("gl-ES", "como se escribe esa palabra"): _ISSUE_89,
    ("gl-ES", "deletréamela letra a letra"): _ISSUE_89,
    ("gl-ES", "podes deletrearme esa palabra"): _ISSUE_89,
    ("gl-ES", "que significa a palabra efémero"): _ISSUE_89,
    ("it-IT", "che cosa significa la parola effimero"): _ISSUE_89,
    ("it-IT", "come si scrive la parola che hai detto"): _ISSUE_89,
    ("it-IT", "dimmi le lettere di quella parola"): _ISSUE_89,
    ("it-IT", "mi scandisci questa parola lettera per lettera"): _ISSUE_89,
    ("it-IT", "mi spieghi come si scrive questa parola"): _ISSUE_89,
    ("kab", "bɣiɣ ad ssneɣ amek ara t-id-taruḍ"): _ISSUE_89,
    ("kab", "bɣiɣ ad ssneɣ awal n wass-a"): _ISSUE_89,
    ("kab", "bɣiɣ ad ssneɣ awal n yiḍelli"): _ISSUE_89,
    ("kab", "sefru-t i yi, ma ulac aɣilif"): _ISSUE_89,
    ("kab", "sekcem-it-id s isekkilen i yi"): _ISSUE_89,
    ("kab", "tzemreḍ ad tsefruḍ awal-a"): _ISSUE_89,
    ("nl-NL", "hoe schrijf je het woord van de dag"): _ISSUE_89,
    ("nl-NL", "hoe wordt dat woord gespeld"): _ISSUE_89,
    ("nl-NL", "kun je dat woord voor me spellen"): _ISSUE_89,
    ("nl-NL", "spel het letter voor letter"): _ISSUE_89,
    ("nl-NL", "wat betekent het woord vluchtig"): _ISSUE_89,
    ("nl-NL", "welk woord kwam er op de twaalfde"): _ISSUE_89,
    ("pl-PL", "co znaczy słowo ulotny"): _ISSUE_89,
    ("pl-PL", "czy możesz przeliterować to słowo"): _ISSUE_89,
    ("pl-PL", "jak się pisze słowo dnia"): _ISSUE_89,
    ("pl-PL", "podaj to słowo litera po literze"): _ISSUE_89,
    ("pl-PL", "przeliteruj mi to słowo, proszę"): _ISSUE_89,
    ("pt-BR", "como é que se escreve essa palavra"): _ISSUE_89,
    ("pt-BR", "me diz as letras dessa palavra"): _ISSUE_89,
    ("pt-BR", "o que significa a palavra efêmero"): _ISSUE_89,
    ("pt-BR", "pode me soletrar essa palavra"): _ISSUE_89,
    ("pt-BR", "pode soletrar devagar essa palavra"): _ISSUE_89,
    ("pt-PT", "como é que se escreve a palavra de hoje"): _ISSUE_89,
    ("pt-PT", "diz-me as letras dessa palavra"): _ISSUE_89,
    ("pt-PT", "o que significa a palavra efémero"): _ISSUE_89,
    ("pt-PT", "podes soletrar-me essa palavra"): _ISSUE_89,
    ("pt-PT", "soletra essa palavra letra a letra"): _ISSUE_89,
    ("ru-RU", "как пишется слово дня"): _ISSUE_89,
    ("ru-RU", "назови это слово по буквам"): _ISSUE_89,
    ("ru-RU", "продиктуй мне буквы этого слова"): _ISSUE_89,
    ("ru-RU", "произнеси это слово по буквам, пожалуйста"): _ISSUE_89,
    ("ru-RU", "что означает слово эфемерный"): _ISSUE_89,
    ("sv-SE", "hur skriver man det ordet"): _ISSUE_89,
    ("sv-SE", "hur stavas ordet för dagen"): _ISSUE_89,
    ("sv-SE", "kan du stava det där ordet"): _ISSUE_89,
    ("sv-SE", "säg bokstäverna i det ordet"): _ISSUE_89,
    ("sv-SE", "vad betyder ordet flyktig"): _ISSUE_89,
}


@pytest.fixture(scope="module")
def engine_for():
    def engine(lang):
        if lang not in _booted:
            for minicroft in _booted.values():
                minicroft.stop()
            _booted.clear()
            _booted[lang] = get_prototype_minicroft([SKILL_ID], lang=lang)
        return _booted[lang].intents.pipeline_plugins["ovos-m2v-prototype-pipeline"]
    yield engine
    for minicroft in _booted.values():
        minicroft.stop()


def _routed(engine, row):
    session = Session(lang=row["lang"])
    if row.get("requires_context"):
        session.set_intent_context("prev_wod_word", "testword", owner_id=SKILL_ID)
    message = Message("recognizer_loop:utterance",
                      {"utterances": [row["utterance"]], "lang": row["lang"]},
                      {"lang": row["lang"], "session": session.serialize()})
    match = engine.match_low([row["utterance"]], row["lang"], message)
    return [match.match_type] if match else []


def _row_id(row):
    return f"{row['lang']}:{row['utterance']}"


def _check_known_miss(row, routed_right):
    """A listed row stays out of TALLY: it xfails while it misses and fails
    once it routes right, so the list cannot go stale."""
    reason = _KNOWN_MISSES.get((row["lang"], row["utterance"]))
    if reason is None:
        return
    if routed_right:
        pytest.fail(f"routes right now: remove it from _KNOWN_MISSES ({reason})")
    pytest.xfail(reason)


@pytest.mark.parametrize("row", GOLDEN, ids=_row_id)
def test_golden_row_routes_to_its_intent(engine_for, row):
    fired = _routed(engine_for(row["lang"]), row)
    wanted = f"{SKILL_ID}:{row['intent_label']}"
    _check_known_miss(row, any(t.removesuffix(".intent") == wanted for t in fired))
    TALLY.assert_routed(row["utterance"], f"{SKILL_ID}:{row['intent_label']}", fired)


@pytest.mark.parametrize("row", NEGATIVE, ids=_row_id)
def test_negative_row_reaches_no_intent_of_the_skill(engine_for, row):
    fired = _routed(engine_for(row["lang"]), row)
    _check_known_miss(row, not any(t.startswith(f"{SKILL_ID}:") for t in fired))
    TALLY.assert_not_routed(row["utterance"],
                            [t for t in fired if t.startswith(f"{SKILL_ID}:")], fired)


def test_every_shipping_locale_has_a_golden_file():
    golden = {p.stem.split("_", 2)[2] for p in END2END_DIR.glob("golden_utterances_*.jsonl")}
    locale_root = END2END_DIR.parents[1] / "locale"
    shipping = {d.name for d in locale_root.iterdir() if d.is_dir() and any(d.rglob("*.intent"))}
    assert golden == shipping, f"golden files {sorted(golden ^ shipping)} differ from shipping locales"
