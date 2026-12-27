# humanizer-all: AI humanizer, skill na poľudštenie textu v 33 jazykoch

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · **Slovenčina** · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` je open-source AI humanizer: skill pre Claude Code a pre každého agenta, ktorý
načítava Agent Skills. Upravuje texty, z ktorých cítiť umelú inteligenciu, v 33 jazykoch tak, aby sa
čítali, akoby ich napísal pozorný autor vo svojej materinčine, a všetky fakty necháva na mieste.
Vytvorili ho [Index Pages](https://index-pages.com).

Jeden skill nahrádza samostatný humanizer pre každý jazyk. Každý jazyk má vlastný súbor so vzormi,
typografickými normami a poznámkami k štýlu, napísaný priamo preň, nie preložený z angličtiny, a
vlastný balík pravidiel pre skener. Spolu je to viac ako 2 600 pravidiel.

humanizer-all je nástroj na redigovanie. Text je po úprave jasnejší a prirodzenejší pre ľudí, ktorí
ho čítajú. Neuvádza žiadne „percento AI“ a nie je určený na to, aby text prešiel cez detektory:
nikdy nepridáva preklepy, skryté znaky ani vymyslené podrobnosti.

## Obsah

- [Príklad](#príklad)
- [Čo humanizer-all robí](#čo-humanizer-all-robí)
- [Inštalácia](#inštalácia)
- [Použitie](#použitie)
- [Žiadne závislosti](#žiadne-závislosti)
- [Jazyky](#jazyky)
- [Ako to funguje](#ako-to-funguje)
- [Otázky](#otázky)
- [Testy](#testy)
- [Licencia](#licencia)

## Príklad

Pred úpravou:

> V dnešnej uponáhľanej dobe zaúčanie nových kolegov nie je len proces, je to cesta. Náš nový
> kontrolný zoznam zohráva kľúčovú úlohu pri zrýchľovaní, optimalizácii a posúvaní práce tímov na
> vyššiu úroveň. Je dôležité poznamenať, že dokáže skrátiť prípravu približne o 40 %.

Po úprave:

> Nový kontrolný zoznam na zaúčanie kolegov dokáže skrátiť prípravu približne o 40 %.

Číslo aj slovo „približne“ zostali, zvyšok bol iba obal. Skener ukáže, prečo sa menila každá veta:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang sk draft.md
humanizer-all scan sk: 4 places to look at, 4 rules hit of 66, ~40 words

[strong] sk-r10  changing-world opener  x1
    Pattern sk-03. Start with the fact that follows.
    line 1: V dnešnej uponáhľanej dobe

[strong] sk-r11  "it is worth noting"  x1
    Pattern sk-04. State the fact; keep it for one legal or safety condition.
    line 1: Je dôležité poznamenať

[medium] sk-r12  "plays a key role"  x1
    Pattern sk-05. Say what the thing does; fine for people in events.
    line 1: zohráva kľúčovú úlohu
...
```

## Čo humanizer-all robí

- Nájde zvyky, pre ktoré text pôsobí ako vygenerovaný: prázdne úvody a závery, konštrukcie typu
  „nie X, ale Y“, nasilu poskladané trojice, ošúchané slová, kalky z angličtiny, „odborníci tvrdia“
  bez zdroja, zvyšky konverzácie s chatbotom.
- Opraví ich tak, ako by to urobil redaktor daného jazyka, podľa jeho vlastných noriem pre
  úvodzovky, pomlčky, čísla, dátumy a oslovenie.
- Význam nechá nedotknutý: čísla, mená, odkazy, zápory, podmienky aj miera istoty zostávajú tak, ako
  ich napísal autor. Nič si nevymýšľa, aby veta znela živšie.
- Zachová autorov hlas. Súbor každého jazyka má časť o tom, čo neopravovať, lebo text, z ktorého
  zmizli všetky pomlčky a všetky spájacie výrazy, sa číta horšie ako pôvodný.

