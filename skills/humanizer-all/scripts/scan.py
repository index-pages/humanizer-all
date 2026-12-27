#!/usr/bin/env python3
"""Flag machine-writing and translationese patterns in a text.

Standard library only, Python 3.8+. Reads the rule pack for one language
from ../rules/<lang>.json and prints every hit with its line and rule.

    python3 scan.py --lang fr draft.md
    python3 scan.py --lang de --json < draft.txt
    python3 scan.py --list

The output is a list of places to look at, not a verdict. It says nothing
about who or what wrote the text.
"""
import argparse
import json
import re
import sys
from pathlib import Path

RULES_DIR = Path(__file__).resolve().parent.parent / "rules"
SEVERITIES = ("strong", "medium", "weak")
FLAG_MAP = {"i": re.IGNORECASE, "m": re.MULTILINE, "s": re.DOTALL}
# Scripts written without spaces between words: count characters instead.
UNSPACED = re.compile(
    "[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\u0e00-\u0e7f]"
)
# U+200C joins the parts of one Persian word; it is not a word break.
# Devanagari vowel signs are marks, not letters, but they sit inside words.
LETTER = r"(?:[^\W\d_]|[\u0900-\u0963\u0970-\u097f])"
WORD = re.compile(LETTER + r"+(?:['\u2019\-\u200c]" + LETTER + r"+)*")
# Quotation pairs whose content is hidden from most rules: what someone
# else said is not the author's style. Packs can add pairs ("quote_pairs").
QUOTE_PAIRS = ("\u00ab\u00bb", "\u201e\u201c", "\u201e\u201d", "\u201c\u201d",
               "\u300c\u300d", "\u300e\u300f", '""')
QUOTE_CHARS = set("\u00ab\u00bb\u201e\u201c\u201d\u300c\u300d\u300e\u300f"
                  "\u2039\u203a\"")
FENCE = re.compile(r"^(```|~~~)")
# A URL ends at whitespace, a closing bracket, or CJK text and punctuation,
# which follow a link without a space in Chinese and Japanese.
URL = re.compile(
    "https?://[^\\s)>\\]\u3000-\u303f\u3040-\u30ff\u4e00-\u9fff\uff00-\uffef"
    "\u201c\u201d\u2018\u2019]+"
)


def read_text(path):
    if path in (None, "-"):
        data = sys.stdin.buffer.read()
    else:
        data = Path(path).read_bytes()
    return data.decode("utf-8-sig", errors="replace").replace("\r\n", "\n")


def blank(match):
    return " " * len(match.group(0))


def mask_code(text):
    """Blank out fenced and inline code, keeping offsets."""
    out, in_fence = [], False
    for line in text.split("\n"):
        if FENCE.match(line.strip()):
            in_fence = not in_fence
            out.append(" " * len(line))
        elif in_fence:
            out.append(" " * len(line))
        else:
            out.append(line)
    return re.sub(r"`[^`\n]+`", blank, "\n".join(out))


def mask_quotes(text, pairs):
    """Blank out what stands between quotation marks; the marks stay."""
    for pair in pairs:
        opener, closer = re.escape(pair[0]), re.escape(pair[1])
        text = re.sub(
            "(?<=%s)[^%s%s\n]{1,400}(?=%s)" % (opener, opener, closer, closer),
            blank, text)
    return text


def unit_count(text):
    """Words, or characters/2 for scripts without spaces."""
    unspaced = len(UNSPACED.findall(text))
    words = len(WORD.findall(UNSPACED.sub(" ", text)))
    return words + unspaced // 2


def compile_rule(rule, lang=""):
    if "lemmas" in rule:
        # Word forms for Russian and Ukrainian; see morph.py.
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import morph
        return morph.LemmaMatcher(rule["lemmas"], lang, rule.get("gap", 0))
    flags = re.UNICODE
    for ch in rule.get("flags", ""):
        flags |= FLAG_MAP.get(ch, 0)
    if "pattern" in rule:
        return re.compile(rule["pattern"], flags)
    if "words" not in rule:
        raise KeyError("pattern or words")
    words = sorted(rule["words"], key=len, reverse=True)
    body = "|".join(re.escape(w) for w in words)
    if rule.get("boundary", True):
        body = r"(?<![^\W_])(?:" + body + r")(?![^\W_])"
    return re.compile(body, flags | re.IGNORECASE)


