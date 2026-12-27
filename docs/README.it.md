# humanizer-all: skill per umanizzare testi AI in 33 lingue

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · **Italiano** · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` è una skill open source per umanizzare i testi scritti dall'AI. Funziona con Claude
Code e con qualsiasi agente che carichi le Agent Skills. Corregge i testi che suonano artificiali in
33 lingue, in modo che si leggano come se li avesse scritti un madrelingua attento, e lascia ogni
fatto al suo posto. È realizzata da [Index Pages](https://index-pages.com).

Una sola skill sostituisce un humanizer diverso per ogni lingua. Ogni lingua ha un proprio file con
schemi ricorrenti, norme tipografiche e note sul registro, scritto per quella lingua e non tradotto
dall'inglese, e un proprio pacchetto di regole di scansione: in totale, più di 2.600 regole.

humanizer-all è uno strumento di revisione. Rende un testo più chiaro e più naturale per chi lo
legge. Non fornisce una "percentuale di AI" e non è fatta per far passare i testi ai detector: non
aggiunge mai refusi, caratteri nascosti o dettagli inventati.

## Indice

- [Esempio](#esempio)
- [Cosa fa humanizer-all](#cosa-fa-humanizer-all)
- [Installazione](#installazione)
- [Uso](#uso)
- [Nessuna dipendenza](#nessuna-dipendenza)
- [Lingue](#lingue)
- [Come funziona](#come-funziona)
- [Domande frequenti](#domande-frequenti)
- [Test](#test)
- [Licenza](#licenza)

## Esempio

Prima:

> Nel mondo di oggi, l'onboarding non è solo un processo, ma un vero e proprio viaggio. La nostra
> nuova checklist gioca un ruolo cruciale nell'aiutare i team a snellire, ottimizzare e potenziare il
> lavoro. È importante sottolineare che può ridurre i tempi di configurazione di circa il 40%.

Dopo:

> La nuova checklist per l'onboarding può ridurre i tempi di configurazione di circa il 40%.

Restano la cifra e il suo "circa"; il resto era confezione. Lo scanner mostra perché ogni frase è
stata toccata:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang it bozza.md
humanizer-all scan it: 4 places to look at, 4 rules hit of 103, ~47 words

[strong] it-r1  empty opening  x1
    Start from the first fact.
    line 1: Nel mondo di oggi

[strong] it-r10  announced importance  x1
    Say it directly.
    line 1: È importante sottolineare

[medium] it-v1-role  'gioca un ruolo cruciale' and variants  x1
    Say what the thing does.
    line 1: gioca un ruolo cruciale
...
```

## Cosa fa humanizer-all

- Trova le abitudini che fanno sembrare un testo generato: aperture e chiusure vuote, formule del
  tipo "non X ma Y", terne forzate, vocabolario di repertorio, calchi dall'inglese, "secondo gli
  esperti" senza fonte, residui di chat.
- Le corregge come farebbe un redattore di quella lingua, secondo le norme locali per virgolette,
  trattini, numeri, date e forme di cortesia.
- Non tocca il significato: numeri, nomi, link, negazioni, condizioni e grado di certezza restano
  come li ha scritti l'autore. Non inventa nulla per ravvivare una frase.
- Conserva la voce dell'autore. Il file di ogni lingua ha una sezione su cosa non correggere troppo,
  perché un testo senza più un trattino né un connettivo si legge peggio dell'originale.

Le modalità sono quattro: riscrittura, audit (un elenco di segnalazioni, senza modifiche), passata
leggera e autocontrollo, che l'agente esegue sulle proprie bozze.

## Installazione

Claude Code, come plugin:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

Claude Code, come semplice skill:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

Qualsiasi altro agente che legga le Agent Skills: copia `skills/humanizer-all` nella sua cartella
delle skill.

## Uso

Chiedi con parole tue, in qualsiasi lingua:

- "Umanizza questo articolo, è in polacco."
- "Fai l'audit di questa landing page e cerca i segni dell'AI, senza cambiare nulla."
- "Passata leggera su questa email in portoghese brasiliano, mantieni il mio tono."
- "Controlla la tua bozza con humanizer-all prima di mostrarmela."

La skill ricava dal testo la lingua e la varietà regionale (Brasile o Portogallo, Taiwan o Hong Kong,
Spagna o Messico), legge il file di quella lingua e corregge. In modalità audit restituisce un elenco
di segnalazioni con la riga, lo schema riconosciuto e una correzione proposta.

## Nessuna dipendenza

La skill è composta da file Markdown e da piccoli script di supporto. Gli script richiedono Python
3.8 o successivo e nient'altro: niente `pip install`, nessun pacchetto, nessun accesso alla rete,
nessun file scritto. Funziona allo stesso modo su Linux, macOS e Windows. Se Python manca, l'agente
fa gli stessi controlli leggendo il testo; la skill non installa mai nulla.

- `scripts/scan.py` elenca i punti da guardare, in base al pacchetto di regole della lingua. Una
  segnalazione è un suggerimento per chi rivede, non un verdetto.
- `scripts/freeze.py` confronta l'originale con la versione rivista, segnala ogni numero, link, email
  o frammento di codice cambiato e avvisa quando sono sparite negazioni o espressioni di cautela.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

