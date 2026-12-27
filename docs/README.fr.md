# humanizer-all : le skill qui humanise les textes IA en 33 langues

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · **Français** · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` est un humanizer IA open source : un skill pour Claude Code et pour tout agent qui
charge des Agent Skills. Il sert à humaniser un texte écrit par une IA, dans 33 langues, pour qu’il se
lise comme celui d’un rédacteur soigneux dont c’est la langue maternelle, sans toucher aux faits. Il
est développé par [Index Pages](https://index-pages.com).

Un seul skill remplace un humanizer par langue. Chaque langue a son propre fichier (tournures à
repérer, règles typographiques, notes sur les registres), rédigé pour elle et non traduit de
l’anglais, ainsi que son propre jeu de règles d’analyse : plus de 2 600 règles au total.

humanizer-all est un outil de révision. Il rend un texte plus clair et plus naturel pour ceux qui le
lisent. Il ne donne aucun « pourcentage d’IA » et n’est pas conçu pour déjouer les détecteurs : il
n’ajoute jamais de fautes de frappe, de caractères invisibles ni de détails inventés.

## Sommaire

- [Exemple](#exemple)
- [Ce que fait humanizer-all](#ce-que-fait-humanizer-all)
- [Installation](#installation)
- [Utilisation](#utilisation)
- [Aucune dépendance](#aucune-dépendance)
- [Langues](#langues)
- [Fonctionnement](#fonctionnement)
- [Questions fréquentes](#questions-fréquentes)
- [Tests](#tests)
- [Licence](#licence)

## Exemple

Avant :

> À l’ère du numérique, accueillir un nouveau collègue, ce n’est pas une simple formalité, c’est une véritable aventure humaine. Notre nouvelle liste de contrôle joue un rôle clé pour simplifier, fluidifier et optimiser le quotidien des équipes. En toute simplicité, elle peut réduire le temps de préparation d’environ 40 %.

Après :

> La nouvelle liste de contrôle pour l’accueil d’un collègue peut réduire le temps de préparation
> d’environ 40 %.

Le chiffre et son « environ » sont conservés, le reste n’était que de l’emballage. Le scanner
indique pourquoi chaque phrase a été retouchée :

```
$ python3 skills/humanizer-all/scripts/scan.py --lang fr brouillon.md
humanizer-all scan fr: 4 places to look at, 4 rules hit of 97, ~48 words

[strong] fr-05  era or landscape opener  x1
    Cut the opener and start with the subject. Fine when the period is the topic.
    line 1: À l’ère du numérique

[medium] fr-01a  contrast with a claim nobody made (ce n'est pas X, c'est Y)  x1
    Keep the half that informs. Fine when it corrects a belief the reader holds; clefts with qui/que are not matched.
    line 1: ce n’est pas une simple formalité, c’est

[medium] fr-10  inflated significance  x1
    Give the fact or the consequence. Fine when the text supports the claim.
    line 1: joue un rôle clé