def prepare(text, pack):
    """Apply the pack's text normalisation. Newlines are never touched."""
    # The soft hyphen is a layout hint that site software leaves inside
    # words; it is dropped for every language so that rules see whole words.
    strip = "\u00ad" + (pack.get("strip") or "")
    text = text.translate({ord(ch): None for ch in strip})
    if pack.get("turkic_lower"):
        text = text.replace("\u0130", "i").replace("I", "\u0131").lower()
    return text


# Common codes for packs that are named differently here. The value is the
# pack and, where the code implies one, the variety.
ALIASES = {
    "zh": ("zh-hans", None), "zh-cn": ("zh-hans", None),
    "zh-sg": ("zh-hans", None), "zh-my": ("zh-hans", None),
    "zh-tw": ("zh-hant", "tw"), "zh-hk": ("zh-hant", "hk"),
    "zh-mo": ("zh-hant", "hk"),
    "nb": ("no", "nb"), "nn": ("no", "nn"),
    "in": ("id", None), "iw": ("he", None),
}


def resolve_lang(code):
    """Map a language tag (pt-BR, zh_TW, nb, EN-us) to (pack, variety).

    The variety is None when the tag names none; the pack's main variety
    then applies. An unknown tag comes back unchanged, in lower case.
    """
    tag = code.strip().lower().replace("_", "-")
    names = available()
    if tag in names:
        return tag, None
    if tag in ALIASES:
        return ALIASES[tag]
    parts = tag.split("-")
    # Region: two letters or three digits. Script subtags (four letters)
    # carry no variety of their own, except for Chinese.
    region = next((p for p in parts[1:]
                   if re.fullmatch(r"[a-z]{2}|\d{3}", p)), None)
    if parts[0] == "zh":
        if "hant" in parts:
            return "zh-hant", {"hk": "hk", "mo": "hk"}.get(region, region)
        if "hans" in parts:
            return "zh-hans", None
    base = parts[0] + ("-" + region if region else "")
    if base in ALIASES:
        return ALIASES[base]
    pack, variety = ALIASES.get(parts[0], (parts[0], None))
    if pack not in names:
        return tag, None
    if not region or variety:
        return pack, variety
    known = pack_varieties(pack)
    if region in known:
        return pack, region
    if pack == "pt":
        return pack, "pt"
    if pack == "ar" or not known:
        return pack, None
    # A region the pack has no rules for: pass it on, so that rules written
    # for one named region stay quiet.
    return pack, region


def pack_varieties(name):
    pack = json.loads((RULES_DIR / (name + ".json")).read_text(encoding="utf-8"))
    found = set()
    for rule in pack.get("rules", []):
        found.update(rule.get("variants") or ())
    return found


def load_pack(lang):
    path = RULES_DIR / (lang.lower() + ".json")
    if not path.is_file():
        sys.exit(
            "No rule pack for '%s'. Available: %s"
            % (lang, ", ".join(available()) or "none")
        )
    pack = json.loads(path.read_text(encoding="utf-8"))
    rules = list(pack.get("rules", []))
    common = RULES_DIR / "_common.json"
    if common.is_file():
        rules += json.loads(common.read_text(encoding="utf-8"))["rules"]
    compiled = []
    for rule in rules:
        try:
            compiled.append((rule, compile_rule(rule, pack.get("lang", lang))))
        except (re.error, KeyError, ValueError) as exc:
            print("skip rule %s: %s" % (rule.get("id"), exc), file=sys.stderr)
    return pack, compiled


def available():
    return sorted(p.stem for p in RULES_DIR.glob("*.json")
                  if not p.stem.startswith("_"))


