#!/usr/bin/env python3
"""Word forms for Russian and Ukrainian without any package.

A rule can name dictionary forms ("lemmas") instead of spelling out a
regular expression for every ending:

    {"id": "ru-role", "lemmas": ["играть роль/n"], "gap": 2, ...}

Each word of a phrase is turned into "stem + any ending of its class":

    verbs       end in -ть, -ться, -ти, -чь (uk: -ти, -тися)   recognised
    adjectives  end in -ый, -ий, -ой (uk: -ий, -ій)            recognised
    nouns       must be marked: роль/n
    anything else, or a word marked /x, is matched as written

/v, /a and /n force a class: часть/n is a noun although it ends in -ть.

The endings are tables, not a dictionary, so a few impossible forms are
accepted and stems that change (бежать: бегу) are not followed. If the
package pymorphy3 is already installed, scan.py uses it to confirm each
candidate; nothing is installed for that.
"""
import re

LETTERS = "а-яёіїєґ"
EDGE_L = r"(?<![^\W_])"
EDGE_R = r"(?![^\W_])"

ADJ = {
    "ru": "ый ий ой ая яя ое ее ые ие ого его ому ему ым им ом ем ём ую юю "
          "ей ых их ыми ими".split(),
    "uk": "ий ій а я е є і ї ого ього ому ьому им ім ої ьої ій у ю ою ьою "
          "их іх ими іми".split(),
}
ADJ_SHORT = {"ru": ["", "а", "о", "е", "ы", "и"], "uk": []}
NOUN = {
    "ru": [""] + "а я у ю о е ё ы и ь й ом ем ём ой ей ёй ою ею ью ов ев ёв "
                 "ам ям ами ями ах ях".split(),
    "uk": [""] + "а я у ю о е є і и ї ь й ом ем єм ою ею єю ів їв ей ам ям "
                 "ами ями ах ях ові еві єві".split(),
}
# Look like adjectives or verbs, but do not inflect that way.
FIXED = set("собой тобой мной порой домой долой почти пусть хотя ".split())
REFLEXIVE = {"ru": "(?:ся|сь)", "uk": "(?:ться|ся|сь)"}


def _alt(items):
    items = sorted(set(items), key=len, reverse=True)
    return "(?:" + "|".join(items) + ")"


# Present stems that the endings alone cannot give, by the end of the verb.
IRREGULAR_RU = (
    ("крыть", "кро"), ("вести", "вед"), ("нести", "нес"), ("везти", "вез"),
    ("принять", "прим"), ("понять", "пойм"), ("занять", "займ"),
    ("стать", "стан"), ("начать", "начн"), ("брать", "бер"),
    ("писать", "пиш"), ("казать", "каж"), ("искать", "ищ"),
)
PRESENT_RU = ["у", "ю", "ешь", "ет", "ем", "ете", "ут", "ют", "и", "ите",
              "й", "йте"]


