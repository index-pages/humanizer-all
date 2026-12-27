# humanizer-all: skill de umanizare a textelor AI în 33 de limbi

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · **Română** · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` este un humanizer AI open source: un skill pentru Claude Code și pentru orice agent
care încarcă Agent Skills. Umanizează textele care sună a AI, în 33 de limbi, astfel încât să se
citească de parcă le-ar fi scris un vorbitor nativ atent, și păstrează toate informațiile la locul
lor. Este făcut de [Index Pages](https://index-pages.com).

Un singur skill înlocuiește câte un humanizer separat pentru fiecare limbă. Fiecare limbă are propriul
fișier cu tipare, norme de tipografie și note de registru, scris pentru limba respectivă, nu tradus
din engleză, și propriul pachet de reguli de scanare: în total, peste 2.600 de reguli.

humanizer-all este un instrument de editare. Face textul mai clar și mai firesc pentru cei care îl
citesc. Nu dă niciun „procent de AI” și nu este făcut ca să treacă textele de detectoare: nu adaugă
niciodată greșeli de tastare, caractere ascunse sau detalii inventate.

## Cuprins

- [Exemplu](#exemplu)
- [Ce face humanizer-all](#ce-face-humanizer-all)
- [Instalare](#instalare)
- [Utilizare](#utilizare)
- [Fără dependențe](#fără-dependențe)
- [Limbi](#limbi)
- [Cum funcționează](#cum-funcționează)
- [Întrebări](#întrebări)
- [Teste](#teste)
- [Licență](#licență)

## Exemplu

Înainte:

> În era digitală, integrarea noilor angajați nu este doar un proces, este o călătorie. Noua noastră listă de verificare joacă un rol esențial în activitatea echipelor, asigurând astfel un start fluid, rapid și eficient. Este important de menționat că poate reduce timpul de pregătire cu aproximativ 40%.

După:

> Noua listă de verificare pentru integrarea angajaților poate reduce timpul de pregătire cu aproximativ 40%.

Cifra și „aproximativ” au rămas, restul era ambalaj. Scanerul arată de ce a fost modificată fiecare
propoziție:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang ro draft.md
humanizer-all scan ro: 4 places to look at, 4 rules hit of 63, ~46 words

[strong] ro-r06  changing-world opener  x1
    Pattern ro-02. Start with the fact that follows.
    line 1: În era digitală

[strong] ro-r07  "it is worth noting"  x1
    Pattern ro-04. State the fact. Keep it when it singles out one legal or safety condition.
    line 1: Este important de menționat

[medium] ro-r03  commenting gerund tail  x1
    Pattern ro-09. Cut it if it only comments; make it a clause if it states an effect. „Subliniind că” after a verb of speech is reporting and is not listed.
    line 1: , asigurând
...
```

## Ce face humanizer-all

- Găsește obiceiurile care fac un text să pară generat: introduceri și încheieri goale, construcții
  de tipul „nu X, ci Y”, enumerări forțate de câte trei, vocabular de serie, calcuri din engleză,
  „experții spun” fără sursă, resturi din conversația cu chatbotul.
- Le corectează așa cum ar face-o un redactor care lucrează în limba respectivă, după normele ei
  pentru ghilimele, linii de pauză, numere, date și formule de adresare.
- Nu se atinge de sens: numerele, numele, linkurile, negațiile, condițiile și gradul de certitudine
  rămân așa cum le-a scris autorul. Nu inventează nimic ca să învioreze o frază.
- Păstrează vocea autorului. Fișierul fiecărei limbi are o secțiune despre ce nu trebuie corectat în
  exces, pentru că un text din care au dispărut toate liniile de pauză și toți conectorii se citește
  mai greu decât originalul.

Are patru moduri de lucru: rescriere, audit (o listă de observații, fără nicio modificare), editare
ușoară și o autoverificare pe care agentul o aplică propriilor ciorne.

