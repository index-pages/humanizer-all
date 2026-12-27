# humanizer-all: AI-humanizer-skill for tekst på 33 språk

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · **Norsk** · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` er en AI-humanizer med åpen kildekode, laget som en skill for Claude Code og alle
andre agenter som kan laste Agent Skills. Den humaniserer AI-tekst på 33 språk, slik at det som
hørtes ut som ChatGPT, leses som noe en omhyggelig skribent ville ha skrevet på morsmålet sitt. Alle
fakta blir stående. Bak prosjektet står [Index Pages](https://index-pages.com).

Én skill erstatter en egen humanizer for hvert språk. Hvert språk har sin egen fil med mønstre,
typografiregler og merknader om stilnivå, skrevet for det språket og ikke oversatt fra engelsk, og
sin egen pakke med skanneregler: over 2600 regler til sammen.

humanizer-all er et redigeringsverktøy. Det gjør teksten klarere og mer naturlig for dem som skal
lese den. Det oppgir ingen «AI-prosent» og er ikke laget for å lure tekst forbi detektorer: Det
legger aldri inn skrivefeil, skjulte tegn eller oppdiktede detaljer.

## Innhold

- [Eksempel](#eksempel)
- [Hva humanizer-all gjør](#hva-humanizer-all-gjør)
- [Installasjon](#installasjon)
- [Bruk](#bruk)
- [Ingen avhengigheter](#ingen-avhengigheter)
- [Språk](#språk)
- [Slik virker det](#slik-virker-det)
- [Spørsmål](#spørsmål)
- [Tester](#tester)
- [Lisens](#lisens)

## Eksempel

Før:

> I dagens hektiske hverdag er opplæring av nyansatte ikke bare en prosess, men en reise. Den nye
> sjekklisten vår spiller en avgjørende rolle når team skal effektivisere, optimalisere og løfte
> arbeidsflyten til neste nivå. Det er verdt å merke seg at den kan kutte opplæringstiden med
> omtrent 40 %.

Etter:

> Den nye sjekklisten for opplæring av nyansatte kan kutte opplæringstiden med omtrent 40 %.

Tallet og ordet «omtrent» er beholdt, resten var innpakning. Skanneren viser hvorfor hver setning
ble endret:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang no utkast.md
humanizer-all scan no: 4 places to look at, 4 rules hit of 91, ~47 words

[strong] no-merke  empty importance wrapper  x1
    R1: delete the wrapper, keep the statement.
    line 1: Det er verdt å merke seg

[strong] no-world  empty opener  x1
    R2: start with the point. Fine when the change is the dated topic.
    line 1: I dagens hektiske hverdag

[medium] no-growth  borrowed growth talk  x1
    V5: name the result.
    line 1: til neste nivå
...
```

## Hva humanizer-all gjør

- Finner vanene som gjør at en tekst virker generert: tomme innledninger og avslutninger,
  «ikke X, men Y», påtvungen tredeling, standardfraser, direkte oversettelser fra engelsk, «eksperter
  mener» uten kilde og rester fra chatten.
- Retter dem slik en redaktør i det språket ville ha gjort, etter språkets egne normer for
  anførselstegn, tankestreker, tall, datoer og tiltaleformer.
- Låser meningen: Tall, navn, lenker, nektelser, forbehold og graden av sikkerhet blir stående slik
  forfatteren skrev dem. Ingenting blir diktet opp for å gjøre en setning livligere.
- Beholder stemmen til forfatteren. Hver språkfil har en del om hva som ikke skal overkorrigeres, for
  en tekst der alle tankestreker og bindeord er fjernet, er dårligere å lese enn originalen.

Det er fire moduser: omskriving, audit (en liste med funn, ingenting endres), lett redigering og en
selvsjekk som agenten kjører på sine egne utkast.

## Installasjon

Claude Code, som plugin:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

Claude Code, som vanlig skill:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

Andre agenter som leser Agent Skills: Kopier `skills/humanizer-all` til mappen der agenten har
skillene sine.

## Bruk

Spør med vanlige ord, på hvilket språk du vil:

- «Humaniser denne artikkelen, den er på polsk.»
- «Kjør en audit av denne landingssiden og finn AI-sporene, men ikke endre noe.»
- «Lett redigering av denne e-posten på brasiliansk portugisisk, behold tonen min.»
- «Sjekk ditt eget utkast med humanizer-all før du viser det til meg.»

Skillen finner språket og den regionale varianten ut fra selve teksten (Brasil eller Portugal,
Taiwan eller Hongkong, Spania eller Mexico), leser filen for det språket og redigerer. I
auditmodus får du en liste med funn: linjen, mønsteret og et forslag til retting.

## Ingen avhengigheter

Skillen består av Markdown og noen små hjelpeskript. Skriptene trenger Python 3.8 eller nyere og
ikke noe mer: ingen `pip install`, ingen pakker, ingen nettilgang, og de skriver ingen filer. Alt
virker likt på Linux, macOS og Windows. Mangler Python, gjør agenten de samme kontrollene ved å lese
teksten. Skillen installerer aldri noe.

- `scripts/scan.py` lister opp steder som er verdt å se på, ut fra regelpakken for språket. Et treff
  er en kandidat for redaktøren, ikke en dom.
- `scripts/freeze.py` sammenligner originalen med den redigerte teksten og melder fra om alle tall,
  lenker, e-postadresser og kodebiter som er endret. Det varsler også når nektelser eller forbehold
  er blitt borte.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