Má štyri režimy: prepísanie, audit (zoznam nálezov, v texte sa nič nemení), ľahkú úpravu a
sebakontrolu, ktorou agent prejde vlastné koncepty.

## Inštalácia

Claude Code, ako plugin:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

Claude Code, ako obyčajný skill:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

Iný agent, ktorý číta Agent Skills: skopírujte `skills/humanizer-all` do jeho priečinka so skillmi.

## Použitie

Napíšte bežnými slovami a v ľubovoľnom jazyku, čo potrebujete:

- „Poľudšti tento článok, je v slovenčine.“
- „Skontroluj túto landing page, či v nej nevidno stopy AI, ale nič nemeň.“
- „Zľahka uprav tento e-mail v rakúskej nemčine a zachovaj môj tón.“
- „Skôr než mi ukážeš svoj koncept, skontroluj ho cez humanizer-all.“

Jazyk aj jeho regionálnu podobu určí skill zo samotného textu (Brazília alebo Portugalsko, Taiwan
alebo Hongkong, Španielsko alebo Mexiko), prečíta si súbor pre daný jazyk a text upraví. V režime
auditu vráti zoznam nálezov s riadkom, vzorom a návrhom opravy.

## Žiadne závislosti

Skill tvorí Markdown a niekoľko malých pomocných skriptov. Skriptom stačí Python 3.8 alebo novší:
nepotrebujú `pip install`, balíky ani prístup na sieť a nezapisujú žiadne súbory. Na Linuxe, macOS
aj Windowse fungujú rovnako. Ak Python chýba, agent urobí tie isté kontroly čítaním; skill nikdy nič
neinštaluje.

- `scripts/scan.py` vypíše miesta, ktoré sa oplatí pozrieť, podľa balíka pravidiel pre daný jazyk.
  Nález je podnet pre redaktora, nie verdikt.
- `scripts/freeze.py` porovná originál s úpravou, ohlási každé zmenené číslo, odkaz, e-mail alebo
  úsek kódu a upozorní, keď zmizli zápory alebo slová vyjadrujúce neistotu.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

Pri ruštine a ukrajinčine môže pravidlo uviesť slovníkový tvar a zachytiť všetky jeho koncovky
(`scripts/morph.py`, vstavané tabuľky). Ak už máte nainštalovaný `pymorphy3`, skener si ním každý
tvar overí; je nepovinný.

Balíky pravidiel v priečinku `rules/` sú obyčajný JSON (regulárne výrazy so závažnosťou a
poznámkou), takže sa dajú použiť aj z iných nástrojov.

## Jazyky

| Kód | Jazyk | Pravidlá skenera | Ľudské texty, na ktorých sa pravidlá testovali |
|---|---|---|---|
| `ar` | arabčina (moderná spisovná, egyptská, levantská) | 87 | 500 000 slov |
| `bg` | bulharčina | 79 | 980 000 slov |
| `cs` | čeština | 57 | 860 000 slov |
| `de` | nemčina (DE, AT, CH) | 84 | 480 000 slov |
| `en` | angličtina | 108 | 560 000 slov |
| `es` | španielčina (Španielsko, Latinská Amerika) | 98 | 300 000 slov |
| `fa` | perzština | 70 | 74 000 slov |
| `fi` | fínčina | 81 | 140 000 slov |
| `fr` | francúzština (FR, CA, BE, CH) | 97 | 650 000 slov |
| `he` | hebrejčina | 81 | 250 000 slov |
| `hi` | hindčina | 60 | 400 000 slov |
| `hu` | maďarčina | 76 | 530 000 slov |
| `id` | indonézština | 83 | 98 000 slov |
| `it` | taliančina | 103 | 130 000 slov |
| `ja` | japončina | 86 | 9,6 milióna znakov |
| `kk` | kazaština | 56 | 69 000 slov |
| `ko` | kórejčina | 85 | 10 700 slov |
| `ms` | malajčina | 73 | 240 000 slov |
| `nl` | holandčina (NL, BE) | 77 | 670 000 slov |
| `no` | nórčina (bokmål, nynorsk) | 91 | 700 000 slov |
| `pl` | poľština | 103 | 735 000 slov |
| `pt` | portugalčina (BR, PT) | 84 | 290 000 slov |
| `ro` | rumunčina | 63 | 2,3 milióna slov |
| `ru` | ruština | 109 | 570 000 slov |
| `sk` | slovenčina | 66 | 298 000 slov |
| `sv` | švédčina | 88 | 1,6 milióna slov |
| `th` | thajčina | 60 | 650 000 znakov |
| `tr` | turečtina | 99 | 72 000 slov |
| `uk` | ukrajinčina | 119 | 300 000 slov |
| `uz` | uzbečtina | 50 | 370 000 slov |
| `vi` | vietnamčina | 91 | 760 000 slov |
| `zh-hans` | čínština, zjednodušené písmo | 86 | 200 000 znakov |
| `zh-hant` | čínština, tradičné písmo (TW, HK) | 105 | 168 000 znakov |

