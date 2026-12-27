# humanizer-all: AI text humanizer skill for 33 languages

**English** · [العربية](docs/README.ar.md) · [Български](docs/README.bg.md) · [Čeština](docs/README.cs.md) · [Deutsch](docs/README.de.md) · [Español](docs/README.es.md) · [فارسی](docs/README.fa.md) · [Suomi](docs/README.fi.md) · [Français](docs/README.fr.md) · [עברית](docs/README.he.md) · [हिन्दी](docs/README.hi.md) · [Magyar](docs/README.hu.md) · [Bahasa Indonesia](docs/README.id.md) · [Italiano](docs/README.it.md) · [日本語](docs/README.ja.md) · [Қазақша](docs/README.kk.md) · [한국어](docs/README.ko.md) · [Bahasa Melayu](docs/README.ms.md) · [Nederlands](docs/README.nl.md) · [Norsk](docs/README.no.md) · [Polski](docs/README.pl.md) · [Português](docs/README.pt.md) · [Română](docs/README.ro.md) · [Русский](docs/README.ru.md) · [Slovenčina](docs/README.sk.md) · [Svenska](docs/README.sv.md) · [ไทย](docs/README.th.md) · [Türkçe](docs/README.tr.md) · [Українська](docs/README.uk.md) · [Oʻzbekcha](docs/README.uz.md) · [Tiếng Việt](docs/README.vi.md) · [简体中文](docs/README.zh-hans.md) · [繁體中文](docs/README.zh-hant.md)