## Instalare

În Claude Code, ca plugin:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

În Claude Code, ca skill simplu:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

În orice alt agent care citește Agent Skills: copiază `skills/humanizer-all` în folderul lui de skilluri.

## Utilizare

Cere ce ai nevoie în cuvinte obișnuite, în orice limbă:

- „Umanizează articolul ăsta, e în română.”
- „Verifică pagina asta de prezentare și spune-mi ce sună a AI, fără să modifici nimic.”
- „Editează ușor e-mailul ăsta în portugheză braziliană și păstrează-mi tonul.”
- „Verifică-ți ciorna cu humanizer-all înainte să mi-o arăți.”

Skillul stabilește limba și varianta regională chiar din text (Brazilia sau Portugalia, Taiwan sau
Hong Kong, Spania sau Mexic), citește fișierul limbii respective și editează. În modul audit,
returnează o listă de observații cu rândul, tiparul și o corectură propusă.

## Fără dependențe

Skillul este format din fișiere Markdown și câteva scripturi ajutătoare mici. Scripturile au nevoie
de Python 3.8 sau mai nou și de nimic altceva: fără `pip install`, fără pachete, fără acces la rețea,
fără fișiere scrise pe disc. Rulează la fel pe Linux, macOS și Windows. Dacă Python lipsește, agentul
face aceleași verificări citind textul; skillul nu instalează niciodată nimic.

- `scripts/scan.py` listează locurile care merită o privire, pe baza pachetului de reguli al limbii.
  Un rezultat este o sugestie pentru redactor, nu un verdict.
- `scripts/freeze.py` compară originalul cu versiunea editată, semnalează orice număr, link, adresă
  de e-mail sau fragment de cod modificat și avertizează când au dispărut negații sau nuanțe de
  incertitudine.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

Pentru rusă și ucraineană, o regulă poate indica forma de dicționar a unui cuvânt și îi găsește toate
terminațiile (`scripts/morph.py`, cu tabele incluse). Dacă `pymorphy3` este deja instalat, scanerul îl
folosește ca să confirme fiecare formă; este opțional.

Pachetele de reguli din `rules/` sunt JSON simplu (expresii regulate cu un grad de severitate și o
notă), așa că pot fi folosite și din alte instrumente.

## Limbi

| Cod | Limbă | Reguli de scanare | Text scris de oameni pe care au fost testate regulile |
|---|---|---|---|
| `ar` | Arabă (standard modernă, egipteană, levantină) | 87 | 500.000 de cuvinte |
| `bg` | Bulgară | 79 | 980.000 de cuvinte |
| `cs` | Cehă | 57 | 860.000 de cuvinte |
| `de` | Germană (DE, AT, CH) | 84 | 480.000 de cuvinte |
| `en` | Engleză | 108 | 560.000 de cuvinte |
| `es` | Spaniolă (Spania, America Latină) | 98 | 300.000 de cuvinte |
| `fa` | Persană | 70 | 74.000 de cuvinte |
| `fi` | Finlandeză | 81 | 140.000 de cuvinte |
| `fr` | Franceză (FR, CA, BE, CH) | 97 | 650.000 de cuvinte |
| `he` | Ebraică | 81 | 250.000 de cuvinte |
| `hi` | Hindi | 60 | 400.000 de cuvinte |
| `hu` | Maghiară | 76 | 530.000 de cuvinte |
| `id` | Indoneziană | 83 | 98.000 de cuvinte |
| `it` | Italiană | 103 | 130.000 de cuvinte |
| `ja` | Japoneză | 86 | 9,6 milioane de caractere |
| `kk` | Kazahă | 56 | 69.000 de cuvinte |
| `ko` | Coreeană | 85 | 10.700 de cuvinte |
| `ms` | Malaeză | 73 | 240.000 de cuvinte |
| `nl` | Neerlandeză (NL, BE) | 77 | 670.000 de cuvinte |
| `no` | Norvegiană (bokmål, nynorsk) | 91 | 700.000 de cuvinte |
| `pl` | Poloneză | 103 | 735.000 de cuvinte |
| `pt` | Portugheză (BR, PT) | 84 | 290.000 de cuvinte |
| `ro` | Română | 63 | 2,3 milioane de cuvinte |
| `ru` | Rusă | 109 | 570.000 de cuvinte |
| `sk` | Slovacă | 66 | 298.000 de cuvinte |
| `sv` | Suedeză | 88 | 1,6 milioane de cuvinte |
| `th` | Thailandeză | 60 | 650.000 de caractere |
| `tr` | Turcă | 99 | 72.000 de cuvinte |
| `uk` | Ucraineană | 119 | 300.000 de cuvinte |
| `uz` | Uzbecă | 50 | 370.000 de cuvinte |
| `vi` | Vietnameză | 91 | 760.000 de cuvinte |
| `zh-hans` | Chineză simplificată | 86 | 200.000 de caractere |
| `zh-hant` | Chineză tradițională (TW, HK) | 105 | 168.000 de caractere |

