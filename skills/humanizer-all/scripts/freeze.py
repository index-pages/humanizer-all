#!/usr/bin/env python3
"""Check that an edit kept the facts: numbers, links, emails, code.

Standard library only, Python 3.8+. Compares the original text with the
edited one and lists every number, URL, email address, @handle and inline
code span that disappeared, appeared or changed its count.

    python3 freeze.py original.md edited.md
    python3 freeze.py --lang fr original.md edited.md --json

With --lang it also reads the "frozen" word lists in ../rules/<lang>.json
(negations, hedges and limit words) and warns when their count changed.

Exit code 0 when nothing differs, 1 when a number, link, email, handle or
code span differs. Word-count warnings never change the exit code. A
difference is a question for the editor, not always an error: "three" turned
into "3" shows up here and is fine.
"""
import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

_URL_END = ("\\s<>\")\\]\u3000-\u303f\u3040-\u30ff\u4e00-\u9fff\uff00-\uffef"
            "\u201c\u201d\u2018\u2019")
URL = re.compile("https?://[^%s]+|www\\.[^%s]+" % (_URL_END, _URL_END))
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
HANDLE = re.compile(r"(?<![\w@])@[A-Za-z0-9_]{2,}")
CODE = re.compile(r"`([^`\n]+)`")
# A number with optional separators (1,000.5 / 1.000,5 / 1 000 / 12:30).
# Includes the Arabic thousands (U+066C) and decimal (U+066B) separators.
# A space or apostrophe joins digits only as a thousands separator, so
# "4 14" stays two numbers and "1 200" is one.
NUMBER = re.compile(
    r"\d+(?:[.,:\u066b\u066c]\d+|[\u00a0\u202f\u2009' ]\d{3}(?!\d))*")
GROUPING = re.compile(r"[.,\u00a0\u202f\u2009\u066c' ](?=\d{3}(?:\D|$))")


def read_text(path):
    data = Path(path).read_bytes()
    return data.decode("utf-8-sig", errors="replace")


def fold_digits(text):
    """Map every Unicode decimal digit (Arabic-Indic, fullwidth...) to 0-9."""
    out = []
    for ch in text:
        if ch.isdigit() and not ("0" <= ch <= "9"):
            try:
                out.append(str(unicodedata.digit(ch)))
                continue
            except (TypeError, ValueError):
                pass
        out.append(ch)
    return "".join(out)


def normalise_number(raw):
    """Drop thousands separators, use '.' for the decimal mark."""
    value = GROUPING.sub("", raw).replace(" ", "")
    value = value.replace(",", ".").replace("\u066b", ".")
    if value.count(".") > 1:
        value = value.replace(".", "")
    return value.rstrip(".")


def extract(text):
    text = fold_digits(text)
    found = {}

    def take(name, regex, group=0, clean=None):
        nonlocal text
        items = []
        for match in regex.finditer(text):
            item = match.group(group)
            items.append(clean(item) if clean else item)
        found[name] = Counter(items)
        text = regex.sub(" ", text)

    take("code", CODE, 1)
    take("url", URL, clean=lambda u: u.rstrip(".,;:!?"))
    take("email", EMAIL, clean=str.lower)
    take("handle", HANDLE, clean=str.lower)
    take("number", NUMBER, clean=normalise_number)
    return found


def resolve_lang(code):
    """Accept the same language tags as scan.py (pt-BR, zh_TW, nb)."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        from scan import resolve_lang as resolve
    except ImportError:
        return code.strip().lower().replace("_", "-")
    return resolve(code)[0]


def load_pack(lang):
    path = Path(__file__).resolve().parent.parent / "rules" / (lang + ".json")
    if not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def strip_marks(text, pack):
    """Delete the characters the pack ignores (e.g. Arabic vowel marks)."""
    strip = pack.get("strip")
    return text.translate({ord(ch): None for ch in strip}) if strip else text


def count_words(text, words):
    """Count list entries; whole words where the script has word spacing."""
    def fold(value):
        value = unicodedata.normalize("NFC", value).lower()
        return re.sub("[\u00a0\u202f\u2009]", " ", value)

    text = fold(text)
    total = 0
    for word in words:
        word = fold(word)
        # "ne*" matches any word starting with ne, "*n't" any word ending
        # in n't; without a star the entry is a whole word, or a plain
        # substring in scripts written without spaces.
        head, tail = word.startswith("*"), word.endswith("*")
        core = word.strip("*")
        if not core:
            continue
        spaced = core[:1].isalpha() and ord(core[0]) < 0x0E00
        pattern = re.escape(core)
        if spaced or head or tail:
            left = r"\w*" if head else ""
            right = r"\w*" if tail else ""
            pattern = (r"(?<![^\W_])" + left + pattern + right
                       + r"(?![^\W_])")
        total += len(re.findall(pattern, text))
    return total


def word_warnings(lang, original, edited):
    warnings = {}
    pack = load_pack(lang)
    original, edited = strip_marks(original, pack), strip_marks(edited, pack)
    for kind, words in pack.get("frozen", {}).items():
        words = [strip_marks(word, pack) for word in words]
        before, after = count_words(original, words), count_words(edited, words)
        if before != after:
            changed = []
            for word in words:
                was, now = count_words(original, [word]), count_words(edited, [word])
                if was != now:
                    changed.append("%s %d>%d" % (word, was, now))
            warnings[kind] = {"before": before, "after": after,
                              "words": changed}
    return warnings


def compare(before, after):
    diff = {}
    for kind in before:
        lost = before[kind] - after[kind]
        gained = after[kind] - before[kind]
        if lost or gained:
            diff[kind] = {
                "missing": sorted(lost.elements()),
                "added": sorted(gained.elements()),
            }
    return diff


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("original")
    parser.add_argument("edited")
    parser.add_argument("--lang", help="language code for word-count checks")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    original, edited = read_text(args.original), read_text(args.edited)
    diff = compare(extract(original), extract(edited))
    warnings = word_warnings(resolve_lang(args.lang), original, edited) \
        if args.lang else {}
    if args.json:
        json.dump({"tool": "humanizer-all freeze", "differences": diff,
                   "warnings": warnings},
                  sys.stdout, ensure_ascii=False, indent=2)
        print()
        sys.exit(1 if diff else 0)
    print("humanizer-all freeze")
    for kind, change in warnings.items():
        print("warning: %s words went from %d to %d; check that no claim "
              "changed strength" % (kind, change["before"], change["after"]))
        if change.get("words"):
            print("    " + ", ".join(change["words"][:12]))
    if not diff:
        print("Numbers, links, emails, handles and code match.")
    else:
        for kind, change in diff.items():
            if change["missing"]:
                print("%s missing from the edit: %s"
                      % (kind, ", ".join(change["missing"])))
            if change["added"]:
                print("%s new in the edit: %s"
                      % (kind, ", ".join(change["added"])))
    sys.exit(1 if diff else 0)


if __name__ == "__main__":
    main()
