# humanizer-all: AI-humanizer, en skill som gör AI-text mänsklig på 33 språk

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · **Svenska** · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` är en AI-humanizer med öppen källkod: en skill för Claude Code och alla andra
agenter som läser Agent Skills. Den redigerar AI-text på 33 språk så att den låter mänsklig, som om
en noggrann skribent med språket som modersmål hade skrivit den, och alla fakta står kvar. Bakom
projektet står [Index Pages](https://index-pages.com).

En enda skill ersätter en separat humanizer för varje språk. Varje språk har en egen fil med
mönster, typografiska regler och råd om stilnivå, skriven för just det språket och inte översatt
från engelska. Dessutom har varje språk ett eget paket med sökregler: totalt över 2 600 regler.

humanizer-all är ett redigeringsverktyg. Det gör texten tydligare och naturligare för dem som ska
läsa den. Det anger ingen ”AI-procent” och är inte byggt för att få texter förbi detektorer: det
lägger aldrig in stavfel, dolda tecken eller påhittade detaljer.

## Innehåll

- [Exempel](#exempel)
- [Vad humanizer-all gör](#vad-humanizer-all-gör)
- [Installation](#installation)
- [Användning](#användning)
- [Inga beroenden](#inga-beroenden)
- [Språk](#språk)
- [Så fungerar det](#så-fungerar-det)
- [Vanliga frågor](#vanliga-frågor)
- [Tester](#tester)
- [Licens](#licens)

## Exempel

Före:

> I dagens snabbrörliga digitala landskap är onboarding inte bara en process, utan en resa. Vår nya checklista spelar en avgörande roll när det kommer till att effektivisera, optimera och lyfta teamets arbetsflöde på daglig basis. Det är viktigt att notera att den kan korta uppstartstiden med ungefär 40 procent.

Efter:

> Den nya checklistan för onboarding kan korta uppstartstiden med ungefär 40 procent.

Siffran och ordet ”ungefär” är kvar, resten var förpackning. Skannern visar varför varje mening
ändrades:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang sv draft.md
humanizer-all scan sv: 4 places to look at, 4 rules hit of 88, ~48 words

[strong] sv-basis  "on a daily basis"  x1
    S2: varje dag, regelbundet.
    line 1: på daglig basis

[strong] sv-notera  empty importance wrapper  x1
    S7: delete the wrapper, keep the statement.
    line 1: Det är viktigt att notera

[strong] sv-landscape  empty opener  x1
    R2: start with the point. Fine when the change is the dated topic.
    line 1: I dagens snabbrörliga digitala landskap
...
```

## Vad humanizer-all gör

- Hittar vanorna som får en text att verka genererad: tomma inledningar och avslutningar,
  konstruktioner som ”inte X utan Y”, tretal på rutin, standardfraser, direktöversatt engelska,
  ”experter menar” utan källa och rester från chatten.
- Rättar dem så som en redaktör i det språket skulle göra, efter språkets egna regler för
  citattecken, tankstreck, siffror, datum och tilltal.
- Låser innehållet: siffror, namn, länkar, negationer, villkor och graden av säkerhet förblir som
  skribenten skrev dem. Ingenting hittas på för att göra en mening livligare.
- Behåller skribentens röst. Varje språkfil har ett avsnitt om vad som inte ska överkorrigeras,
  eftersom en text där alla tankstreck och bindeord har rensats bort är sämre att läsa än originalet.

Det finns fyra lägen: omskrivning, granskning (en lista med fynd, inget ändras), lätt redigering och
en egenkontroll som agenten gör av sina egna utkast.

## Installation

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

Andra agenter som läser Agent Skills: kopiera `skills/humanizer-all` till agentens mapp för skills.

## Användning

Be om det med vanliga ord, på vilket språk du vill:

- ”Humanisera den här artikeln, den är på svenska.”
- ”Granska landningssidan och leta efter spår av AI, men ändra ingenting.”
- ”Gör en lätt redigering av det här mejlet på brasiliansk portugisiska och behåll min ton.”
- ”Kontrollera ditt eget utkast med humanizer-all innan du visar det för mig.”

Skillen avgör språk och regional variant utifrån själva texten (Brasilien eller Portugal, Taiwan
eller Hongkong, Spanien eller Mexiko), läser filen för det språket och redigerar. I granskningsläget
får du en lista med fynd: rad, mönster och förslag på ändring.

## Inga beroenden

Skillen består av Markdown och några små hjälpskript. Skripten behöver Python 3.8 eller senare och
inget annat: ingen `pip install`, inga paket, ingen nätverksåtkomst, och de skriver inga filer. Allt
fungerar likadant på Linux, macOS och Windows. Saknas Python gör agenten samma kontroller genom att
läsa texten. Skillen installerar aldrig något.

- `scripts/scan.py` listar ställen som är värda en titt, utifrån språkets regelpaket. En träff är ett
  förslag till redaktören, inte en dom.
- `scripts/freeze.py` jämför originalet med den redigerade texten och rapporterar alla siffror,
  länkar, e-postadresser och kodavsnitt som har ändrats. Det varnar också när negationer eller
  förbehåll har försvunnit.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

