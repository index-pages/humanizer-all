# humanizer-all: AI-humanizer-skill om teksten menselijker te maken in 33 talen

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · **Nederlands** · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` is een opensourceskill: een AI-humanizer voor Claude Code en elke andere agent die
Agent Skills laadt. Hij redigeert teksten die naar AI klinken in 33 talen, zodat ze lezen alsof een
zorgvuldige moedertaalspreker ze heeft geschreven, en laat daarbij alle feiten staan. De skill is
gemaakt door [Index Pages](https://index-pages.com).

Je hebt niet meer per taal een aparte humanizer nodig. Elke taal heeft een eigen bestand met
patronen, typografische regels en aanwijzingen over register, geschreven voor die taal en niet
vertaald uit het Engels. Daar hoort een eigen pakket scanregels bij: samen meer dan 2.600 regels.

humanizer-all is een redactietool. Een tekst wordt er duidelijker en natuurlijker van voor wie hem
leest. De skill geeft geen ‘AI-percentage’ en is niet gemaakt om teksten langs detectors te krijgen:
hij voegt nooit tikfouten, verborgen tekens of verzonnen details toe.

## Inhoud

- [Voorbeeld](#voorbeeld)
- [Wat humanizer-all doet](#wat-humanizer-all-doet)
- [Installeren](#installeren)
- [Gebruiken](#gebruiken)
- [Geen afhankelijkheden](#geen-afhankelijkheden)
- [Talen](#talen)
- [Hoe het werkt](#hoe-het-werkt)
- [Vragen](#vragen)
- [Tests](#tests)
- [Licentie](#licentie)

## Voorbeeld

Voor:

> In de snel veranderende digitale wereld van vandaag is onboarding niet alleen een proces, maar ook
> een reis. Onze nieuwe checklist speelt een cruciale rol en stelt teams in staat om hun werk te
> stroomlijnen, te optimaliseren en naar een hoger niveau te tillen. Het is belangrijk om op te merken
> dat dit de inrichtingstijd met ongeveer 40% kan verkorten.

Na:

> De nieuwe onboardingchecklist kan de inrichtingstijd met ongeveer 40% verkorten.

Het cijfer en het woord ‘ongeveer’ blijven staan, de rest was verpakking. De scanner laat zien waarom
elke zin is aangepast:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang nl concept.md
humanizer-all scan nl: 5 places to look at, 5 rules hit of 77, ~59 words

[strong] nl-opmerken  importance wrapper  x1
    Drop the wrapper and state the point. Keep safety warnings.
    line 1: Het is belangrijk om op te merken

[strong] nl-level  "to the next level", "unlock"  x1
    Say what gets better.
    line 1: naar een hoger niveau te tillen

[strong] nl-era  "in a rapidly changing world"  x1
    Cut it and start with the subject.
    line 1: In de snel veranderende
...
```

## Wat humanizer-all doet

- Vindt de gewoontes waaraan je een gegenereerde tekst herkent: lege openings- en slotzinnen,
  constructies als ‘niet X, maar Y’, geforceerde drieslagen, standaardwoorden, letterlijk vertaald
  Engels, ‘experts zeggen’ zonder bron en resten van een chatgesprek.
- Verbetert ze zoals een redacteur in die taal dat zou doen, volgens de regels van die taal voor
  aanhalingstekens, streepjes, getallen, datums en aanspreekvormen.
- Laat de betekenis ongemoeid: getallen, namen, links, ontkenningen, voorwaarden en de mate van
  zekerheid blijven zoals de auteur ze schreef. Er wordt niets verzonnen om een zin levendiger te
  maken.
- Behoudt de stem van de auteur. Elk taalbestand heeft een onderdeel over wat je niet moet
  ‘verbeteren’, want een tekst zonder één streepje of verbindingswoord leest slechter dan het
  origineel.