def _verb_ru(word):
    reflexive = word.endswith("ся") or word.endswith("сь")
    base = word[:-2] if reflexive else word
    if base.endswith("чь"):
        stem = base[:-2]
        forms = [base, stem + "г" + _alt(["у", "ут", "ла", "ло", "ли"]),
                 stem + "ж" + _alt(["ешь", "ет", "ем", "ете", "ёшь", "ёт",
                                    "ём", "ёте"]),
                 stem + "к" + _alt(["у", "ут", "ла", "ло", "ли"]),
                 stem + "ч" + _alt(["ешь", "ет", "ем", "ете", "ёшь", "ёт",
                                    "ём", "ёте"]),
                 stem + "[гк]"]
        return forms, reflexive
    stem = base[:-2]                      # without -ть / -ти
    adj = _alt(ADJ["ru"])
    past = ["л", "ла", "ло", "ли", "в", "вши"]
    forms = [base] + [stem + p for p in past]
    forms.append(stem + "вш" + adj)
    forms.append(stem + "нн" + adj)
    forms.append(stem + "н" + _alt(["", "а", "о", "ы"]))
    forms.append(stem + "т" + _alt(ADJ["ru"] + ["", "а", "о", "ы"]))
    first = ["ю", "у", "ешь", "ет", "ем", "ете", "ют", "ут", "ёшь", "ёт",
             "ём", "ёте", "й", "йте", "я"]
    second = ["ю", "у", "ишь", "ит", "им", "ите", "ят", "ат", "и", "ите",
              "ь", "ьте", "я", "а"]
    present = []
    for ending, pres in IRREGULAR_RU:
        if base.endswith(ending):
            head = base[: -len(ending)]
            forms.append(head + pres + _alt(PRESENT_RU))
            forms.append(head + pres + _alt(["ущ", "ющ", "ш"]) + adj)
            if ending in ("вести", "нести", "везти"):   # вёл, вела, нёс
                forms.append(head + pres[:-1] + _alt(["л", "ла", "ло", "ли"])
                             if ending == "вести" else
                             head + pres + _alt(["", "ла", "ло", "ли"]))
                forms.append(head + pres + "енн" + adj)
                forms.append(head + pres + "ен" + _alt(["", "а", "о", "ы"]))
    if stem.endswith("ава") and len(stem) > 3 or base == "давать":
        # давать: даёт, дают; создавать: создаёт, создающий
        present.append((stem[:-2], first, ["ющ"]))
    if stem.endswith(("ова", "ева")):
        soft = "у" if stem.endswith("ова") else "ю"
        present.append((stem[:-3] + soft, first, ["ющ", "ем"]))
    elif stem.endswith("ну"):
        present.append((stem[:-1], first, ["ущ"]))
    elif stem.endswith("и"):
        root = stem[:-1]
        present.append((root, second, ["ящ", "ащ", "им", "енн", "ённ"]))
        soft = root
        if root[-1:] in "бпвмф":                     # укрепить: укреплю
            soft = root + "л"
        elif root.endswith("ст"):                    # упростить: упрощу
            soft = root[:-2] + "щ"
        elif root[-1:] in "дзстк":
            soft = root[:-1] + {"д": "ж", "з": "ж", "с": "ш", "т": "ч",
                                "к": "ч"}[root[-1]]
        if soft != root:
            forms.append(soft + _alt(["ю", "у"]))
            forms.append(soft + _alt(["енн", "ённ"]) + adj)
            forms.append(soft + _alt(["ен", "ён"]) + _alt(["", "а", "о", "ы"]))
    elif stem.endswith(("а", "я", "е")):
        present.append((stem, first, ["ющ", "ем"]))
        # Second conjugation: держать, слышать, стоять, смотреть, зависеть.
        if re.search("([жчшщ]а|оя|е)$", stem):
            plain = ["ю", "у", "ишь", "ит", "им", "ите", "ят", "ат"]
            present.append((stem[:-1], plain, ["ящ", "ащ", "им"]))
    else:
        present.append((stem, first + second, ["ущ", "ющ"]))
    for pres, endings, parts in present:
        forms.append(pres + _alt(endings))
        forms.append(pres + _alt(parts) + adj)
    return forms, reflexive