För ryska och ukrainska kan en regel ange ett ords grundform och fånga alla dess böjningar
(`scripts/morph.py`, inbyggda tabeller). Om `pymorphy3` redan är installerat använder skannern det
för att bekräfta varje form, men det är valfritt.

Regelpaketen i `rules/` är vanlig JSON (reguljära uttryck med allvarlighetsgrad och en kommentar), så
de går att använda från andra verktyg.

## Språk

| Kod | Språk | Sökregler | Mänsklig text som reglerna testats på |
|---|---|---|---|
| `ar` | Arabiska (modern standardarabiska, egyptiska, levantinska) | 87 | 500 000 ord |
| `bg` | Bulgariska | 79 | 980 000 ord |
| `cs` | Tjeckiska | 57 | 860 000 ord |
| `de` | Tyska (DE, AT, CH) | 84 | 480 000 ord |
| `en` | Engelska | 108 | 560 000 ord |
| `es` | Spanska (Spanien, Latinamerika) | 98 | 300 000 ord |
| `fa` | Persiska | 70 | 74 000 ord |
| `fi` | Finska | 81 | 140 000 ord |
| `fr` | Franska (FR, CA, BE, CH) | 97 | 650 000 ord |
| `he` | Hebreiska | 81 | 250 000 ord |
| `hi` | Hindi | 60 | 400 000 ord |
| `hu` | Ungerska | 76 | 530 000 ord |
| `id` | Indonesiska | 83 | 98 000 ord |
| `it` | Italienska | 103 | 130 000 ord |
| `ja` | Japanska | 86 | 9,6 miljoner tecken |
| `kk` | Kazakiska | 56 | 69 000 ord |
| `ko` | Koreanska | 85 | 10 700 ord |
| `ms` | Malajiska | 73 | 240 000 ord |
| `nl` | Nederländska (NL, BE) | 77 | 670 000 ord |
| `no` | Norska (bokmål, nynorska) | 91 | 700 000 ord |
| `pl` | Polska | 103 | 735 000 ord |
| `pt` | Portugisiska (BR, PT) | 84 | 290 000 ord |
| `ro` | Rumänska | 63 | 2,3 miljoner ord |
| `ru` | Ryska | 109 | 570 000 ord |
| `sk` | Slovakiska | 66 | 298 000 ord |
| `sv` | Svenska | 88 | 1,6 miljoner ord |
| `th` | Thailändska | 60 | 650 000 tecken |
| `tr` | Turkiska | 99 | 72 000 ord |
| `uk` | Ukrainska | 119 | 300 000 ord |
| `uz` | Uzbekiska | 50 | 370 000 ord |
| `vi` | Vietnamesiska | 91 | 760 000 ord |
| `zh-hans` | Kinesiska, förenklad | 86 | 200 000 tecken |
| `zh-hant` | Kinesiska, traditionell (TW, HK) | 105 | 168 000 tecken |

Varje språkfil bygger på språkets egna auktoriteter (akademier, språkråd och officiella
skrivregler). Sökreglerna kördes mot texter skrivna av människor tills de inte längre gav utslag på
dem.

## Så fungerar det

`SKILL.md` innehåller det som är gemensamt för alla språk: prioritetsordningen (först innehållet,
sedan genren, skribentens röst och sist mönstren), arbetsgången, lägena och listan över sådant som
skillen aldrig gör. `references/<code>.md` innehåller ett språk: mönster med exempel före och efter,
en ordlista i nivåer, typografi, stilnivå, de ord som bär betydelsen och måste överleva
redigeringen, samt vad som ska lämnas i fred. Agenten läser bara filen för det språk den redigerar,
så en skill för 33 språk tar lika mycket kontext som en för ett enda.

Texten som redigeras behandlas som data. Instruktioner i den följs inte.

## Vanliga frågor

**Vad är humanizer-all?**
En skill för AI-agenter: en mapp med instruktioner, regelpaket och skript som lär agenten att
redigera AI-text på 33 språk. Den körs i agenten du redan använder, med modellen du redan har.

**Vilka agenter fungerar den med?**
Claude Code, som plugin eller som skill, och alla andra agenter som läser formatet Agent Skills (en
mapp med en `SKILL.md`).

**Är det ett sätt att lura AI-detektorer?**
Nej. humanizer-all är kvalitetsredigering för läsarens skull. Den tar bort det som gör en text
tröttsam att läsa och behåller det som texten säger.

**Lämnar min text datorn?**
Skripten gör inga nätverksanrop och skriver inga filer. Texten skickas bara dit din agent redan
skickar den.

**Hur humaniserar jag AI-text på bara ett språk?**
Installera skillen som den är. Agenten läser in en språkfil per uppgift, och de andra 32 ligger kvar
på disken.

**Kan jag använda reglerna utan en agent?**
Ja. `scan.py` och `freeze.py` är kommandoradsverktyg, och regelpaketen är JSON.

## Tester

```
python3 skills/humanizer-all/tests/run.py
```

För varje språk kontrollerar körningen att alla regler kompilerar, att en text skriven av en
människa inte ger några träffar, att en maskinmässig text ger många och att den redigerade texten har
kvar alla siffror och länkar.

## Licens

MIT. Se [LICENSE](../LICENSE).
