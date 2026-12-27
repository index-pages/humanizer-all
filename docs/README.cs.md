# humanizer-all: skill pro humanizaci AI textů ve 33 jazycích

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · **Čeština** · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` je open-source skill pro Claude Code a každého agenta, který umí načíst Agent Skills.
Funguje jako AI humanizer: upraví text, ze kterého je cítit umělá inteligence, tak, jak by ho napsal
pečlivý rodilý mluvčí. Zvládá 33 jazyků a všechna fakta nechává na místě. Stojí za ním
[Index Pages](https://index-pages.com).

Jeden skill nahradí samostatný humanizer pro každý jazyk. Každý jazyk má vlastní soubor se vzory,
typografickými pravidly a poznámkami ke stylu, napsaný přímo pro něj, ne přeložený z angličtiny. K tomu
má vlastní sadu pravidel pro skener; dohromady je jich přes 2 600.

humanizer-all je nástroj na redakční úpravy. Text je po nich srozumitelnější a přirozenější pro lidi,
kteří ho čtou. Neukazuje žádné „procento AI“ a není určený k tomu, aby text prošel detektory: nikdy
nepřidává překlepy, skryté znaky ani vymyšlené podrobnosti.

## Obsah

- [Ukázka](#ukázka)
- [Co humanizer-all dělá](#co-humanizer-all-dělá)
- [Instalace](#instalace)
- [Použití](#použití)
- [Žádné závislosti](#žádné-závislosti)
- [Jazyky](#jazyky)
- [Jak to funguje](#jak-to-funguje)
- [Otázky](#otázky)
- [Testy](#testy)
- [Licence](#licence)

## Ukázka

Před úpravou:

> V dnešní uspěchané době není zaškolení jen proces, je to cesta. Náš nový kontrolní seznam hraje klíčovou
> roli v efektivitě týmu a posune jeho práci na další úroveň. Je důležité poznamenat, že dokáže zkrátit
> zaškolení zhruba o 40 %.

Po úpravě:

> Nový kontrolní seznam dokáže zkrátit zaškolení zhruba o 40 %.

Číslo i slovo „zhruba“ zůstaly, zbytek byl jen obal. Skener ukáže, proč se na kterou větu sáhlo:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang cs draft.md
humanizer-all scan cs: 4 places to look at, 4 rules hit of 57, ~37 words

[strong] cs-r07  changing-world opener  x1
    Pattern cs-02. Start with the fact that follows.
    line 1: V dnešní uspěchané době

[strong] cs-r08  "it is worth noting"  x1
    Pattern cs-03. State the fact; keep it for one legal or safety condition.
    line 1: Je důležité poznamenat

[strong] cs-r24  stock marketing phrase  x1
    Say what the thing does.
    line 1: posune jeho práci na další úroveň
...
```

## Co humanizer-all dělá

- Najde zvyky, podle kterých text působí jako vygenerovaný: prázdné úvody a závěry, konstrukce „ne X,
  ale Y“, vynucené trojice, otřepaná slova, kalky z angličtiny, „odborníky“ bez uvedení zdroje a zbytky
  konverzace s chatbotem.
- Opraví je tak, jak by to udělal redaktor v daném jazyce, a drží se přitom jeho pravidel pro uvozovky,
  pomlčky, čísla, data a oslovení.
- Význam nechává beze změny: čísla, jména, odkazy, zápory, podmínky i míra jistoty zůstanou tak, jak je
  autor napsal. Nic si nevymýšlí, aby věta zněla živěji.
- Zachová autorův hlas. V souboru každého jazyka je oddíl o tom, co už neopravovat, protože text zbavený
  všech pomlček a spojek se čte hůř než originál.

Má čtyři režimy: přepis, audit (seznam nálezů, v textu se nic nemění), lehkou úpravu a sebekontrolu,
kterou agent pouští na vlastní koncepty.

## Instalace

Claude Code, jako plugin:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

Claude Code, jako samostatný skill:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

Jiný agent, který čte Agent Skills: zkopírujte `skills/humanizer-all` do jeho složky se skilly.

## Použití

Napište agentovi běžnou větou, co potřebujete, v jakémkoli jazyce:

- „Polidšti tenhle článek, je v polštině.“
- „Projdi tuhle landing page a vypiš, kde je poznat AI. Nic neměň.“
- „Lehce uprav tenhle e-mail v brazilské portugalštině a zachovej můj tón.“
- „Než mi svůj koncept ukážeš, zkontroluj ho pomocí humanizer-all.“

Jazyk a jeho regionální variantu skill pozná přímo z textu (Brazílie, nebo Portugalsko, Tchaj-wan, nebo
Hongkong, Španělsko, nebo Mexiko), přečte si soubor pro daný jazyk a pustí se do úprav. V režimu auditu
vrátí seznam nálezů s řádkem, vzorem a návrhem opravy.

## Žádné závislosti

Skill tvoří soubory Markdown a několik malých pomocných skriptů. Skripty potřebují Python 3.8 nebo novější
a nic dalšího: žádný `pip install`, žádné balíčky, žádný přístup k síti, žádné zapisování souborů. Na
Linuxu, macOS i Windows běží stejně. Když Python chybí, agent provede tytéž kontroly čtením; skill nikdy
nic neinstaluje.

- `scripts/scan.py` vypíše místa, která stojí za pozornost, podle sady pravidel daného jazyka. Nález je
  podnět pro redaktora, ne verdikt.
- `scripts/freeze.py` porovná originál s upravenou verzí a nahlásí každé číslo, odkaz, e-mail nebo úsek
  kódu, který se změnil. Upozorní také na zápory a zmírňující slova, která se ztratila.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