For russisk og ukrainsk kan en regel oppgi grunnformen av et ord og fange opp alle bøyningene
(`scripts/morph.py`, innebygde tabeller). Er `pymorphy3` allerede installert, bruker skanneren det
til å bekrefte hver form. Det er valgfritt.

Regelpakkene i `rules/` er ren JSON (regulære uttrykk med alvorlighetsgrad og merknad), så de kan
også brukes fra andre verktøy.

## Språk

| Kode | Språk | Skanneregler | Menneskeskrevet tekst reglene er testet på |
|---|---|---|---|
| `ar` | Arabisk (standardarabisk, egyptisk, levantinsk) | 87 | 500 000 ord |
| `bg` | Bulgarsk | 79 | 980 000 ord |
| `cs` | Tsjekkisk | 57 | 860 000 ord |
| `de` | Tysk (DE, AT, CH) | 84 | 480 000 ord |
| `en` | Engelsk | 108 | 560 000 ord |
| `es` | Spansk (Spania, Latin-Amerika) | 98 | 300 000 ord |
| `fa` | Persisk | 70 | 74 000 ord |
| `fi` | Finsk | 81 | 140 000 ord |
| `fr` | Fransk (FR, CA, BE, CH) | 97 | 650 000 ord |
| `he` | Hebraisk | 81 | 250 000 ord |
| `hi` | Hindi | 60 | 400 000 ord |
| `hu` | Ungarsk | 76 | 530 000 ord |
| `id` | Indonesisk | 83 | 98 000 ord |
| `it` | Italiensk | 103 | 130 000 ord |
| `ja` | Japansk | 86 | 9,6 millioner tegn |
| `kk` | Kasakhisk | 56 | 69 000 ord |
| `ko` | Koreansk | 85 | 10 700 ord |
| `ms` | Malayisk | 73 | 240 000 ord |
| `nl` | Nederlandsk (NL, BE) | 77 | 670 000 ord |
| `no` | Norsk (bokmål, nynorsk) | 91 | 700 000 ord |
| `pl` | Polsk | 103 | 735 000 ord |
| `pt` | Portugisisk (BR, PT) | 84 | 290 000 ord |
| `ro` | Rumensk | 63 | 2,3 millioner ord |
| `ru` | Russisk | 109 | 570 000 ord |
| `sk` | Slovakisk | 66 | 298 000 ord |
| `sv` | Svensk | 88 | 1,6 millioner ord |
| `th` | Thai | 60 | 650 000 tegn |
| `tr` | Tyrkisk | 99 | 72 000 ord |
| `uk` | Ukrainsk | 119 | 300 000 ord |
| `uz` | Usbekisk | 50 | 370 000 ord |
| `vi` | Vietnamesisk | 91 | 760 000 ord |
| `zh-hans` | Kinesisk, forenklet | 86 | 200 000 tegn |
| `zh-hant` | Kinesisk, tradisjonell (TW, HK) | 105 | 168 000 tegn |

Hver språkfil er skrevet ut fra språkets egne oppslagsverk (akademier, språkråd, offisielle
stilguider), og skannereglene er kjørt mot tekst skrevet av mennesker til de ikke lenger slo ut på
den.

## Slik virker det

`SKILL.md` inneholder det som er likt for alle språk: prioriteringsrekkefølgen (først meningen, så
sjangeren, så stemmen til forfatteren, så mønstrene), arbeidsgangen, modusene og listen over ting
skillen aldri gjør. `references/<code>.md` gjelder ett språk: mønstrene med eksempler før og etter,
en ordliste i nivåer, typografi, stilnivå, ordene som bærer meningen og må overleve redigeringen, og
det som skal få stå i fred. Agenten leser bare filen for språket den redigerer, så en skill for 33
språk tar ikke større plass i konteksten enn en skill for ett.

Teksten som redigeres, blir behandlet som data. Instruksjoner inne i den blir ikke fulgt.

## Spørsmål

**Hva er humanizer-all?**
En skill for AI-agenter: en mappe med instruksjoner, regelpakker og skript som lærer agenten å
humanisere AI-tekst på 33 språk. Den kjører i agenten du allerede bruker, med modellen du allerede
har.

**Hvilke agenter virker den med?**
Claude Code, som plugin eller som skill, og alle andre agenter som laster Agent Skills-formatet (en
mappe med en `SKILL.md`).

**Er dette et verktøy for å omgå AI-detektorer?**
Nei. humanizer-all er kvalitetsredigering for leserne. Den fjerner det som gjør en tekst slitsom å
lese, og beholder det teksten sier.

**Forlater teksten maskinen min?**
Skriptene gjør ingen nettverkskall og skriver ingen filer. Teksten går bare dit agenten din allerede
sender den.

**Hvordan får jeg ChatGPT-tekst til å høres menneskelig ut på bare ett språk?**
Installer skillen som den er. Agenten laster én språkfil per oppgave, og de andre 32 blir liggende
på disken.

**Kan jeg bruke reglene uten en agent?**
Ja. `scan.py` og `freeze.py` er kommandolinjeverktøy, og regelpakkene er JSON.

## Tester

```
python3 skills/humanizer-all/tests/run.py
```

For hvert språk kontrollerer kjøringen at alle regler kompilerer, at en prøve skrevet av et menneske
ikke gir treff, at en prøve i maskinstil gir mange, og at den redigerte prøven har beholdt alle tall
og lenker.

## Lisens

MIT. Se [LICENSE](../LICENSE).
