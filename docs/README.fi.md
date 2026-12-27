# humanizer-all: tekoälytekstin humanizer-skilli 33 kielelle

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · **Suomi** · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` on avoimen lähdekoodin humanizer-skilli Claude Codelle ja kaikille agenteille, jotka
osaavat ladata Agent Skills -muotoisia skillejä. Se inhimillistää tekoälytekstin 33 kielellä: teksti
muokataan sellaiseksi kuin huolellinen äidinkielinen kirjoittaja sen kirjoittaisi, ja kaikki faktat
pysyvät paikallaan. Tekijä on [Index Pages](https://index-pages.com).

Yksi skilli korvaa kielikohtaiset humanizerit. Jokaisella kielellä on oma tiedostonsa, jossa ovat
tekstin tunnusmerkit, typografian normit ja tyylilajia koskevat ohjeet. Ne on kirjoitettu juuri sille
kielelle eikä käännetty englannista. Lisäksi jokaisella kielellä on oma sääntöpakettinsa tekstin
skannaamiseen. Sääntöjä on yhteensä yli 2 600.

humanizer-all on editointityökalu. Se tekee tekstistä selkeämpää ja luonnollisempaa lukijalle. Se ei
anna ”tekoälyprosenttia”, eikä sitä ole tehty tekstin saamiseen tunnistimien ohi: se ei koskaan
lisää kirjoitusvirheitä, piilomerkkejä eikä keksittyjä yksityiskohtia.

## Sisällys

- [Esimerkki](#esimerkki)
- [Mitä humanizer-all tekee](#mitä-humanizer-all-tekee)
- [Asennus](#asennus)
- [Käyttö](#käyttö)
- [Ei riippuvuuksia](#ei-riippuvuuksia)
- [Kielet](#kielet)
- [Näin se toimii](#näin-se-toimii)
- [Kysymyksiä](#kysymyksiä)
- [Testit](#testit)
- [Lisenssi](#lisenssi)

## Esimerkki

Ennen:

> Nykypäivän nopeatempoisessa maailmassa perehdytyksessä kyse ei ole vain prosessista, vaan matkasta.
> Uusi tarkistuslistamme näyttelee keskeistä roolia tiimien työn sujuvoittamisessa, optimoinnissa ja
> kehittämisessä. On tärkeää huomata, että se voi lyhentää käyttöönottoaikaa noin 40 prosenttia.

Jälkeen:

> Uusi perehdytyksen tarkistuslista voi lyhentää käyttöönottoaikaa noin 40 prosenttia.

Luku ja sen ”noin” säilyivät, kaikki muu oli pakkausta. Skanneri näyttää, miksi kuhunkin virkkeeseen
koskettiin:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang fi luonnos.md
humanizer-all scan fi: 4 places to look at, 4 rules hit of 81, ~32 words

[strong] fi-huomata  filler lead-in  x1
    R1: delete it, keep the statement.
    line 1: On tärkeää huomata

[strong] fi-world  empty opener  x1
    R5: start with the point.
    line 1: Nykypäivän nopeatempoisessa maailmassa

[medium] fi-staged  staged contrast  x1
    R2: state the second half. Fine when the first half is a real misunderstanding.
    line 1: kyse ei ole vain prosessista, vaan 
...
```

## Mitä humanizer-all tekee

- Löytää tavat, joista tekstin tunnistaa koneen tuottamaksi: tyhjät aloitukset ja lopetukset, ”ei X
  vaan Y” -rakenteet, väkisin tehdyt kolmen sarjat, vakiosanaston, käännöslainat englannista,
  lähteettömät ”asiantuntijat sanovat” -viittaukset ja chattikeskustelun jäänteet.
- Korjaa ne niin kuin kyseisen kielen kustannustoimittaja ne korjaisi, kielen omien normien mukaan:
  lainausmerkit, ajatusviivat, luvut, päivämäärät ja puhuttelu.
- Pitää merkityksen lukittuna: luvut, nimet, linkit, kiellot, ehdot ja varmuuden aste jäävät sellaisiksi
  kuin kirjoittaja ne kirjoitti. Mitään ei keksitä virkkeen elävöittämiseksi.
- Säilyttää kirjoittajan äänen. Jokaisessa kielitiedostossa on osio siitä, mitä ei pidä korjata liikaa,
  koska teksti, josta on poistettu joka ainoa ajatusviiva ja sidesana, on huonompi kuin alkuperäinen.