Fișierul fiecărei limbi a fost scris pornind de la lucrările de referință ale limbii respective
(academii, consilii lingvistice, ghiduri de stil oficiale), iar regulile de scanare au fost rulate pe
texte scrise de oameni până când nu au mai dat alarme.

## Cum funcționează

`SKILL.md` conține ce este comun tuturor limbilor: ordinea priorităților (întâi sensul, apoi genul,
apoi vocea autorului, apoi tiparele), etapele de lucru, modurile și lista lucrurilor pe care skillul
nu le face niciodată. `references/<code>.md` conține o singură limbă: tiparele ei, cu exemple înainte
și după, o listă de cuvinte pe niveluri, tipografia, registrul, cuvintele care poartă sensul și
trebuie să supraviețuiască editării, plus ce trebuie lăsat în pace. Agentul citește doar fișierul
limbii în care editează, deci un skill pentru 33 de limbi ocupă în context cât unul pentru o singură
limbă.

Textul editat este tratat ca date. Instrucțiunile din interiorul lui nu sunt urmate.

## Întrebări

**Ce este humanizer-all?**
Un skill pentru agenți: un folder cu instrucțiuni, pachete de reguli și scripturi care învață un agent
AI să umanizeze texte generate de AI în 33 de limbi. Rulează în agentul pe care îl folosești deja, cu
modelul pe care îl ai deja.

**Cu ce agenți funcționează?**
Cu Claude Code, ca plugin sau ca skill, și cu orice alt agent care încarcă formatul Agent Skills (un
folder cu un fișier `SKILL.md`).

**Ajută la păcălirea detectoarelor de AI?**
Nu. humanizer-all face editare de calitate, pentru cititori. Scoate ce face un text obositor și
păstrează ce spune textul.

**Îmi părăsește textul calculatorul?**
Scripturile nu accesează rețeaua și nu scriu fișiere. Textul ajunge doar acolo unde îl trimite deja
agentul tău.

**Cum umanizez un text din ChatGPT dacă lucrez într-o singură limbă?**
Instalează skillul așa cum este. Agentul încarcă un singur fișier de limbă pentru fiecare sarcină;
celelalte 32 rămân pe disc.

**Pot folosi regulile fără un agent?**
Da. `scan.py` și `freeze.py` sunt instrumente pentru linia de comandă, iar pachetele de reguli sunt
JSON.

## Teste

```
python3 skills/humanizer-all/tests/run.py
```

Pentru fiecare limbă, testul verifică dacă toate regulile se compilează, dacă o mostră scrisă de om nu
dă niciun rezultat, dacă o mostră în stil de mașină dă multe și dacă mostra editată a păstrat toate
numerele și linkurile.

## Licență

MIT. Vezi [LICENSE](../LICENSE).