def scan(text, compiled, pack=None, variant=None):
    pack = pack or {}
    # Without --variant the pack's main variety applies, so that rules for
    # another variety (Swiss spelling, Hong Kong vocabulary) stay quiet.
    variant = variant or pack.get("default_variant")
    # Three views of the text, all with the same line breaks:
    #   raw     code hidden; for rules marked "raw" (chat residue in links)
    #   quoted  code and links hidden; for rules about quotation marks
    #   plain   code, links and quoted words hidden; for everything else
    raw = prepare(mask_code(text), pack)
    quoted = URL.sub(blank, raw)
    pairs = QUOTE_PAIRS + tuple(pack.get("quote_pairs", ()))
    plain = mask_quotes(quoted, pairs)
    views = {}
    for name, view in (("raw", raw), ("quoted", quoted), ("plain", plain)):
        starts = [0]
        for match in re.finditer("\n", view):
            starts.append(match.end())
        views[name] = (view, starts)
    # "fold" maps look-alike letters to the standard ones, one for one (the
    # Romanian cedilla letters to the comma-below ones), so that word rules
    # match either spelling. A rule marked "nofold" sees the text as typed.
    fold = {ord(k): v for k, v in (pack.get("fold") or {}).items()
            if len(k) == 1 and len(v) == 1}
    folded = {name: (view.translate(fold), starts)
              for name, (view, starts) in views.items()} if fold else views
    lines = text.split("\n")
    units = max(unit_count(quoted), 1)
    results = []
    taken = []
    for rule, regex in compiled:
        only = rule.get("variants")
        if variant and only and variant.lower() not in only:
            continue
        if rule.get("raw"):
            masked, starts = views["raw"]
        elif rule.get("quotes") or QUOTE_CHARS & set(regex.pattern):
            masked, starts = views["quoted"]
        else:
            masked, starts = views["plain"]
        if not rule.get("nofold"):
            name = ("raw" if masked is views["raw"][0] else
                    "quoted" if masked is views["quoted"][0] else "plain")
            masked = folded[name][0]
        shared = rule["id"].startswith("x-")
        hits = []
        for match in regex.finditer(masked):
            if not match.group(0).strip():
                continue
            # A shared rule keeps quiet where the language's own rule
            # already reported the same spot.
            if shared and any(a < match.end() and match.start() < b
                              for a, b in taken):
                continue
            if not shared:
                taken.append((match.start(), match.end()))
            # Point at the first visible character of the match, not at a
            # line break the pattern started on.
            found = match.group(0)
            anchor = match.start() + len(found) - len(found.lstrip())
            lo, hi = 0, len(starts) - 1
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if starts[mid] <= anchor:
                    lo = mid
                else:
                    hi = mid - 1
            hits.append(
                {
                    "line": lo + 1,
                    "match": match.group(0).replace("\n", " ")[:80],
                    "context": lines[lo].strip()[:160],
                }
            )
        if not hits:
            continue
        per_1000 = len(hits) * 1000.0 / units
        # A rule may tolerate a few hits (min_hits) or a normal density
        # (max_per_1000) before it is worth reporting.
        if len(hits) < rule.get("min_hits", 1):
            continue
        limit = rule.get("max_per_1000")
        if limit is not None and per_1000 <= limit:
            continue
        results.append(
            {
                "id": rule["id"],
                "name": rule.get("name", rule["id"]),
                "severity": rule.get("severity", "medium"),
                "note": rule.get("note", ""),
                "count": len(hits),
                "per_1000": round(per_1000, 1),
                "hits": hits,
            }
        )
    results.sort(key=lambda r: (SEVERITIES.index(r["severity"])
                                if r["severity"] in SEVERITIES else 1,
                                -r["count"]))
    return {"tool": "humanizer-all scan", "units": units, "rules_run": len(compiled), "findings": results}


def print_report(report, lang, limit):
    findings = report["findings"]
    total = sum(f["count"] for f in findings)
    print("humanizer-all scan %s: %d places to look at, %d rules hit of %d, ~%d words"
          % (lang, total, len(findings), report["rules_run"], report["units"]))
    for f in findings:
        print("\n[%s] %s  %s  x%d" % (f["severity"], f["id"], f["name"],
                                      f["count"]))
        if f["note"]:
            print("    " + f["note"])
        for hit in f["hits"][:limit]:
            print("    line %d: %s" % (hit["line"], hit["match"]))
        if len(f["hits"]) > limit:
            print("    ... %d more" % (len(f["hits"]) - limit))


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("file", nargs="?", help="text file, or stdin")
    parser.add_argument("--lang", help="language code, e.g. fr, pt, zh-hans; tags such "
                             "as pt-BR, zh-TW or nb are understood")
    parser.add_argument("--variant",
                        help="regional variety, e.g. tw, hk, br, pt; rules "
                             "limited to other varieties are skipped")
    parser.add_argument("--json", action="store_true", help="JSON output")
    parser.add_argument("--list", action="store_true",
                        help="list available rule packs")
    parser.add_argument("--max-hits", type=int, default=5,
                        help="hits shown per rule (default 5)")
    args = parser.parse_args()
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    if args.list:
        print("\n".join(available()))
        return
    if not args.lang:
        parser.error("--lang is required (see --list)")
    lang, variety = resolve_lang(args.lang)
    pack, compiled = load_pack(lang)
    report = scan(read_text(args.file), compiled, pack,
                  args.variant or variety)
    if args.json:
        json.dump(report, sys.stdout, ensure_ascii=False, indent=2)
        print()
    else:
        print_report(report, lang, args.max_hits)


if __name__ == "__main__":
    main()