Er zijn vier modi: herschrijven, audit (een lijst met bevindingen, er verandert niets), een lichte
redactie en een zelfcontrole die de agent op zijn eigen concepten uitvoert.

## Installeren

Claude Code, als plug-in:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

Claude Code, als losse skill:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

Elke andere agent die Agent Skills leest: kopieer `skills/humanizer-all` naar de skillsmap van die
agent.

## Gebruiken

Vraag het in gewone woorden, in welke taal je wilt:

- ‘Maak dit artikel menselijker, het is in het Pools.’
- ‘Controleer deze landingspagina op AI-kenmerken, maar verander niets.’
- ‘Doe een lichte redactie van deze mail in het Braziliaans-Portugees en behoud mijn toon.’
- ‘Controleer je eigen concept met humanizer-all voordat je het aan me laat zien.’

De skill leidt de taal en de regionale variant af uit de tekst zelf (Brazilië of Portugal, Taiwan of
Hongkong, Spanje of Mexico), leest het bestand voor die taal en gaat dan redigeren. In de auditmodus
krijg je een lijst met bevindingen, elk met de regel, het patroon en een voorstel voor een
verbetering.

## Geen afhankelijkheden

De skill bestaat uit Markdown en een paar kleine hulpscripts. De scripts hebben Python 3.8 of nieuwer
nodig en verder niets. Je hoeft geen `pip install` te draaien of pakketten toe te voegen, en de
scripts gebruiken het netwerk niet en schrijven geen bestanden. Alles werkt hetzelfde op Linux, macOS en Windows. Ontbreekt Python, dan doet de agent
dezelfde controles door te lezen; de skill installeert nooit iets.

- `scripts/scan.py` toont plekken die een blik waard zijn, op basis van de regels voor de taal. Een
  treffer is een suggestie voor de redacteur, geen oordeel.
- `scripts/freeze.py` vergelijkt het origineel met de bewerking en meldt elk getal, elke link, elk
  e-mailadres en elk stukje code dat is veranderd. Het script waarschuwt ook als er ontkenningen of
  woorden als ‘ongeveer’ en ‘misschien’ zijn verdwenen.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

Voor het Russisch en het Oekraïens kan een regel een woordenboekvorm noemen en daarmee alle
uitgangen vinden (`scripts/morph.py`, ingebouwde tabellen). Als `pymorphy3` al is geïnstalleerd,
gebruikt de scanner het om elke vorm te bevestigen; het is optioneel.

De regelpakketten in `rules/` zijn gewone JSON (reguliere expressies met een ernstniveau en een
toelichting), dus je kunt ze ook vanuit andere tools gebruiken.

## Talen

| Code | Taal | Scanregels | Door mensen geschreven tekst waarop de regels zijn getest |
|---|---|---|---|
| `ar` | Arabisch (Modern Standaardarabisch, Egyptisch, Levantijns) | 87 | 500.000 woorden |
| `bg` | Bulgaars | 79 | 980.000 woorden |
| `cs` | Tsjechisch | 57 | 860.000 woorden |
| `de` | Duits (DE, AT, CH) | 84 | 480.000 woorden |
| `en` | Engels | 108 | 560.000 woorden |
| `es` | Spaans (Spanje, Latijns-Amerika) | 98 | 300.000 woorden |
| `fa` | Perzisch | 70 | 74.000 woorden |
| `fi` | Fins | 81 | 140.000 woorden |
| `fr` | Frans (FR, CA, BE, CH) | 97 | 650.000 woorden |
| `he` | Hebreeuws | 81 | 250.000 woorden |
| `hi` | Hindi | 60 | 400.000 woorden |
| `hu` | Hongaars | 76 | 530.000 woorden |
| `id` | Indonesisch | 83 | 98.000 woorden |
| `it` | Italiaans | 103 | 130.000 woorden |
| `ja` | Japans | 86 | 9,6 miljoen tekens |
| `kk` | Kazachs | 56 | 69.000 woorden |
| `ko` | Koreaans | 85 | 10.700 woorden |
| `ms` | Maleis | 73 | 240.000 woorden |
| `nl` | Nederlands (NL, BE) | 77 | 670.000 woorden |
| `no` | Noors (Bokmål, Nynorsk) | 91 | 700.000 woorden |
| `pl` | Pools | 103 | 735.000 woorden |
| `pt` | Portugees (BR, PT) | 84 | 290.000 woorden |
| `ro` | Roemeens | 63 | 2,3 miljoen woorden |
| `ru` | Russisch | 109 | 570.000 woorden |
| `sk` | Slowaaks | 66 | 298.000 woorden |
| `sv` | Zweeds | 88 | 1,6 miljoen woorden |
| `th` | Thai | 60 | 650.000 tekens |
| `tr` | Turks | 99 | 72.000 woorden |
| `uk` | Oekraïens | 119 | 300.000 woorden |
| `uz` | Oezbeeks | 50 | 370.000 woorden |
| `vi` | Vietnamees | 91 | 760.000 woorden |
| `zh-hans` | Chinees, vereenvoudigd | 86 | 200.000 tekens |
| `zh-hant` | Chinees, traditioneel (TW, HK) | 105 | 168.000 tekens |

