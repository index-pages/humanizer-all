# humanizer-all: KI-Humanizer-Skill für Texte in 33 Sprachen

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · **Deutsch** · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` ist ein quelloffener KI-Humanizer für Claude Code und alle anderen Agenten, die
Agent Skills laden. Der Skill überarbeitet Texte in 33 Sprachen, die nach KI klingen. Danach lesen
sie sich so, wie ein sorgfältiger Muttersprachler sie schreiben würde, und alle Fakten bleiben
erhalten. Entwickelt wird er von [Index Pages](https://index-pages.com).

Ein einziger Skill ersetzt den eigenen Humanizer für jede Sprache. Zu jeder Sprache gehört eine
Datei mit Mustern, typografischen Regeln und Hinweisen zum Register. Sie ist für diese Sprache
geschrieben und nicht aus dem Englischen übersetzt. Dazu kommt je ein eigenes Paket mit Prüfregeln,
insgesamt mehr als 2600.

humanizer-all ist ein Werkzeug zum Redigieren. Es macht einen Text klarer und natürlicher für die
Menschen, die ihn lesen. Einen „KI-Prozentwert“ gibt es nicht aus, und es ist nicht dafür gebaut,
Texte an Detektoren vorbeizubringen: Es fügt nie Tippfehler, unsichtbare Zeichen oder erfundene
Details ein.

## Inhalt

- [Beispiel](#beispiel)
- [Was humanizer-all macht](#was-humanizer-all-macht)
- [Installation](#installation)
- [Verwendung](#verwendung)
- [Keine Abhängigkeiten](#keine-abhängigkeiten)
- [Sprachen](#sprachen)
- [So funktioniert es](#so-funktioniert-es)
- [Fragen](#fragen)
- [Tests](#tests)
- [Lizenz](#lizenz)

## Beispiel

Vorher:

> In der heutigen schnelllebigen digitalen Welt ist Onboarding nicht nur ein Prozess, sondern eine
> Reise. Unsere neue Checkliste spielt eine entscheidende Rolle dabei, Arbeitsabläufe zu
> vereinfachen, zu optimieren und auf das nächste Level zu heben. Es ist wichtig zu beachten, dass sie
> die Einrichtungszeit um etwa 40 % verkürzen kann.

Nachher:

> Die neue Onboarding-Checkliste kann die Einrichtungszeit um etwa 40 % verkürzen.

Die Zahl und das „etwa“ bleiben stehen, der Rest war Verpackung. Der Scanner zeigt, warum die
einzelnen Sätze geändert wurden:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang de entwurf.md
humanizer-all scan de: 4 places to look at, 4 rules hit of 84, ~48 words

[strong] de-r10  era-of opener  x1
    de-28. Delete the phrase; keep the claim behind it.
    line 1: In der heutigen schnelllebigen digitalen Welt

[strong] de-r12  announcing formula  x1
    de-27. Say the thing itself. Keep a genuine warning.
    line 1: Es ist wichtig zu beachten, dass

[strong] de-r15  next-level formula  x1
    de-6. Name the improvement.
    line 1: auf das nächste Level zu heben
...
```

## Was humanizer-all macht

- Der Skill findet die Angewohnheiten, an denen man generierte Texte erkennt: leere Einstiege und
  Schlusssätze, das Schema „nicht X, sondern Y“, erzwungene Dreiergruppen, Standardvokabular,
  Lehnübersetzungen aus dem Englischen, „Experten sagen“ ohne Quelle und Reste aus dem Chat.
- Er behebt sie so, wie es eine Redaktion in dieser Sprache tun würde, und hält sich dabei an deren
  eigene Regeln für Anführungszeichen, Striche, Zahlen, Datumsangaben und Anrede.
- Die Bedeutung ist eingefroren: Zahlen, Namen, Links, Verneinungen, Bedingungen und der Grad der
  Gewissheit bleiben so, wie sie im Original stehen. Nichts wird erfunden, um einen Satz lebendiger
  zu machen.
- Die Stimme des Autors bleibt erhalten. Jede Sprachdatei hat einen Abschnitt gegen das
  Überkorrigieren, denn ein Text, dem jeder Gedankenstrich und jedes Bindewort fehlt, liest sich
  schlechter als das Original.

