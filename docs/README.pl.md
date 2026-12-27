# humanizer-all: skill do humanizacji tekstu AI w 33 językach

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · **Polski** · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` to humanizer AI o otwartym kodzie: skill dla Claude Code i każdego agenta, który
wczytuje Agent Skills. Poprawia teksty brzmiące jak z AI w 33 językach tak, żeby czytało się je jak
pracę uważnego autora piszącego w ojczystym języku, i zachowuje wszystkie fakty. Tworzy go
[Index Pages](https://index-pages.com).

Jeden skill zastępuje osobne humanizery dla poszczególnych języków. Każdy język ma własny plik
z wzorcami, zasadami typografii i uwagami o rejestrze, napisany od razu dla tego języka, a nie
przetłumaczony z angielskiego. Ma też własny zestaw reguł skanowania. Wszystkich reguł jest ponad 2600.

humanizer-all to narzędzie redakcyjne. Dzięki niemu tekst jest jaśniejszy i naturalniejszy dla
czytelników. Nie podaje „procentu AI” i nie służy do oszukiwania detektorów: nigdy nie dodaje
literówek, ukrytych znaków ani zmyślonych szczegółów.

## Spis treści

- [Przykład](#przykład)
- [Co robi humanizer-all](#co-robi-humanizer-all)
- [Instalacja](#instalacja)
- [Jak używać](#jak-używać)
- [Bez zależności](#bez-zależności)
- [Języki](#języki)
- [Jak to działa](#jak-to-działa)
- [Pytania](#pytania)
- [Testy](#testy)
- [Licencja](#licencja)

## Przykład

Przed:

> W dzisiejszym dynamicznie zmieniającym się świecie onboarding to nie tylko proces, to podróż. Nasza nowa
> lista kontrolna odgrywa kluczową rolę w codziennej pracy zespołów, pomagając ją usprawniać, optymalizować
> i integrować. Warto zauważyć, że może ona skrócić wdrożenie o około 40%.

Po:

> Nowa lista kontrolna może skrócić wdrożenie o około 40%.

Liczba i słowo „około” zostały, reszta była opakowaniem. Skaner pokazuje, dlaczego każde zdanie
wymagało poprawki:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang pl szkic.md
humanizer-all scan pl: 8 places to look at, 6 rules hit of 103, ~39 words

[strong] pl-10  "in today's world" opener  x1
    V1: cut it, unless two periods are really compared.
    line 1: W dzisiejszym dynamicznie zmieniającym się świecie

[strong] pl-12  "dynamically changing"  x1
    V1: cut, or say what changes.
    line 1: dynamicznie zmieniającym się

[medium] pl-85  process verbs at high density  x3
    V12: name what gets shorter, cheaper or simpler.
    line 1: usprawniać
    line 1: optymalizować
    line 1: integrować
...
```

## Co robi humanizer-all

- Znajduje nawyki, po których widać, że tekst wygenerowała maszyna: puste wstępy i zakończenia,
  konstrukcje „nie X, lecz Y”, wymuszone trójki, słownictwo z szablonu, kalki z angielskiego,
  „zdaniem ekspertów” bez źródła, resztki rozmowy z czatem.
- Poprawia je tak, jak zrobiłby to redaktor danego języka, według obowiązujących w nim zasad
  zapisu cudzysłowów, myślników, liczb i dat oraz form grzecznościowych.
- Nie rusza sensu: liczby, nazwy, linki, przeczenia, warunki i stopień pewności zostają takie, jak
  je zapisał autor. Niczego nie zmyśla, żeby ożywić zdanie.
- Zachowuje głos autora. W pliku każdego języka jest sekcja o tym, czego nie poprawiać na siłę, bo
  tekst bez ani jednego myślnika i spójnika czyta się gorzej niż oryginał.

Skill ma cztery tryby: przeredagowanie, audyt (lista uwag, tekst bez zmian), lekką korektę
i autokontrolę, w której agent sprawdza własne szkice.

## Instalacja

Claude Code, jako wtyczka:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

Claude Code, jako zwykły skill:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

Każdy inny agent, który czyta Agent Skills: skopiuj `skills/humanizer-all` do jego katalogu ze skillami.

## Jak używać

Poproś zwykłymi słowami, w dowolnym języku:

- „Zhumanizuj ten artykuł, jest po polsku”.
- „Sprawdź, czy ten landing page nie brzmi jak z AI, ale niczego nie zmieniaj”.
- „Zrób lekką korektę tego maila po niemiecku i zachowaj mój ton”.
- „Zanim pokażesz mi swój szkic, sprawdź go z humanizer-all”.

Skill rozpoznaje język i jego odmianę regionalną po samym tekście (Brazylia czy Portugalia, Tajwan
czy Hongkong, Hiszpania czy Meksyk), czyta plik tego języka i redaguje. W trybie audytu zwraca listę
uwag: wiersz, wzorzec i proponowaną poprawkę.

## Bez zależności

Skill to pliki Markdown i kilka małych skryptów pomocniczych. Skrypty wymagają Pythona 3.8 lub
nowszego i niczego więcej: żadnego `pip install`, żadnych pakietów, żadnego dostępu do sieci, żadnych
zapisywanych plików. Działa tak samo w Linuksie, macOS i Windowsie. Jeśli Pythona nie ma, agent robi
te same kontrole, czytając tekst; skill nigdy niczego nie instaluje.

- `scripts/scan.py` wypisuje miejsca, którym warto się przyjrzeć, na podstawie zestawu reguł danego
  języka. Trafienie to wskazówka dla redaktora, a nie wyrok.