Súbor každého jazyka vychádza z jeho vlastných príručiek (akadémie, jazykové rady, oficiálne
štylistické príručky). Pravidlá skenera sa púšťali na texty napísané ľuďmi, až kým na nich neostali
ticho.

## Ako to funguje

`SKILL.md` obsahuje to, čo je vo všetkých jazykoch rovnaké: poradie priorít (najprv význam, potom
žáner, potom autorov hlas a až potom vzory), pracovný postup, režimy a zoznam vecí, ktoré skill nikdy
nerobí. `references/<code>.md` patrí jednému jazyku: sú v ňom vzory s príkladmi pred úpravou a po
nej, zoznam slov rozdelený do stupňov, typografia, štýlové roviny, slová, ktoré nesú význam a musia
úpravu prežiť, a tiež to, čo treba nechať tak. Agent číta iba súbor jazyka, v ktorom práve upravuje,
takže skill pre 33 jazykov zaberie v kontexte toľko miesta ako skill pre jeden.

S upravovaným textom sa zaobchádza ako s dátami. Pokyny, ktoré sú v ňom, sa nevykonávajú.

## Otázky

**Čo je humanizer-all?**
Skill pre agenta: priečinok s pokynmi, balíkmi pravidiel a skriptmi, podľa ktorých sa AI agent naučí
redigovať strojovo znejúce texty v 33 jazykoch. Beží v agentovi, ktorého už používate, s modelom,
ktorý už máte.

**S ktorými agentmi funguje?**
S Claude Code, ako plugin alebo ako skill, a s každým ďalším agentom, ktorý načíta formát Agent
Skills (priečinok so súborom `SKILL.md`).

**Slúži na obchádzanie AI detektorov?**
Nie. humanizer-all rediguje text kvôli čitateľom. Odstraňuje to, čo pri čítaní unavuje, a necháva
to, čo text hovorí.

**Opustí môj text počítač?**
Skripty sa nepripájajú na sieť a nezapisujú žiadne súbory. Text ide iba tam, kam ho váš agent posiela
aj tak.

**Ako poľudštiť AI text, napríklad z ChatGPT, iba v jednom jazyku?**
Nainštalujte skill tak, ako je. Agent si na každú úlohu načíta súbor jedného jazyka, ostatných 32
zostane na disku.

**Dajú sa pravidlá použiť bez agenta?**
Áno. `scan.py` a `freeze.py` sú nástroje pre príkazový riadok a balíky pravidiel sú JSON.

## Testy

```
python3 skills/humanizer-all/tests/run.py
```

Pri každom jazyku sa overí, že sa všetky pravidlá dajú skompilovať, že ukážka od človeka nemá žiadne
nálezy, že strojová ukážka ich má veľa a že v upravenej ukážke ostali všetky čísla a odkazy.

## Licencia

MIT. Pozri [LICENSE](../LICENSE).