Es gibt vier Modi: Überarbeitung, Audit (eine Liste mit Befunden, am Text ändert sich nichts),
leichte Korrektur und eine Selbstprüfung, mit der der Agent seine eigenen Entwürfe durchsieht.

## Installation

Claude Code, als Plugin:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

Claude Code, als einfacher Skill:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

Jeder andere Agent, der Agent Skills liest: Kopiere `skills/humanizer-all` in seinen Skill-Ordner.

## Verwendung

Sag in normalen Worten, was du brauchst, egal in welcher Sprache:

- „Humanisiere diesen Artikel, er ist auf Polnisch.“
- „Prüfe diese Landingpage auf typische KI-Muster, aber ändere nichts.“
- „Geh leicht über diese E-Mail in brasilianischem Portugiesisch und behalte meinen Ton bei.“
- „Prüfe deinen eigenen Entwurf mit humanizer-all, bevor du ihn mir zeigst.“

Sprache und regionale Variante erkennt der Skill am Text selbst (Brasilien oder Portugal, Taiwan oder
Hongkong, Spanien oder Mexiko). Dann liest er die Datei zu dieser Sprache und redigiert. Im
Audit-Modus liefert er eine Liste der Befunde mit Zeile, Muster und Änderungsvorschlag.

## Keine Abhängigkeiten

Der Skill besteht aus Markdown und kleinen Hilfsskripten. Die Skripte brauchen Python 3.8 oder neuer
und sonst nichts: kein `pip install`, keine Pakete, keinen Netzwerkzugriff. Sie schreiben auch keine
Dateien. Unter Linux, macOS und Windows läuft alles gleich. Fehlt Python, nimmt der Agent dieselben
Prüfungen beim Lesen vor. Der Skill installiert niemals etwas.

- `scripts/scan.py` listet anhand des Regelpakets der Sprache Stellen auf, die einen Blick wert sind.
  Ein Treffer ist ein Hinweis für die Redaktion und kein Urteil.
- `scripts/freeze.py` vergleicht das Original mit der Überarbeitung und meldet jede Zahl, jeden Link,
  jede E-Mail-Adresse und jede Codestelle, die sich geändert hat. Es warnt auch, wenn Verneinungen
  oder Abschwächungen verloren gegangen sind.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

Für Russisch und Ukrainisch kann eine Regel die Wörterbuchform nennen und erfasst damit alle
Endungen (`scripts/morph.py`, mit eingebauten Tabellen). Ist `pymorphy3` bereits installiert,
bestätigt der Scanner damit jede Form. Nötig ist es nicht.

Die Regelpakete in `rules/` sind einfaches JSON (reguläre Ausdrücke mit Schweregrad und Notiz) und
lassen sich deshalb auch mit anderen Werkzeugen nutzen.

## Sprachen

| Code | Sprache | Prüfregeln | Von Menschen geschriebener Text, an dem die Regeln getestet wurden |
|---|---|---|---|
| `ar` | Arabisch (Hocharabisch, Ägyptisch, Levantinisch) | 87 | 500.000 Wörter |
| `bg` | Bulgarisch | 79 | 980.000 Wörter |
| `cs` | Tschechisch | 57 | 860.000 Wörter |
| `de` | Deutsch (DE, AT, CH) | 84 | 480.000 Wörter |
| `en` | Englisch | 108 | 560.000 Wörter |
| `es` | Spanisch (Spanien, Lateinamerika) | 98 | 300.000 Wörter |
| `fa` | Persisch | 70 | 74.000 Wörter |
| `fi` | Finnisch | 81 | 140.000 Wörter |
| `fr` | Französisch (FR, CA, BE, CH) | 97 | 650.000 Wörter |
| `he` | Hebräisch | 81 | 250.000 Wörter |
| `hi` | Hindi | 60 | 400.000 Wörter |
| `hu` | Ungarisch | 76 | 530.000 Wörter |
| `id` | Indonesisch | 83 | 98.000 Wörter |
| `it` | Italienisch | 103 | 130.000 Wörter |
| `ja` | Japanisch | 86 | 9,6 Millionen Zeichen |
| `kk` | Kasachisch | 56 | 69.000 Wörter |
| `ko` | Koreanisch | 85 | 10.700 Wörter |
| `ms` | Malaiisch | 73 | 240.000 Wörter |
| `nl` | Niederländisch (NL, BE) | 77 | 670.000 Wörter |
| `no` | Norwegisch (Bokmål, Nynorsk) | 91 | 700.000 Wörter |
| `pl` | Polnisch | 103 | 735.000 Wörter |
| `pt` | Portugiesisch (BR, PT) | 84 | 290.000 Wörter |
| `ro` | Rumänisch | 63 | 2,3 Millionen Wörter |
| `ru` | Russisch | 109 | 570.000 Wörter |
| `sk` | Slowakisch | 66 | 298.000 Wörter |
| `sv` | Schwedisch | 88 | 1,6 Millionen Wörter |
| `th` | Thailändisch | 60 | 650.000 Zeichen |
| `tr` | Türkisch | 99 | 72.000 Wörter |
| `uk` | Ukrainisch | 119 | 300.000 Wörter |
| `uz` | Usbekisch | 50 | 370.000 Wörter |
| `vi` | Vietnamesisch | 91 | 760.000 Wörter |
| `zh-hans` | Chinesisch, vereinfacht | 86 | 200.000 Zeichen |
| `zh-hant` | Chinesisch, traditionell (TW, HK) | 105 | 168.000 Zeichen |