def _verb_uk(word):
    reflexive = word.endswith("ся") or word.endswith("сь")
    base = word[:-2] if reflexive else word
    stem = base[:-2]                      # without -ти
    adj = _alt(ADJ["uk"])
    forms = [base]
    # synthetic future: робитиму, робитимуть
    forms.append(base + _alt(["му", "меш", "ме", "мемо", "мете", "муть"]))
    forms += [stem + p for p in ("в", "ла", "ло", "ли", "вши")]
    forms.append(stem + _alt(["н", "т"]) + adj)
    forms.append(stem + _alt(["но", "то"]))
    first = ["ю", "у", "єш", "є", "ємо", "єте", "ють", "еш", "е", "емо",
             "ете", "уть", "й", "йте", "ймо", "ючи", "учи"]
    second = ["ю", "у", "иш", "ить", "имо", "ите", "ять", "ать", "и", "іть",
              "імо", "ь", "ьте", "ячи", "ачи", "їш", "їть", "їмо", "їте"]
    if stem.endswith(("ува", "юва")):
        forms.append(stem[:-2] + _alt(first))
    elif stem.endswith("ава"):            # давати: дає; відігравати: відіграє
        forms.append(stem[:-2] + _alt(first))
    elif stem.endswith("ну"):
        forms.append(stem[:-1] + _alt(first))
    elif stem.endswith(("и", "і", "ї")):
        root = stem[:-1]
        forms.append(root + _alt(second + ["те", "мо"]))
        forms.append(stem + _alt(first))             # крити: крию, криє
        soft = root
        if root[-1:] in "бпвмф":                     # робити: роблю, роблять
            soft = root + "л"
            forms.append(soft + _alt(["ю", "ять", "ячи"]))
        else:                                        # просити: прошу
            swap = {"д": "дж", "з": "ж", "с": "ш", "т": "ч"}
            if root.endswith("ст"):
                soft = root[:-2] + "щ"
            elif root[-1:] in swap:
                soft = root[:-1] + swap[root[-1]]
            if soft != root:
                forms.append(soft + "у")
        for r in {root, soft}:                       # зроблено, здійснений
            forms.append(r + "ен" + _alt(ADJ["uk"] + ["о"]))
    elif stem.endswith(("а", "я")):
        forms.append(stem + _alt(first))
        if re.search("([жчшщ]а|оя)$", stem):         # лежати: лежить
            forms.append(stem[:-1] + _alt(second))
    else:
        forms.append(stem + _alt(first + second))
    return forms, reflexive


def _noun(word, lang):
    stems = [word]
    if word[-1] in "аяоеёьйіиї":
        stems = [word[:-1]]
    elif re.search("[оеё][кц]$", word) and len(word) > 4:
        stems.append(word[:-2] + word[-1])      # рынок: рынк-, конец: конц-
    forms = []
    if lang == "ru":
        if word.endswith("ень") and len(word) > 3:  # день: дня, уровень: уровня
            stems.append(word[:-3] + "н")
        if re.search("[^аеёиоуыэюя]ка$", word):     # ошибка: ошибок
            forms.append(word[:-2] + "[ое]к")
    if lang == "uk":
        stem = stems[0]
        found = re.search("і([^аеиіоуюяєї]{1,2})$", stem)
        if found:                                   # ніч: ноч-, -ість: -ост-
            stems.append(stem[:found.start()] + "[ое]" + found.group(1))
        if len(stem) > 2 and stem[-1] == stem[-2]:  # питання: питань
            forms.append(stem[:-1] + "ь")
        if re.search("[еє][нц]ь$", word):           # рівень: рівн-, кінець: кінц-
            stems.append(word[:-3] + word[-2])
        if word.endswith("ь") and word[-2] not in "аеиіоуюяєї":
            forms.append(stem + stem[-1] + "ю")     # роль: роллю
        if re.search("[^аеиіоуюяєї][кгх]а$", word):
            forms.append(stem[:-1] + "о" + stem[-1])        # помилка: помилок
            soft = {"к": "ц", "г": "з", "х": "с"}[stem[-1]]
            forms.append(stem[:-1] + soft + "і")            # перевірка: перевірці
    return [_alt(stems) + _alt(NOUN[lang])] + forms


def _adjective(word, lang):
    cut = 2
    stem = word[:-cut]
    return [stem + _alt(ADJ[lang] + ADJ_SHORT[lang])]