Tiloja on neljä: uudelleenkirjoitus, auditointi (lista löydöksistä, mitään ei muuteta), kevyt
viimeistely ja itsetarkistus, jonka agentti tekee omille luonnoksilleen.

## Asennus

Claude Code, liitännäisenä:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

Claude Code, pelkkänä skillinä:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

Muut agentit, jotka lukevat Agent Skills -muotoa: kopioi `skills/humanizer-all` agentin
skillikansioon.

## Käyttö

Pyydä tavallisin sanoin, millä kielellä tahansa:

- ”Inhimillistä tämä artikkeli, se on suomeksi.”
- ”Etsi tältä laskeutumissivulta tekoälytekstin merkit, älä muuta mitään.”
- ”Viimeistele kevyesti tämä brasilianportugalinkielinen sähköposti ja säilytä oma sävyni.”
- ”Tarkista oma luonnoksesi humanizer-allilla, ennen kuin näytät sen minulle.”

Skilli päättelee kielen ja sen alueellisen muodon itse tekstistä (Brasilia vai Portugali, Taiwan vai
Hongkong, Espanja vai Meksiko), lukee kyseisen kielen tiedoston ja muokkaa tekstin. Auditointitilassa
se palauttaa listan löydöksistä: rivin, tunnusmerkin ja korjausehdotuksen.

## Ei riippuvuuksia

Skilli koostuu Markdown-tiedostoista ja pienistä apuskripteistä. Skriptit tarvitsevat Python 3.8:n tai
uudemman eivätkä mitään muuta: ei `pip install` -komentoa, ei paketteja, ei verkkoyhteyttä, ei levylle
kirjoitettavia tiedostoja. Skilli toimii samalla tavalla Linuxissa, macOS:ssä ja Windowsissa. Jos
Python puuttuu, agentti tekee samat tarkistukset lukemalla. Skilli ei koskaan asenna mitään.

- `scripts/scan.py` listaa kielen sääntöpaketin perusteella kohdat, jotka kannattaa katsoa. Osuma on
  ehdotus editoijalle, ei tuomio.
- `scripts/freeze.py` vertaa muokattua tekstiä alkuperäiseen ja ilmoittaa jokaisen muuttuneen luvun,
  linkin, sähköpostiosoitteen ja koodinpätkän. Se myös varoittaa, jos kieltoja tai varauksia on
  kadonnut.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

Venäjässä ja ukrainassa sääntöön voi kirjoittaa sanan perusmuodon, jolloin se löytää kaikki
taivutusmuodot (`scripts/morph.py`, sisäänrakennetut taulukot). Jos `pymorphy3` on jo asennettu,
skanneri varmistaa sillä jokaisen muodon. Se on valinnainen.

Hakemiston `rules/` sääntöpaketit ovat tavallista JSONia (säännöllisiä lausekkeita, joilla on
vakavuusaste ja huomautus), joten niitä voi käyttää myös muista työkaluista.

## Kielet

| Koodi | Kieli | Skannaussääntöjä | Ihmisten kirjoittama teksti, jolla säännöt testattiin |
|---|---|---|---|
| `ar` | arabia (MSA, Egypti, Levantti) | 87 | 500 000 sanaa |
| `bg` | bulgaria | 79 | 980 000 sanaa |
| `cs` | tšekki | 57 | 860 000 sanaa |
| `de` | saksa (DE, AT, CH) | 84 | 480 000 sanaa |
| `en` | englanti | 108 | 560 000 sanaa |
| `es` | espanja (Espanja, Latinalainen Amerikka) | 98 | 300 000 sanaa |
| `fa` | persia | 70 | 74 000 sanaa |
| `fi` | suomi | 81 | 140 000 sanaa |
| `fr` | ranska (FR, CA, BE, CH) | 97 | 650 000 sanaa |
| `he` | heprea | 81 | 250 000 sanaa |
| `hi` | hindi | 60 | 400 000 sanaa |
| `hu` | unkari | 76 | 530 000 sanaa |
| `id` | indonesia | 83 | 98 000 sanaa |
| `it` | italia | 103 | 130 000 sanaa |
| `ja` | japani | 86 | 9,6 miljoonaa merkkiä |
| `kk` | kazakki | 56 | 69 000 sanaa |
| `ko` | korea | 85 | 10 700 sanaa |
| `ms` | malaiji | 73 | 240 000 sanaa |
| `nl` | hollanti (NL, BE) | 77 | 670 000 sanaa |
| `no` | norja (bokmål, nynorsk) | 91 | 700 000 sanaa |
| `pl` | puola | 103 | 735 000 sanaa |
| `pt` | portugali (BR, PT) | 84 | 290 000 sanaa |
| `ro` | romania | 63 | 2,3 miljoonaa sanaa |
| `ru` | venäjä | 109 | 570 000 sanaa |
| `sk` | slovakki | 66 | 298 000 sanaa |
| `sv` | ruotsi | 88 | 1,6 miljoonaa sanaa |
| `th` | thai | 60 | 650 000 merkkiä |
| `tr` | turkki | 99 | 72 000 sanaa |
| `uk` | ukraina | 119 | 300 000 sanaa |
| `uz` | uzbekki | 50 | 370 000 sanaa |
| `vi` | vietnam | 91 | 760 000 sanaa |
| `zh-hans` | kiina, yksinkertaistettu | 86 | 200 000 merkkiä |
| `zh-hant` | kiina, perinteinen (TW, HK) | 105 | 168 000 merkkiä |

