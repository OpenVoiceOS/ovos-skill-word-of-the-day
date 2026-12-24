"""Compare the tables of the pages with the source files. Exit 1 on a difference.

    python3 docs/check_examples.py

It reads the files as text and as a syntax tree, and imports only the standard library.
"""
import ast
import re
import sys
import tomllib
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
LOCALE = ROOT / "locale"
DOCS = ROOT / "docs"
SOURCE = (ROOT / "__init__.py").read_text(encoding="utf-8")
TREE = ast.parse(SOURCE)
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL", "da-DK", "kab",
           "hi-IN", "bn-IN", "mwr"]
errors = []
compared = 0


def check(where, expected, found):
    global compared
    compared += 1
    if expected != found:
        errors.append(f"{where}\n  expected: {expected}\n  on page:  {found}")


def table(page, header):
    """The cells of each row of the table that starts with this header."""
    body = page.read_text(encoding="utf-8").split(f"\n{header}\n")[1].split("\n\n")[0]
    return [[cell.strip().strip('`"') for cell in row.strip("|").split("|")]
            for row in body.splitlines()[1:]]


def expand(line):
    """Every sentence of one template line with (a|b) and [optional] parts."""
    match = re.search(r"\(([^()\[\]]*)\)|\[([^()\[\]]*)\]", line)
    if not match:
        return {" ".join(line.split())}
    options = match[1].split("|") if match[1] is not None else ["", *match[2].split("|")]
    return set().union(*(expand(line[:match.start()] + o + line[match.end():]) for o in options))


def sentences(lang, intent):
    path = LOCALE / lang / "intents" / f"{intent}.intent"
    lines = path.read_text(encoding="utf-8").splitlines()
    return set().union(*(expand(l.strip()) for l in lines if l.strip() and not l.startswith("#")))


def is_dialog(sentence):
    """True when an en-US dialog line gives this sentence, with any slot value."""
    for path in (LOCALE / "en-US").glob("*.dialog"):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip() and re.fullmatch(re.sub(r"\\\{\w+\\\}", ".+", re.escape(line.strip())), sentence):
                return True
    return False


constants = {node.targets[0].id: node.value.value for node in TREE.body
             if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant)}
functions = {node.name: node for node in ast.walk(TREE) if isinstance(node, ast.FunctionDef)}

# (variable, value, scraper) for each branch of the handler, in order
branches = []
node = next(n for n in ast.walk(functions["handle_word_of_the_day_intent"]) if isinstance(n, ast.If))
while isinstance(node, ast.If) and isinstance(node.body[0], ast.Assign):
    branches.append((node.test.left.id, node.test.comparators[0].value, node.body[0].value.func.id))
    node = node.orelse[0]


def scraper(tag):
    values = {"lang": tag.lower(), "primary_lang": tag.lower().split("-")[0]}
    return next((name for variable, value, name in branches if values[variable] == value), None)


def host(name):
    for n in ast.walk(functions[name]):
        url = constants.get(n.id) if isinstance(n, ast.Name) else getattr(n, "value", None)
        if isinstance(url, str) and url.startswith("https://"):
            return urlparse(url).netloc


locales = sorted(p.name for p in LOCALE.iterdir() if (p / "intents").is_dir())
intents = sorted(p.stem for p in (LOCALE / "en-US" / "intents").glob("*.intent"))
commands = DOCS / "voice-commands.md"

rows = table(commands, "| Intent | You say | It answers |")
check("voice-commands.md: intents", intents, sorted({r[0] for r in rows}))
for intent, sentence, answer in rows:
    check(f"{sentence!r} is in {intent}.intent", True, sentence in sentences("en-US", intent))
    check(f"{answer!r} is an en-US dialog line", True, is_dialog(answer))

rows = table(commands, "| Language | You say | Word site |")
listed = [r[0] for r in rows]
unsupported = [t for t in LEADERS if t not in locales]
check("voice-commands.md: language order",
      [t for t in LEADERS if t in locales or t in unsupported] + [t for t in locales if t not in LEADERS],
      listed)
for tag, sentence, site in rows:
    name = scraper(tag)
    if tag in unsupported:
        check(f"{tag}: not supported", ["not supported", "none"], [sentence, site])
        continue
    check(f"{tag}: {sentence!r} is in word_of_the_day.intent", True,
          sentence in sentences(tag, "word_of_the_day"))
    check(f"{tag}: word site", host(name) if name else "none", site)

expected = {}
for _, value, name in branches:
    primary = value.split("-")[0]
    gets = sum(isinstance(n, ast.Call) and getattr(n.func, "id", "") == "_http_get"
               for n in ast.walk(functions[name]))
    expected[host(name)] = [primary, str(gets)]
rows = table(DOCS / "word-sources.md", "| Site | Language of the request | Web requests for one word |")
check("word-sources.md: sites", sorted([h, *v] for h, v in expected.items()), sorted(rows))

sources = (DOCS / "word-sources.md").read_text(encoding="utf-8")
turns = set(re.findall(r"turns_remaining=(\d+)", SOURCE))
check("word-sources.md: timeout", [str(constants["REQUEST_TIMEOUT"])],
      re.findall(r"timeout of (\d+) seconds", sources))
check("word-sources.md: history size", [str(constants["MAX_WORD_HISTORY"])],
      re.findall(r"keeps (\d+) dates", sources))
check("word-sources.md: context turns", sorted(turns), re.findall(r"for (\d+) turns", sources))
check("voice-commands.md: context turns", sorted(turns),
      re.findall(r"next (\d+) sentences", commands.read_text(encoding="utf-8")))

readme = ROOT / "README.md"
for sentence, _, answer in table(readme, "| You say | Result | It answers |"):
    intent = next((i for i in intents if sentence in sentences("en-US", i)), None)
    check(f"README.md: {sentence!r} is an en-US sentence", True, intent is not None)
    check(f"README.md: {answer!r} starts with a dialog line", True, is_dialog(answer.split('"')[0]))
for sentence, tag in re.findall(r'"([^"]+)" \((\w+-\w+)\)', readme.read_text(encoding="utf-8")):
    check(f"README.md: {sentence!r} is in {tag}", True, sentence in sentences(tag, "word_of_the_day"))
check("README.md: sites", sorted(expected),
      sorted(urlparse(re.search(r"\((\S+)\)", site)[1]).netloc for _, site in table(readme, "| Language | Site |")))
for answer in re.findall(r'says "([^"]+)" or "([^"]+)"', readme.read_text(encoding="utf-8")):
    for line in answer:
        check(f"README.md: {line!r} is an en-US dialog line", True, is_dialog(line))

entry = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["entry-points"]["ovos.plugin.skill"]
check("AGENTS.md: entry point", True, all(f"`{k}`" in (ROOT / "AGENTS.md").read_text() for k in entry))

pages = sorted(p.name for p in DOCS.glob("*.md") if p.name != "index.md")
check("index.md: page list", pages, sorted(re.findall(
    r"^\| \[[^]]+\]\(([\w-]+\.md)\)", (DOCS / "index.md").read_text(encoding="utf-8"), re.M)))

print("\n".join(errors) or f"OK: {compared} comparisons, {len(rows)} sites, {len(listed)} languages")
sys.exit(bool(errors))