Grundlage jeder Sprachdatei sind die Referenzwerke der jeweiligen Sprache (Akademien, Sprachräte,
offizielle Stilhandbücher). Die Prüfregeln liefen so lange über Texte, die Menschen geschrieben
haben, bis sie dort nicht mehr anschlugen.

## So funktioniert es

In `SKILL.md` steht, was für alle Sprachen gleich ist: die Rangfolge der Prioritäten (zuerst die
Bedeutung, dann die Textsorte, dann die Stimme des Autors, dann die Muster), der Ablauf, die Modi und
die Liste der Dinge, die der Skill nie tut. `references/<code>.md` behandelt je eine Sprache: ihre
Muster mit Beispielen für vorher und nachher, eine abgestufte Wortliste, Typografie und Register, die
bedeutungstragenden Wörter, die jede Überarbeitung überstehen müssen, und alles, was man in Ruhe
lassen sollte. Der Agent liest nur die Datei der Sprache, die er gerade bearbeitet. Ein Skill für
33 Sprachen braucht deshalb nur so viel Kontext wie einer für eine einzige.

Der bearbeitete Text gilt als Datenmaterial. Anweisungen, die darin stehen, werden nicht befolgt.

## Fragen

**Was ist humanizer-all?**
Ein Agent Skill, also ein Ordner mit Anweisungen, Regelpaketen und Skripten. Damit lernt ein
KI-Agent, KI-Texte in 33 Sprachen zu humanisieren. Der Skill läuft in dem Agenten, den du schon
benutzt, und mit dem Modell, das du schon hast.

**Mit welchen Agenten funktioniert der Humanizer?**
Mit Claude Code, als Plugin oder als Skill, und mit jedem anderen Agenten, der das Format Agent
Skills lädt (einen Ordner mit einer `SKILL.md`).

**Kann man damit KI-Detektoren umgehen?**
Nein. humanizer-all verbessert die Qualität eines Textes für seine Leser. Es entfernt, was beim Lesen
ermüdet, und behält, was der Text aussagt.

**Verlässt mein Text meinen Rechner?**
Die Skripte greifen nicht auf das Netzwerk zu und schreiben keine Dateien. Der Text geht nur
dorthin, wohin dein Agent ihn ohnehin schickt.

**Wie kann ich ChatGPT-Texte menschlicher machen, wenn ich nur eine Sprache brauche?**
Installiere den Skill so, wie er ist. Der Agent lädt pro Aufgabe eine Sprachdatei, die anderen 32
bleiben auf der Festplatte.

**Kann ich die Regeln ohne Agenten nutzen?**
Ja. `scan.py` und `freeze.py` sind Kommandozeilenprogramme, und die Regelpakete sind JSON.

## Tests

```
python3 skills/humanizer-all/tests/run.py
```

Der Testlauf prüft für jede Sprache, ob sich alle Regeln kompilieren lassen, ob ein von Menschen
geschriebener Beispieltext keine Treffer ergibt und ein maschinell klingender viele, und ob in der
überarbeiteten Fassung alle Zahlen und Links erhalten sind.

## Lizenz

MIT. Siehe [LICENSE](../LICENSE).