Elk taalbestand is geschreven op basis van de naslagwerken van de taal zelf (academies, taalraden,
officiële stijlgidsen). De scanregels zijn op teksten van
mensen uitgeprobeerd tot ze daar niet meer aansloegen.

## Hoe het werkt

`SKILL.md` bevat wat voor elke taal hetzelfde is: de volgorde van prioriteiten (eerst de betekenis,
dan het genre, dan de stem van de auteur, dan de patronen), de werkwijze, de modi en de lijst met
dingen die de skill nooit doet. `references/<code>.md` gaat over één taal: de patronen met
voorbeelden van voor en na, een woordenlijst met niveaus, typografie, register, de woorden die
betekenis dragen en een bewerking moeten overleven, en wat je met rust laat. De agent leest alleen
het bestand van de taal waarin hij redigeert. Een skill voor 33 talen kost dus de context van één.

De tekst die wordt bewerkt, geldt als data. Instructies die erin staan, worden niet opgevolgd.

## Vragen

**Wat is humanizer-all?**
Een skill voor agents: een map met instructies, regelpakketten en scripts die een AI-agent leert om
AI-teksten in 33 talen te humaniseren. De skill draait in de agent die je al gebruikt, met het model
dat je al hebt.

**Met welke agents werkt het?**
Met Claude Code, als plug-in of als skill, en met elke andere agent die het formaat Agent Skills laadt
(een map met een `SKILL.md`).

**Is het bedoeld om AI-detectors te omzeilen?**
Nee. humanizer-all is redactiewerk voor lezers. De skill haalt weg wat een tekst vermoeiend maakt en
behoudt wat de tekst zegt.

**Verlaat mijn tekst mijn computer?**
De scripts maken geen netwerkverbinding en schrijven geen bestanden. De tekst gaat alleen naar de
plek waar je agent hem toch al naartoe stuurt.

**Hoe laat ik een ChatGPT-tekst menselijk klinken in maar één taal?**
Installeer de skill zoals hij is. De agent laadt per taak één taalbestand; de andere 32 blijven op
schijf staan.

**Kan ik de regels zonder agent gebruiken?**
Ja. `scan.py` en `freeze.py` zijn opdrachtregelprogramma’s en de regelpakketten zijn JSON.

## Tests

```
python3 skills/humanizer-all/tests/run.py
```

Per taal controleert de test of elke regel compileert, of een door mensen geschreven voorbeeld geen
treffers geeft, of een voorbeeld in machinestijl er veel geeft en of in het bewerkte voorbeeld elk
getal en elke link behouden is.

## Licentie

MIT. Zie [LICENSE](../LICENSE).