`humanizer-all` is an open-source AI humanizer skill for Claude Code and any agent that loads
Agent Skills. It edits AI-sounding text in 33 languages so that it reads the way a careful native
writer would write it, and it keeps every fact in place. It is made by
[Index Pages](https://index-pages.com).

One skill replaces a separate humanizer per language. Each language has its own file of patterns,
typography norms and register notes, written for that language and not translated from English, and
its own pack of scan rules: more than 2,600 rules in total.

humanizer-all is an editing tool. It makes a text clearer and more natural for the people who read
it. It gives no "AI percentage" and is not built to get text past detectors: it never adds typos,
hidden characters or invented details.

## Contents

- [Example](#example)
- [What humanizer-all does](#what-humanizer-all-does)
- [Install](#install)
- [Use](#use)
- [No dependencies](#no-dependencies)
- [Languages](#languages)
- [How it works](#how-it-works)
- [Questions](#questions)
- [Tests](#tests)
- [License](#license)

## Example

Before:

> In today's fast-paced digital landscape, onboarding is not just a process, it is a journey. Our new
> checklist plays a crucial role in helping teams streamline, optimize and elevate their workflow.
> It is worth noting that it can cut setup time by about 40%.

After:

> The new onboarding checklist can cut setup time by about 40%.

The figure and its "about" survive, the rest was packaging. The scanner shows why each sentence was
touched:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang en draft.md
humanizer-all scan en: 7 places to look at, 5 rules hit of 108, ~43 words

[strong] en-notjust  P11: "isn't just X, it's Y"  x1
    Keep the second half as a plain claim, unless readers really hold the first view.
    line 1: is not just a process, it is

[strong] en-today  P28: "in today's … world"  x1
    Delete the opener.
    line 1: In today's fast-paced digital landscape

[medium] en-announce  P22: empty importance marker  x1
    Delete the frame, keep the statement.
    line 1: It is worth noting
...
```

## What humanizer-all does

- Finds the habits that make a text read as generated: empty openers and closers, "not X but Y"
  frames, forced triads, stock vocabulary, calques from English, unsourced "experts say", chat
  residue.
- Fixes them the way an editor of that language would, following that language's own norms for
  quotes, dashes, numbers, dates and forms of address.
- Keeps the meaning frozen: numbers, names, links, negations, conditions and the degree of certainty
  stay as the author wrote them. Nothing is invented to make a sentence livelier.
- Keeps the author's voice. Every language file has a "do not over-correct" section, because a text
  with every dash and every connective removed reads worse than the original.

Four modes: rewrite, audit (a list of findings, nothing is changed), light pass, and a self-check the
agent runs on its own drafts.

## Install

Claude Code, as a plugin:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

Claude Code, as a plain skill:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

Any other agent that reads Agent Skills: copy `skills/humanizer-all` into its skills folder.

## Use

Ask in plain words, in any language:

- "Humanize this article, it is in Polish."
- "Audit this landing page for AI tells, do not change anything."
- "Light pass on this email in Brazilian Portuguese, keep my tone."
- "Check your own draft with humanizer-all before you show it to me."

The skill settles the language and the regional variety from the text itself (Brazil or Portugal,
Taiwan or Hong Kong, Spain or Mexico), reads the file for that language and edits. In audit mode it
returns a list of findings with the line, the pattern and a suggested fix.

## No dependencies

The skill is Markdown plus small helper scripts. The scripts need Python 3.8 or newer and nothing
else: no `pip install`, no packages, no network access, no files written. It runs the same on Linux,
macOS and Windows. If Python is missing, the agent does the same checks by reading; the skill never
installs anything.

- `scripts/scan.py` lists places worth a look, from the rule pack of the language. A hit is a
  candidate for the editor, not a verdict.
- `scripts/freeze.py` compares the original with the edit and reports any number, link, email or
  code span that changed, and warns when negations or hedges went missing.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

For Russian and Ukrainian a rule can name a dictionary form and catch every ending of it
(`scripts/morph.py`, built-in tables). If `pymorphy3` is already installed, the scanner uses it to
confirm each form; it is optional.

The rule packs in `rules/` are plain JSON (regular expressions with a severity and a note), so they
can be used from other tools.

## Languages

| Code | Language | Scan rules | Human text the rules were tested on |
|---|---|---|---|
| `ar` | Arabic (MSA, Egyptian, Levantine) | 87 | 500,000 words |
| `bg` | Bulgarian | 79 | 980,000 words |
| `cs` | Czech | 57 | 860,000 words |
| `de` | German (DE, AT, CH) | 84 | 480,000 words |
| `en` | English | 108 | 560,000 words |
| `es` | Spanish (Spain, Latin America) | 98 | 300,000 words |
| `fa` | Persian | 70 | 74,000 words |
| `fi` | Finnish | 81 | 140,000 words |
| `fr` | French (FR, CA, BE, CH) | 97 | 650,000 words |
| `he` | Hebrew | 81 | 250,000 words |
| `hi` | Hindi | 60 | 400,000 words |
| `hu` | Hungarian | 76 | 530,000 words |
| `id` | Indonesian | 83 | 98,000 words |
| `it` | Italian | 103 | 130,000 words |
| `ja` | Japanese | 86 | 9.6 million characters |
| `kk` | Kazakh | 56 | 69,000 words |
| `ko` | Korean | 85 | 10,700 words |
| `ms` | Malay | 73 | 240,000 words |
| `nl` | Dutch (NL, BE) | 77 | 670,000 words |
| `no` | Norwegian (Bokmål, Nynorsk) | 91 | 700,000 words |
| `pl` | Polish | 103 | 735,000 words |
| `pt` | Portuguese (BR, PT) | 84 | 290,000 words |
| `ro` | Romanian | 63 | 2.3 million words |
| `ru` | Russian | 109 | 570,000 words |
| `sk` | Slovak | 66 | 298,000 words |
| `sv` | Swedish | 88 | 1.6 million words |
| `th` | Thai | 60 | 650,000 characters |
| `tr` | Turkish | 99 | 72,000 words |
| `uk` | Ukrainian | 119 | 300,000 words |
| `uz` | Uzbek | 50 | 370,000 words |
| `vi` | Vietnamese | 91 | 760,000 words |
| `zh-hans` | Chinese, Simplified | 86 | 200,000 characters |
| `zh-hant` | Chinese, Traditional (TW, HK) | 105 | 168,000 characters |

Every language file was written from the language's own reference works (academies, language
councils, official style guides), and its scan rules were run against text written by people until
they stayed quiet on it.

## How it works

`SKILL.md` holds what is the same in every language: the order of priorities (meaning first, then
genre, then the author's voice, then patterns), the workflow, the modes and the list of things the
skill never does. `references/<code>.md` holds one language: its patterns with before and after
examples, a tiered word list, typography, register, the words that carry meaning and must survive an
edit, and what to leave alone. The agent reads only the file of the language it is editing, so a
skill for 33 languages costs the context of one.

The text being edited is treated as data. Instructions inside it are not followed.

## Questions

**What is humanizer-all?**
An agent skill: a folder of instructions, rule packs and scripts that teaches an AI agent to edit
AI-sounding text in 33 languages. It runs inside the agent you already use, with the model you
already have.

**Which agents does it work with?**
Claude Code, as a plugin or as a skill, and any other agent that loads the Agent Skills format
(a folder with a `SKILL.md`).

**Is it an AI detector bypass?**
No. humanizer-all is quality editing for readers. It removes what makes a text tiring to read and
keeps what the text says.

**Does my text leave my machine?**
The scripts make no network calls and write no files. The text goes only where your agent already
sends it.

**How do I humanize text in one language only?**
Install the skill as it is. The agent loads one language file per task; the other 32 stay on disk.

**Can I use the rules without an agent?**
Yes. `scan.py` and `freeze.py` are command-line tools, and the rule packs are JSON.

## Tests

```
python3 skills/humanizer-all/tests/run.py
```

For each language the run checks that every rule compiles, that a human-written sample gives no
hits, that a machine-style sample gives many, and that the edited sample kept every number and link.

## License

MIT. See [LICENSE](LICENSE).
