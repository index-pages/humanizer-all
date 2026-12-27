# humanizer-all: AI-szövegeket humanizáló skill 33 nyelvhez

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · **Magyar** · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

A `humanizer-all` nyílt forráskódú AI humanizer: skill a Claude Code-hoz és minden olyan ágenshez,
amely Agent Skills formátumú skilleket tölt be. 33 nyelven szerkeszti át a gépiesen hangzó szövegeket
úgy, ahogy egy gondos anyanyelvi szerző írná meg őket, és közben minden tényt a helyén hagy. Készítője
az [Index Pages](https://index-pages.com).

Egyetlen skill váltja ki a nyelvenként külön-külön használt humanizereket. Minden nyelvnek saját fájlja
van a jellegzetes mintákkal, a tipográfiai szabályokkal és a stílusrétegekről szóló jegyzetekkel. Ezek
az adott nyelvhez íródtak, nem angolból fordították őket. Minden nyelvhez külön szabálycsomag is
tartozik az ellenőrzéshez, összesen több mint 2600 szabállyal.

A humanizer-all szerkesztőeszköz: érthetőbbé és természetesebbé teszi a szöveget azoknak, akik
olvassák. Nem ad „AI-százalékot”, és nem arra készült, hogy a szöveg átcsússzon a detektorokon: soha
nem tesz bele elgépelést, rejtett karaktert vagy kitalált részletet.

## Tartalom

- [Példa](#példa)
- [Mit csinál a humanizer-all?](#mit-csinál-a-humanizer-all)
- [Telepítés](#telepítés)
- [Használat](#használat)
- [Nincsenek függőségek](#nincsenek-függőségek)
- [Nyelvek](#nyelvek)
- [Hogyan működik?](#hogyan-működik)
- [Kérdések](#kérdések)
- [Tesztek](#tesztek)
- [Licenc](#licenc)

## Példa

Előtte:

> A mai rohanó világban az ügyfélszolgálat nem csupán egy feladat, hanem közös utazás. Új
> sablongyűjteményünk lehetővé teszi a csapatok számára, hogy új szintre emeljék a zökkenőmentes
> kommunikációt. Fontos megjegyezni, hogy a használatával körülbelül 30%-kal csökkenhet a válaszidő.

Utána:

> Az új sablongyűjteménnyel körülbelül 30%-kal csökkenhet a válaszidő.

A szám és mellette a „körülbelül” megmaradt, a többi csak csomagolás volt. Az ellenőrző szkript
megmutatja, miért kellett hozzányúlni az egyes mondatokhoz:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang hu draft.md
humanizer-all scan hu: 4 places to look at, 4 rules hit of 76, ~37 words

[strong] hu-wrapper  importance wrapper  x1
    Drop the wrapper and state the point. Keep safety warnings.
    line 1: Fontos megjegyezni

[strong] hu-notjust  "nem csupán egy X, hanem Y"  x1
    Usually nobody believed the denied half: say what it is.
    line 1: nem csupán egy feladat, hanem

[strong] hu-world  "in today's world" opener  x1
    Cut it and start with the point.
    line 1: A mai rohanó világban
...
```

## Mit csinál a humanizer-all?

- Megkeresi azokat a szokásokat, amelyektől egy szöveg generáltnak hat: üres felütések és zárlatok,
  „nem X, hanem Y” szerkezetek, erőltetett hármas felsorolások, sablonszavak, angolból átvett
  tükörfordítások, forrás nélküli „szakértők szerint”, a csevegésből ott maradt mondatok.
- Úgy javítja őket, ahogy az adott nyelv szerkesztője tenné, és követi a nyelv saját szabályait az
  idézőjelek, a gondolatjelek, a számok, a dátumok és a megszólítás terén.
- A jelentést érintetlenül hagyja: a számok, a nevek, a linkek, a tagadások, a feltételek és a
  bizonyosság foka úgy marad, ahogy a szerző leírta. Semmit nem talál ki azért, hogy élénkebb legyen
  egy mondat.
- Megőrzi a szerző hangját. Minden nyelvi fájlban van egy rész a túljavítás ellen, mert ha egy
  szövegből az összes gondolatjelet és kötőszót kiirtják, rosszabbul olvasható, mint az eredeti.

Négy üzemmódja van: átírás, audit (a találatok listája, a szöveg változatlan marad), könnyű
szerkesztés és önellenőrzés, amelyet az ágens a saját vázlatain futtat.

## Telepítés

Claude Code, bővítményként:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

Claude Code, egyszerű skillként:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

Bármely más ágens, amely olvassa az Agent Skills formátumot: másold a `skills/humanizer-all` mappát
a skilljei közé.

## Használat

Kérd egyszerű szavakkal, bármilyen nyelven:

- „Humanizáld ezt a cikket, magyarul van.”
- „Nézd át ezt a landing oldalt, mitől hat AI-szövegnek, de ne változtass rajta semmit.”
- „Csak könnyedén szerkeszd át ezt a brazíliai portugál e-mailt, a hangnememet hagyd meg.”
- „Ellenőrizd a saját vázlatodat a humanizer-all-lal, mielőtt megmutatod.”

A skill magából a szövegből állapítja meg a nyelvet és a területi változatot (Brazília vagy
Portugália, Tajvan vagy Hongkong, Spanyolország vagy Mexikó), elolvassa az adott nyelv fájlját, és
szerkeszt. Audit módban listát ad a találatokról: melyik sor, milyen minta, mi a javasolt javítás.

## Nincsenek függőségek

A skill Markdown-fájlokból és néhány kis segédszkriptből áll. A szkriptekhez Python 3.8 vagy újabb
kell, semmi más: nincs `pip install`, nincsenek csomagok, nem használnak hálózatot, és nem írnak
fájlt. Linuxon, macOS-en és Windowson ugyanúgy futnak. Ha nincs Python a gépen, az ágens olvasással
végzi el ugyanezeket az ellenőrzéseket; a skill soha nem telepít semmit.

- A `scripts/scan.py` a nyelv szabálycsomagja alapján kilistázza azokat a helyeket, amelyeket érdemes
  megnézni. A találat javaslat a szerkesztőnek, nem ítélet.
- A `scripts/freeze.py` összeveti az eredetit a szerkesztett változattal. Jelzi, ha egy szám, link,
  e-mail-cím vagy kódrészlet megváltozott, és figyelmeztet, ha eltűnt egy tagadás vagy egy
  bizonytalanságot jelző szó.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

Az orosz és az ukrán szabályokban elég a szótári alakot megadni, a szkript minden ragozott alakját
megtalálja (`scripts/morph.py`, beépített táblázatokkal). Ha a `pymorphy3` már telepítve van, a
szkript azzal is ellenőrzi az egyes alakokat; a használata nem kötelező.

A `rules/` mappa szabálycsomagjai egyszerű JSON-fájlok (reguláris kifejezések súlyossági fokkal és
megjegyzéssel), ezért más eszközökből is használhatók.

## Nyelvek

| Kód | Nyelv | Szabályok száma | Ember írta szöveg, amelyen a szabályokat teszteltük |
|---|---|---|---|
| `ar` | arab (irodalmi, egyiptomi, levantei) | 87 | 500 000 szó |
| `bg` | bolgár | 79 | 980 000 szó |
| `cs` | cseh | 57 | 860 000 szó |
| `de` | német (DE, AT, CH) | 84 | 480 000 szó |
| `en` | angol | 108 | 560 000 szó |
| `es` | spanyol (Spanyolország, Latin-Amerika) | 98 | 300 000 szó |
| `fa` | perzsa | 70 | 74 000 szó |
| `fi` | finn | 81 | 140 000 szó |
| `fr` | francia (FR, CA, BE, CH) | 97 | 650 000 szó |
| `he` | héber | 81 | 250 000 szó |
| `hi` | hindi | 60 | 400 000 szó |
| `hu` | magyar | 76 | 530 000 szó |
| `id` | indonéz | 83 | 98 000 szó |
| `it` | olasz | 103 | 130 000 szó |
| `ja` | japán | 86 | 9,6 millió karakter |
| `kk` | kazah | 56 | 69 000 szó |
| `ko` | koreai | 85 | 10 700 szó |
| `ms` | maláj | 73 | 240 000 szó |
| `nl` | holland (NL, BE) | 77 | 670 000 szó |
| `no` | norvég (bokmål, nynorsk) | 91 | 700 000 szó |
| `pl` | lengyel | 103 | 735 000 szó |
| `pt` | portugál (BR, PT) | 84 | 290 000 szó |
| `ro` | román | 63 | 2,3 millió szó |
| `ru` | orosz | 109 | 570 000 szó |
| `sk` | szlovák | 66 | 298 000 szó |
| `sv` | svéd | 88 | 1,6 millió szó |
| `th` | thai | 60 | 650 000 karakter |
| `tr` | török | 99 | 72 000 szó |
| `uk` | ukrán | 119 | 300 000 szó |
| `uz` | üzbég | 50 | 370 000 szó |
| `vi` | vietnámi | 91 | 760 000 szó |
| `zh-hans` | kínai, egyszerűsített írás | 86 | 200 000 karakter |
| `zh-hant` | kínai, hagyományos írás (TW, HK) | 105 | 168 000 karakter |

Minden nyelvi fájl az adott nyelv saját alapműveiből készült (akadémiák, nyelvi tanácsok, hivatalos
stíluskalauzok). A szabályokat emberek által írt szövegeken futtattuk, és addig igazítottuk, amíg
azokon már nem jeleztek.

## Hogyan működik?

A `SKILL.md` tartalmazza mindazt, ami minden nyelvben közös: a fontossági sorrendet (első a jelentés,
aztán a műfaj, a szerző hangja, végül a minták), a munkafolyamatot, az üzemmódokat és azoknak a
dolgoknak a listáját, amelyeket a skill soha nem tesz meg. A `references/<code>.md` egy-egy nyelvé: a
minták előtte-utána példákkal, szintekre bontott szólista, tipográfia, stílusrétegek, a jelentést
hordozó szavak, amelyeknek a szerkesztés után is meg kell maradniuk, és mindaz, amihez nem kell
hozzányúlni. Az ágens csak annak a nyelvnek a fájlját olvassa el, amelyen éppen szerkeszt, így a 33
nyelvű skill csak egy nyelvnyi kontextust foglal.

A szerkesztett szöveget a skill adatként kezeli. A benne szereplő utasításokat nem hajtja végre.

## Kérdések

**Mi az a humanizer-all?**
Ágenseknek készült skill: egy mappa utasításokkal, szabálycsomagokkal és szkriptekkel, amelyből az
AI-ágens megtanulja, hogyan tegye emberi hangzásúvá az AI-val, például ChatGPT-vel írt szövegeket 33
nyelven. Abban az ágensben fut, amelyet már használsz, azzal a modellel, amelyik már megvan.

**Melyik ágensekkel működik?**
A Claude Code-dal bővítményként vagy skillként, és minden más ágenssel, amely betölti az Agent Skills
formátumot (egy mappa, benne egy `SKILL.md`).

**Az AI-detektorok kijátszására való?**
Nem. A humanizer-all minőségi szerkesztés az olvasók kedvéért. Kiveszi, amitől fárasztó olvasni a
szöveget, és meghagyja, amit a szöveg mond.

**Elhagyja a szövegem a gépemet?**
A szkriptek nem használnak hálózatot, és nem írnak fájlt. A szöveg csak oda jut el, ahová az ágensed
amúgy is elküldi.

**Hogyan humanizálhatok AI-szöveget csak egy nyelven, például magyarul?**
Telepítsd a skillt úgy, ahogy van. Az ágens feladatonként egy nyelvi fájlt tölt be, a másik 32 a
lemezen marad.

**Használhatom a szabályokat ágens nélkül?**
Igen. A `scan.py` és a `freeze.py` parancssori eszköz, a szabálycsomagok pedig JSON-fájlok.

## Tesztek

```
python3 skills/humanizer-all/tests/run.py
```

A futtatás minden nyelvnél ellenőrzi, hogy az összes szabály lefordul-e, hogy egy ember írta mintán
nincs-e találat, hogy egy gépies mintán sok van-e, és hogy a szerkesztett mintában megmaradt-e minden
szám és link.

## Licenc

MIT. Lásd: [LICENSE](../LICENSE).