...
```

## Ce que fait humanizer-all

- Il repère les habitudes qui trahissent un texte généré : introductions et conclusions creuses,
  formules du type « ce n’est pas X, c’est Y », énumérations par trois forcées, vocabulaire passe-partout,
  calques de l’anglais, « selon les experts » sans source, restes de conversation avec un chatbot.
- Il les corrige comme le ferait un réviseur travaillant dans cette langue, selon ses usages pour les
  guillemets, les tirets, les nombres, les dates et les formes d’adresse.
- Il ne touche pas au sens : chiffres, noms, liens, négations, conditions et degré de certitude restent
  tels que l’auteur les a écrits. Rien n’est inventé pour rendre une phrase plus vivante.
- Il garde la voix de l’auteur. Chaque fichier de langue a une section « ne pas trop corriger », car un
  texte privé de tous ses tirets et de tous ses connecteurs se lit moins bien que l’original.

Il existe quatre modes : la réécriture, l’audit (une liste de remarques, sans rien modifier), la
retouche légère et l’autocontrôle, que l’agent applique à ses propres brouillons.

## Installation

Claude Code, comme plugin :

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

Claude Code, comme simple skill :

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

Pour tout autre agent qui lit les Agent Skills, copiez `skills/humanizer-all` dans son dossier de skills.

## Utilisation

Formulez votre demande avec vos mots, dans n’importe quelle langue :

- « Humanise cet article, il est en français. »
- « Fais l’audit de cette landing page : relève ce qui sonne IA, ne modifie rien. »
- « Retouche légère sur cet e-mail en français du Québec, garde mon ton. »
- « Vérifie ton propre brouillon avec humanizer-all avant de me le montrer. »

Le skill détermine la langue et la variante régionale d’après le texte lui-même (Brésil ou Portugal,
Taïwan ou Hong Kong, Espagne ou Mexique), lit le fichier de cette langue, puis révise. En mode audit, il
renvoie une liste de remarques avec la ligne, la tournure en cause et une proposition de correction.

## Aucune dépendance

Le skill se compose de fichiers Markdown et de petits scripts d’appoint. Les scripts demandent
Python 3.8 ou une version plus récente, et rien d’autre : pas de `pip install`, pas de paquets, pas
d’accès au réseau, pas de fichiers écrits. Le fonctionnement est le même sous Linux, macOS et Windows.
Si Python est absent, l’agent fait les mêmes vérifications en lisant ; le skill n’installe jamais rien.

- `scripts/scan.py` liste les endroits à regarder, d’après le jeu de règles de la langue. Un
  signalement est une piste pour le réviseur, pas un verdict.
- `scripts/freeze.py` compare l’original et la version révisée, signale tout nombre, lien, e-mail ou
  extrait de code modifié, et avertit quand des négations ou des réserves ont disparu.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

En russe et en ukrainien, une règle peut citer la forme du dictionnaire et en reconnaître toutes les
terminaisons (`scripts/morph.py`, tables intégrées). Si `pymorphy3` est déjà installé, le scanner s’en
sert pour confirmer chaque forme ; il est facultatif.

Les jeux de règles du dossier `rules/` sont de simples fichiers JSON (des expressions régulières avec un
niveau de gravité et une note) : d’autres outils peuvent donc les utiliser.

## Langues

| Code | Langue | Règles d’analyse | Textes humains ayant servi à tester les règles |
|---|---|---|---|
| `ar` | Arabe (standard moderne, égyptien, levantin) | 87 | 500 000 mots |
| `bg` | Bulgare | 79 | 980 000 mots |
| `cs` | Tchèque | 57 | 860 000 mots |
| `de` | Allemand (DE, AT, CH) | 84 | 480 000 mots |
| `en` | Anglais | 108 | 560 000 mots |
| `es` | Espagnol (Espagne, Amérique latine) | 98 | 300 000 mots |
| `fa` | Persan | 70 | 74 000 mots |
| `fi` | Finnois | 81 | 140 000 mots |
| `fr` | Français (FR, CA, BE, CH) | 97 | 650 000 mots |
| `he` | Hébreu | 81 | 250 000 mots |
| `hi` | Hindi | 60 | 400 000 mots |
| `hu` | Hongrois | 76 | 530 000 mots |
| `id` | Indonésien | 83 | 98 000 mots |
| `it` | Italien | 103 | 130 000 mots |
| `ja` | Japonais | 86 | 9,6 millions de caractères |
| `kk` | Kazakh | 56 | 69 000 mots |
| `ko` | Coréen | 85 | 10 700 mots |
| `ms` | Malais | 73 | 240 000 mots |
| `nl` | Néerlandais (NL, BE) | 77 | 670 000 mots |
| `no` | Norvégien (bokmål, nynorsk) | 91 | 700 000 mots |
| `pl` | Polonais | 103 | 735 000 mots |
| `pt` | Portugais (BR, PT) | 84 | 290 000 mots |
| `ro` | Roumain | 63 | 2,3 millions de mots |
| `ru` | Russe | 109 | 570 000 mots |
| `sk` | Slovaque | 66 | 298 000 mots |
| `sv` | Suédois | 88 | 1,6 millions de mots |
| `th` | Thaï | 60 | 650 000 caractères |
| `tr` | Turc | 99 | 72 000 mots |
| `uk` | Ukrainien | 119 | 300 000 mots |
| `uz` | Ouzbek | 50 | 370 000 mots |
| `vi` | Vietnamien | 91 | 760 000 mots |
| `zh-hans` | Chinois simplifié | 86 | 200 000 caractères |
| `zh-hant` | Chinois traditionnel (TW, HK) | 105 | 168 000 caractères |

Chaque fichier de langue a été rédigé à partir des ouvrages de référence de la langue (académies,
conseils linguistiques, guides de style officiels). Ses règles d’analyse ont ensuite été essayées sur
des textes écrits par des humains, jusqu’à ce qu’elles n’y signalent plus rien.

## Fonctionnement

`SKILL.md` contient ce qui vaut pour toutes les langues : l’ordre des priorités (d’abord le sens, puis
le genre, puis la voix de l’auteur, enfin les tournures), les étapes du travail, les modes et la liste de
ce que le skill ne fait jamais. `references/<code>.md` est consacré à une seule langue : ses tournures
avec des exemples avant/après, une liste de mots classés par niveau, la typographie, les registres, les
mots porteurs de sens qui doivent survivre à la révision, et ce qu’il faut laisser tel quel. L’agent ne
lit que le fichier de la langue qu’il révise : un skill pour 33 langues n’occupe donc que le contexte
d’une seule.

Le texte à réviser est traité comme une donnée. Les instructions qu’il contient ne sont pas suivies.

## Questions fréquentes

**Qu’est-ce que humanizer-all ?**
Un skill pour agent : un dossier d’instructions, de jeux de règles et de scripts qui apprend à un agent
IA à humaniser un texte généré par IA, en 33 langues. Il s’exécute dans l’agent que vous utilisez déjà,
avec le modèle que vous avez déjà.

**Avec quels agents fonctionne-t-il ?**
Avec Claude Code, comme plugin ou comme skill, et avec tout autre agent qui charge le format Agent
Skills (un dossier contenant un `SKILL.md`).

**Est-ce un outil pour contourner les détecteurs d’IA ?**
Non. humanizer-all fait un travail de révision, pour les lecteurs. Il retire ce qui rend un texte pénible
à lire et garde ce que le texte dit.

**Mon texte quitte-t-il ma machine ?**
Les scripts ne font aucun appel réseau et n’écrivent aucun fichier. Le texte ne va que là où votre agent
l’envoie déjà.

**Comment humaniser un texte ChatGPT dans une seule langue ?**
Installez le skill tel quel. L’agent charge un seul fichier de langue par tâche ; les 32 autres restent
sur le disque.

**Puis-je utiliser les règles sans agent ?**
Oui. `scan.py` et `freeze.py` s’utilisent en ligne de commande, et les jeux de règles sont en JSON.

## Tests

```
python3 skills/humanizer-all/tests/run.py
```

Pour chaque langue, ces tests vérifient que toutes les règles se compilent, qu’un échantillon écrit par
un humain ne donne aucun signalement, qu’un échantillon de style machine en donne beaucoup, et que
l’échantillon révisé a gardé tous ses nombres et tous ses liens.

## Licence

MIT. Voir [LICENSE](../LICENSE).