Per il russo e l'ucraino una regola può indicare la forma da dizionario e riconoscerne tutte le
desinenze (`scripts/morph.py`, tabelle integrate). Se `pymorphy3` è già installato, lo scanner lo usa
per confermare ogni forma; è facoltativo.

I pacchetti di regole in `rules/` sono semplici file JSON (espressioni regolari con un livello di
gravità e una nota), quindi si possono usare anche da altri strumenti.

## Lingue

| Codice | Lingua | Regole di scansione | Testi umani su cui sono state provate le regole |
|---|---|---|---|
| `ar` | Arabo (standard moderno, egiziano, levantino) | 87 | 500.000 parole |
| `bg` | Bulgaro | 79 | 980.000 parole |
| `cs` | Ceco | 57 | 860.000 parole |
| `de` | Tedesco (DE, AT, CH) | 84 | 480.000 parole |
| `en` | Inglese | 108 | 560.000 parole |
| `es` | Spagnolo (Spagna, America Latina) | 98 | 300.000 parole |
| `fa` | Persiano | 70 | 74.000 parole |
| `fi` | Finlandese | 81 | 140.000 parole |
| `fr` | Francese (FR, CA, BE, CH) | 97 | 650.000 parole |
| `he` | Ebraico | 81 | 250.000 parole |
| `hi` | Hindi | 60 | 400.000 parole |
| `hu` | Ungherese | 76 | 530.000 parole |
| `id` | Indonesiano | 83 | 98.000 parole |
| `it` | Italiano | 103 | 130.000 parole |
| `ja` | Giapponese | 86 | 9,6 milioni di caratteri |
| `kk` | Kazako | 56 | 69.000 parole |
| `ko` | Coreano | 85 | 10.700 parole |
| `ms` | Malese | 73 | 240.000 parole |
| `nl` | Nederlandese (NL, BE) | 77 | 670.000 parole |
| `no` | Norvegese (bokmål, nynorsk) | 91 | 700.000 parole |
| `pl` | Polacco | 103 | 735.000 parole |
| `pt` | Portoghese (BR, PT) | 84 | 290.000 parole |
| `ro` | Romeno | 63 | 2,3 milioni di parole |
| `ru` | Russo | 109 | 570.000 parole |
| `sk` | Slovacco | 66 | 298.000 parole |
| `sv` | Svedese | 88 | 1,6 milioni di parole |
| `th` | Thailandese | 60 | 650.000 caratteri |
| `tr` | Turco | 99 | 72.000 parole |
| `uk` | Ucraino | 119 | 300.000 parole |
| `uz` | Uzbeco | 50 | 370.000 parole |
| `vi` | Vietnamita | 91 | 760.000 parole |
| `zh-hans` | Cinese semplificato | 86 | 200.000 caratteri |
| `zh-hant` | Cinese tradizionale (TW, HK) | 105 | 168.000 caratteri |

Il file di ogni lingua è stato scritto a partire dalle opere di riferimento di quella lingua
(accademie, consigli linguistici, guide di stile ufficiali). Le regole di scansione sono state provate
su testi scritti da persone finché non hanno smesso di dare segnalazioni.

## Come funziona

`SKILL.md` contiene ciò che vale per tutte le lingue: l'ordine delle priorità (prima il significato,
poi il genere, poi la voce dell'autore, poi gli schemi), il flusso di lavoro, le modalità e l'elenco
delle cose che la skill non fa mai. `references/<code>.md` contiene una sola lingua: gli schemi con
esempi prima e dopo, un elenco di parole diviso per livelli, la tipografia, il registro, le parole che
portano significato e devono sopravvivere alla revisione, e ciò che va lasciato com'è. L'agente legge
solo il file della lingua su cui lavora, quindi una skill per 33 lingue occupa il contesto di una.

Il testo da rivedere è trattato come un insieme di dati. Le istruzioni che contiene non vengono
eseguite.

## Domande frequenti

**Che cos'è humanizer-all?**
Una skill per agenti: una cartella di istruzioni, pacchetti di regole e script che insegna a un agente
AI a umanizzare i testi scritti con l'intelligenza artificiale, in 33 lingue. Gira dentro l'agente che
usi già, con il modello che hai già.

**Con quali agenti funziona?**
Con Claude Code, come plugin o come skill, e con qualsiasi altro agente che carichi il formato Agent
Skills (una cartella con un file `SKILL.md`).

**Serve ad aggirare gli AI detector?**
No. humanizer-all cura la qualità del testo per chi legge. Toglie ciò che rende faticosa la lettura e
conserva quello che il testo dice.

**Il mio testo esce dal mio computer?**
Gli script non accedono alla rete e non scrivono file. Il testo va solo dove il tuo agente lo invia
già.

**Come faccio a umanizzare un testo di ChatGPT in una sola lingua?**
Installa la skill così com'è. L'agente carica un solo file di lingua per ogni lavoro; gli altri 32
restano su disco.

**Posso usare le regole senza un agente?**
Sì. `scan.py` e `freeze.py` sono strumenti da riga di comando e i pacchetti di regole sono in JSON.

## Test

```
python3 skills/humanizer-all/tests/run.py
```

Per ogni lingua il test controlla che tutte le regole si compilino, che un campione scritto da una
persona non dia segnalazioni, che un campione in stile automatico ne dia molte e che il campione
rivisto abbia conservato ogni numero e ogni link.

## Licenza

MIT. Vedi [LICENSE](../LICENSE).