U ruštiny a ukrajinštiny může pravidlo uvést slovníkový tvar a zachytit všechny jeho koncovky
(`scripts/morph.py`, vestavěné tabulky). Pokud už máte nainstalovaný `pymorphy3`, skener si jím každý tvar
ověří; je to volitelné.

Sady pravidel v `rules/` jsou obyčejný JSON (regulární výrazy se závažností a poznámkou), takže je můžete
použít i v jiných nástrojích.

## Jazyky

| Kód | Jazyk | Pravidla skeneru | Lidské texty, na kterých se pravidla testovala |
|---|---|---|---|
| `ar` | arabština (spisovná, egyptská, levantská) | 87 | 500 000 slov |
| `bg` | bulharština | 79 | 980 000 slov |
| `cs` | čeština | 57 | 860 000 slov |
| `de` | němčina (DE, AT, CH) | 84 | 480 000 slov |
| `en` | angličtina | 108 | 560 000 slov |
| `es` | španělština (Španělsko, Latinská Amerika) | 98 | 300 000 slov |
| `fa` | perština | 70 | 74 000 slov |
| `fi` | finština | 81 | 140 000 slov |
| `fr` | francouzština (FR, CA, BE, CH) | 97 | 650 000 slov |
| `he` | hebrejština | 81 | 250 000 slov |
| `hi` | hindština | 60 | 400 000 slov |
| `hu` | maďarština | 76 | 530 000 slov |
| `id` | indonéština | 83 | 98 000 slov |
| `it` | italština | 103 | 130 000 slov |
| `ja` | japonština | 86 | 9,6 milionu znaků |
| `kk` | kazaština | 56 | 69 000 slov |
| `ko` | korejština | 85 | 10 700 slov |
| `ms` | malajština | 73 | 240 000 slov |
| `nl` | nizozemština (NL, BE) | 77 | 670 000 slov |
| `no` | norština (bokmål, nynorsk) | 91 | 700 000 slov |
| `pl` | polština | 103 | 735 000 slov |
| `pt` | portugalština (BR, PT) | 84 | 290 000 slov |
| `ro` | rumunština | 63 | 2,3 milionu slov |
| `ru` | ruština | 109 | 570 000 slov |
| `sk` | slovenština | 66 | 298 000 slov |
| `sv` | švédština | 88 | 1,6 milionu slov |
| `th` | thajština | 60 | 650 000 znaků |
| `tr` | turečtina | 99 | 72 000 slov |
| `uk` | ukrajinština | 119 | 300 000 slov |
| `uz` | uzbečtina | 50 | 370 000 slov |
| `vi` | vietnamština | 91 | 760 000 slov |
| `zh-hans` | čínština, zjednodušená | 86 | 200 000 znaků |
| `zh-hant` | čínština, tradiční (TW, HK) | 105 | 168 000 znaků |

Soubor každého jazyka vychází z jeho vlastních příruček (jazykové akademie a rady, oficiální stylistické
příručky). Pravidla skeneru se pouštěla na texty napsané lidmi tak dlouho, dokud na nich nezůstala potichu.

## Jak to funguje

`SKILL.md` obsahuje to, co je pro všechny jazyky společné: pořadí priorit (nejdřív význam, pak žánr, pak
autorův hlas a nakonec vzory), pracovní postup, režimy a seznam věcí, které skill nikdy nedělá.
`references/<code>.md` patří jednomu jazyku: najdete tam jeho vzory s ukázkami před úpravou a po ní,
odstupňovaný seznam slov, typografii, styl, slova, která nesou význam a musí úpravu přežít, a také to, co
nechat být. Agent čte jen soubor jazyka, ve kterém právě upravuje, takže skill pro 33 jazyků zabere
v kontextu tolik místa jako skill pro jeden.

Upravovaný text se bere jako data. Pokyny, které v něm jsou, agent neplní.

## Otázky

**Co je humanizer-all?**
Skill pro agenty: složka s pokyny, sadami pravidel a skripty, která AI agenta naučí upravovat strojově
znějící texty ve 33 jazycích. Běží v agentovi, kterého už používáte, a s modelem, který už máte.

**Se kterými agenty funguje?**
S Claude Code, jako plugin nebo jako skill, a s každým dalším agentem, který načítá formát Agent Skills
(složku se souborem `SKILL.md`).

**Slouží k obcházení AI detektorů?**
Ne. humanizer-all dělá redakční úpravy pro čtenáře. Odstraní to, co při čtení unavuje, a zachová to, co
text říká.

**Odchází můj text z počítače?**
Skripty nic neposílají po síti a nezapisují žádné soubory. Text jde jen tam, kam ho váš agent posílá už
teď.

**Jak polidštit text z ChatGPT jen v jednom jazyce?**
Nainstalujte skill tak, jak je. Agent si pro každý úkol načte soubor jednoho jazyka, ostatních 32 zůstane
na disku.

**Dají se pravidla použít bez agenta?**
Ano. `scan.py` a `freeze.py` jsou nástroje pro příkazovou řádku a sady pravidel jsou ve formátu JSON.

## Testy

```
python3 skills/humanizer-all/tests/run.py
```

U každého jazyka se ověří, že se všechna pravidla zkompilují, že ukázka napsaná člověkem nemá žádný nález,
že jich ukázka ve strojovém stylu má hodně a že v upravené ukázce zůstala všechna čísla a odkazy.

## Licence

MIT. Viz [LICENSE](../LICENSE).