def word_class(word, lang):
    """v, a, n or x for one entry such as "роль/n"."""
    if "/" in word:
        word, tag = word.rsplit("/", 1)
        return word, tag
    low = word.lower()
    if low in FIXED:
        return word, "x"
    if len(low) > 3:
        if lang == "ru" and re.search("(ть|ти|чь)(ся|сь)?$", low):
            return word, "v"
        if lang == "uk" and re.search("ти(ся|сь)?$", low):
            return word, "v"
        if lang == "ru" and re.search("(ый|ий|ой)$", low):
            return word, "a"
        if lang == "uk" and re.search("(ий|ій)$", low):
            return word, "a"
    return word, "x"


def word_regex(entry, lang):
    """Regex source for all forms of one word, and its (lemma, class)."""
    word, tag = word_class(entry, lang)
    low = word.lower()
    reflexive = False
    if tag == "v":
        forms, reflexive = (_verb_ru if lang == "ru" else _verb_uk)(low)
    elif tag == "a":
        forms = _adjective(low, lang)
    elif tag == "n":
        forms = _noun(low, lang)
    else:
        forms = [re.escape(low)]
    body = "(?:" + "|".join(forms) + ")"
    if reflexive:
        body += REFLEXIVE[lang]
    if lang == "ru":
        body = re.sub("е(?![^\\[]*\\])", "[её]", body)
    return body, (low, tag)


def phrase_regex(phrase, lang, gap=0):
    """Compile one lemma phrase. Returns (regex, [(lemma, class), ...]).

    Every word is a capture group, so a caller can check each form.
    gap lets up to that many other words stand between two words.
    """
    if lang not in ADJ:
        raise ValueError("lemmas are supported for ru and uk only")
    parts, meta = [], []
    for entry in phrase.split():
        body, info = word_regex(entry, lang)
        parts.append("(" + body + ")")
        meta.append(info)
    if gap:
        joiner = r"(?:\s+[%s\-]+){0,%d}?\s+" % (LETTERS, gap)
    else:
        joiner = r"\s+"
    source = joiner.join(EDGE_L + p + EDGE_R for p in parts)
    return re.compile(source, re.IGNORECASE | re.UNICODE), meta


class Analyzer:
    """Optional check with pymorphy3, if the user already has it."""

    def __init__(self, lang):
        self.morph = None
        try:
            import pymorphy3
            self.morph = pymorphy3.MorphAnalyzer(lang=lang)
        except Exception:
            self.morph = None

    def confirms(self, form, lemma, tag):
        if self.morph is None or tag == "x":
            return True
        # The lemma as written, plus what the dictionary calls its base
        # form (лучший is filed under хороший).
        want = {lemma.replace("ё", "е")}
        want.update(p.normal_form.replace("ё", "е")
                    for p in self.morph.parse(lemma))
        parses = self.morph.parse(form)
        if not parses or all(not p.is_known for p in parses):
            return True
        return any(p.normal_form.replace("ё", "е") in want for p in parses)


class LemmaMatcher:
    """Looks like a compiled regex to scan.py: has finditer and pattern."""

    pattern = ""

    def __init__(self, phrases, lang, gap=0):
        self.items = [phrase_regex(p, lang, gap) for p in phrases]
        self.analyzer = Analyzer(lang)
        self.checked = self.analyzer.morph is not None

    def finditer(self, text):
        found = []
        for regex, meta in self.items:
            for match in regex.finditer(text):
                if all(self.analyzer.confirms(match.group(i + 1), lemma, tag)
                       for i, (lemma, tag) in enumerate(meta)):
                    found.append(match)
        # Two lemmas can share a form (відігравати, відіграти: відіграє);
        # keep the earliest, longest hit and drop what overlaps it.
        found.sort(key=lambda m: (m.start(), -m.end()))
        kept, end = [], -1
        for match in found:
            if match.start() >= end:
                kept.append(match)
                end = match.end()
        return iter(kept)


if __name__ == "__main__":
    import sys
    lang, phrase = sys.argv[1], " ".join(sys.argv[2:])
    print(phrase_regex(phrase, lang)[0].pattern)