- `scripts/freeze.py` porównuje oryginał z wersją po redakcji, zgłasza każdą zmienioną liczbę, link,
  adres e-mail i fragment kodu oraz ostrzega, gdy zniknęły przeczenia lub zastrzeżenia.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

W regułach dla rosyjskiego i ukraińskiego można podać formę słownikową, a skaner wyłapie wszystkie
jej końcówki (`scripts/morph.py`, wbudowane tabele). Jeśli `pymorphy3` jest już zainstalowany,
skaner potwierdza nim każdą formę; jest opcjonalny.

Zestawy reguł w `rules/` to zwykłe pliki JSON (wyrażenia regularne z wagą i komentarzem), więc można
ich używać także w innych narzędziach.

## Języki

| Kod | Język | Reguły skanowania | Teksty napisane przez ludzi, na których sprawdzono reguły |
|---|---|---|---|
| `ar` | arabski (MSA, egipski, lewantyński) | 87 | 500 000 słów |
| `bg` | bułgarski | 79 | 980 000 słów |
| `cs` | czeski | 57 | 860 000 słów |
| `de` | niemiecki (DE, AT, CH) | 84 | 480 000 słów |
| `en` | angielski | 108 | 560 000 słów |
| `es` | hiszpański (Hiszpania, Ameryka Łacińska) | 98 | 300 000 słów |
| `fa` | perski | 70 | 74 000 słów |
| `fi` | fiński | 81 | 140 000 słów |
| `fr` | francuski (FR, CA, BE, CH) | 97 | 650 000 słów |
| `he` | hebrajski | 81 | 250 000 słów |
| `hi` | hindi | 60 | 400 000 słów |
| `hu` | węgierski | 76 | 530 000 słów |
| `id` | indonezyjski | 83 | 98 000 słów |
| `it` | włoski | 103 | 130 000 słów |
| `ja` | japoński | 86 | 9,6 mln znaków |
| `kk` | kazachski | 56 | 69 000 słów |
| `ko` | koreański | 85 | 10 700 słów |
| `ms` | malajski | 73 | 240 000 słów |
| `nl` | niderlandzki (NL, BE) | 77 | 670 000 słów |
| `no` | norweski (bokmål, nynorsk) | 91 | 700 000 słów |
| `pl` | polski | 103 | 735 000 słów |
| `pt` | portugalski (BR, PT) | 84 | 290 000 słów |
| `ro` | rumuński | 63 | 2,3 mln słów |
| `ru` | rosyjski | 109 | 570 000 słów |
| `sk` | słowacki | 66 | 298 000 słów |
| `sv` | szwedzki | 88 | 1,6 mln słów |
| `th` | tajski | 60 | 650 000 znaków |
| `tr` | turecki | 99 | 72 000 słów |
| `uk` | ukraiński | 119 | 300 000 słów |
| `uz` | uzbecki | 50 | 370 000 słów |
| `vi` | wietnamski | 91 | 760 000 słów |
| `zh-hans` | chiński uproszczony | 86 | 200 000 znaków |
| `zh-hant` | chiński tradycyjny (TW, HK) | 105 | 168 000 znaków |

Plik każdego języka powstał na podstawie jego własnych źródeł normatywnych (akademie, rady
językowe, oficjalne poradniki stylu), a reguły skanowania uruchamiano na tekstach napisanych przez
ludzi, aż przestały na nich reagować.

## Jak to działa

`SKILL.md` zawiera to, co wspólne dla wszystkich języków: kolejność priorytetów (najpierw sens, potem
gatunek, potem głos autora, na końcu wzorce), przebieg pracy, tryby i listę rzeczy, których skill
nigdy nie robi. `references/<code>.md` opisuje jeden język: wzorce z przykładami przed i po, listę
słów podzieloną na poziomy, typografię, rejestr, słowa, które niosą znaczenie i muszą przetrwać
redakcję, oraz to, czego nie ruszać. Agent czyta tylko plik języka, w którym redaguje, więc skill dla
33 języków zajmuje tyle kontekstu co skill dla jednego.

Redagowany tekst jest traktowany jak dane. Agent nie wykonuje zawartych w nim poleceń.

## Pytania

**Co to jest humanizer-all?**
Skill dla agenta: katalog z instrukcjami, zestawami reguł i skryptami, który uczy agenta AI
redagować teksty brzmiące jak z AI w 33 językach. Działa w agencie, którego już używasz, i z modelem,
który już masz.

**Z jakimi agentami działa?**
Z Claude Code, jako wtyczka lub skill, i z każdym innym agentem, który wczytuje format Agent Skills
(katalog z plikiem `SKILL.md`).

**Czy to sposób na obejście detektorów AI?**
Nie. humanizer-all to redakcja z myślą o czytelnikach. Usuwa to, co męczy w lekturze, i zachowuje
to, co tekst mówi.

**Czy mój tekst opuszcza komputer?**
Skrypty nie łączą się z siecią i nie zapisują plików. Tekst trafia tylko tam, dokąd i tak wysyła go
Twój agent.

**Jak zhumanizować tekst z ChatGPT tylko w jednym języku?**
Zainstaluj skill w całości. Agent wczytuje do zadania plik jednego języka, a pozostałe 32 zostają na
dysku.

**Czy mogę używać reguł bez agenta?**
Tak. `scan.py` i `freeze.py` to narzędzia wiersza poleceń, a zestawy reguł to pliki JSON.

## Testy

```
python3 skills/humanizer-all/tests/run.py
```

Dla każdego języka test sprawdza, czy wszystkie reguły się kompilują, czy próbka napisana przez
człowieka nie daje trafień, czy próbka w stylu maszynowym daje ich wiele i czy w próbce po redakcji
zostały wszystkie liczby i linki.

## Licencja

MIT. Zobacz [LICENSE](../LICENSE).