Jokainen kielitiedosto on kirjoitettu kielen omien perusteosten pohjalta (akatemiat, kielilautakunnat,
viralliset tyylioppaat), ja sen skannaussääntöjä on ajettu ihmisten kirjoittamaa tekstiä vasten, kunnes
ne pysyivät siinä hiljaa.

## Näin se toimii

`SKILL.md` sisältää sen, mikä on kaikissa kielissä samaa: tärkeysjärjestyksen (ensin merkitys, sitten
tekstilaji, sitten kirjoittajan ääni, sitten tunnusmerkit), työnkulun, tilat ja luettelon asioista,
joita skilli ei koskaan tee. `references/<code>.md` sisältää yhden kielen: tunnusmerkit ja niistä
esimerkit ennen ja jälkeen, tasoihin jaetun sanalistan, typografian, tyylilajit, merkitystä kantavat
sanat, joiden on säilyttävä muokkauksessa, sekä sen, mihin ei pidä koskea. Agentti lukee vain
muokattavan kielen tiedoston, joten 33 kielen skilli vie kontekstia yhden kielen verran.

Muokattavaa tekstiä käsitellään datana. Sen sisältämiä ohjeita ei noudateta.

## Kysymyksiä

**Mikä humanizer-all on?**
Agentin skilli eli kansio, jonka ohjeet, sääntöpaketit ja skriptit opettavat tekoälyagentin muokkaamaan
tekoälyltä kuulostavaa tekstiä 33 kielellä. Se toimii agentissa, jota jo käytät, ja mallilla, joka
sinulla jo on.

**Minkä agenttien kanssa se toimii?**
Claude Coden (liitännäisenä tai skillinä) ja kaikkien muiden sellaisten agenttien kanssa, jotka
lataavat Agent Skills -muotoisia skillejä (kansio, jossa on `SKILL.md`).

**Onko tämä keino kiertää tekoälytunnistimia?**
Ei. humanizer-all on laadukasta editointia lukijoita varten. Se poistaa sen, mikä tekee tekstistä
raskasta lukea, ja säilyttää sen, mitä teksti sanoo.

**Lähteekö tekstini koneeltani?**
Skriptit eivät ota verkkoyhteyksiä eivätkä kirjoita tiedostoja. Teksti menee vain sinne, minne agenttisi
sen jo muutenkin lähettää.

**Miten saan ChatGPT:n tekstin kuulostamaan ihmisen kirjoittamalta vain yhdellä kielellä?**
Asenna skilli sellaisenaan. Agentti lataa yhden kielitiedoston tehtävää kohti, ja muut 32 jäävät
levylle.

**Voinko käyttää sääntöjä ilman agenttia?**
Kyllä. `scan.py` ja `freeze.py` ovat komentorivityökaluja, ja sääntöpaketit ovat JSONia.

## Testit

```
python3 skills/humanizer-all/tests/run.py
```

Ajo tarkistaa jokaisesta kielestä, että kaikki säännöt kääntyvät, ihmisen kirjoittama näyte ei tuota
osumia, koneen tyylinen näyte tuottaa niitä paljon ja muokatussa näytteessä ovat tallella kaikki luvut
ja linkit.

## Lisenssi

MIT. Katso [LICENSE](../LICENSE).
