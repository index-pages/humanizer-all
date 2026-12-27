# humanizer-all: skill para humanizar texto de IA em 33 idiomas

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · **Português** · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` é um humanizador de texto de IA de código aberto: uma skill para o Claude Code e para
qualquer agente que carregue Agent Skills. Ela edita textos com cara de IA em 33 idiomas para que
soem como se um bom redator nativo os tivesse escrito, e mantém cada fato no lugar. É feita pela
[Index Pages](https://index-pages.com).

Uma única skill substitui um humanizador separado para cada idioma. Cada idioma tem o seu arquivo de
padrões, normas tipográficas e notas de registro, escrito para aquele idioma e não traduzido do
inglês, e o seu pacote de regras de varredura: são mais de 2.600 regras no total.

O humanizer-all é uma ferramenta de edição. Deixa o texto mais claro e mais natural para quem lê. Não
dá "porcentagem de IA" nem foi feito para passar textos por detectores: nunca acrescenta erros de
digitação, caracteres ocultos ou detalhes inventados.

## Sumário

- [Exemplo](#exemplo)
- [O que o humanizer-all faz](#o-que-o-humanizer-all-faz)
- [Instalação](#instalação)
- [Como usar](#como-usar)
- [Sem dependências](#sem-dependências)
- [Idiomas](#idiomas)
- [Como funciona](#como-funciona)
- [Perguntas frequentes](#perguntas-frequentes)
- [Testes](#testes)
- [Licença](#licença)

## Exemplo

Antes:

> Em um mundo cada vez mais dinâmico, o onboarding não é apenas um processo, é uma jornada. Nosso novo
> checklist desempenha um papel fundamental para agilizar, otimizar e potencializar a rotina das equipes.
> Vale ressaltar que ele pode reduzir o tempo de configuração em cerca de 40%.

Depois:

> O novo checklist de onboarding pode reduzir o tempo de configuração em cerca de 40%.

O número e o "cerca de" ficaram; o resto era embalagem. O scanner mostra por que cada frase foi
alterada:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang pt --variant br rascunho.md
humanizer-all scan pt: 4 places to look at, 4 rules hit of 84, ~46 words

[strong] pt-01  announcing formula  x1
    Cut the frame and keep the claim. Legal and academic text may keep one.
    line 1: Vale ressaltar

[strong] pt-02  opening that fits any subject  x1
    Start at the first concrete sentence. Fine in front of a dated comparison.
    line 1: Em um mundo cada vez mais

[medium] pt-04  not just X  x1
    One real contrast is fine. Cut it when nobody claimed X. The scan lists only the pairs with both halves.
    line 1: não é apenas um processo, é
...
```

## O que o humanizer-all faz

- Encontra os hábitos que fazem um texto parecer gerado: aberturas e fechos vazios, fórmulas do tipo
  "não é X, é Y", trios forçados, vocabulário de prateleira, decalques do inglês, "especialistas
  dizem" sem fonte, restos de conversa com o chatbot.
- Corrige esses hábitos como faria um editor daquele idioma, seguindo as normas locais de aspas,
  travessões, números, datas e formas de tratamento.
- Congela o sentido: números, nomes, links, negações, condições e o grau de certeza ficam como o
  autor escreveu. Nada é inventado para dar mais vida a uma frase.
- Preserva a voz do autor. Todo arquivo de idioma tem uma seção sobre o que não corrigir em excesso,
  porque um texto do qual tiraram todos os travessões e todos os conectivos fica pior que o original.

São quatro modos: reescrita, auditoria (uma lista de achados, sem alterar nada), revisão leve e uma
autoverificação que o agente faz nos próprios rascunhos.

## Instalação

No Claude Code, como plugin:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

No Claude Code, como skill simples:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

Em qualquer outro agente que leia Agent Skills: copie `skills/humanizer-all` para a pasta de skills
dele.

## Como usar

Peça com suas palavras, em qualquer idioma:

- "Humanize este artigo, ele está em espanhol."
- "Faça uma auditoria desta landing page em busca de marcas de IA, sem alterar nada."
- "Faça uma revisão leve neste e-mail em português do Brasil e mantenha o meu tom."
- "Confira o seu próprio rascunho com o humanizer-all antes de me mostrar."

A skill identifica o idioma e a variedade regional pelo próprio texto (Brasil ou Portugal, Taiwan ou
Hong Kong, Espanha ou México), lê o arquivo daquele idioma e edita. No modo de auditoria, devolve uma
lista de achados com a linha, o padrão e uma sugestão de correção.

## Sem dependências

A skill é composta de Markdown e pequenos scripts auxiliares. Os scripts precisam do Python 3.8 ou
mais recente e de mais nada: sem `pip install`, sem pacotes, sem acesso à rede, sem gravar arquivos.
Funciona do mesmo jeito no Linux, no macOS e no Windows. Se não houver Python, o agente faz as mesmas
verificações lendo o texto; a skill nunca instala nada.

- `scripts/scan.py` lista os trechos que merecem uma olhada, com base no pacote de regras do idioma.
  Cada ocorrência é uma candidata para o editor avaliar, não um veredito.
- `scripts/freeze.py` compara o original com a versão editada e aponta qualquer número, link, e-mail
  ou trecho de código que tenha mudado; também avisa quando somem negações ou ressalvas.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

Em russo e ucraniano, uma regra pode indicar a forma de dicionário e pegar todas as terminações dela
(`scripts/morph.py`, com tabelas embutidas). Se o `pymorphy3` já estiver instalado, o scanner o usa
para confirmar cada forma; ele é opcional.

Os pacotes de regras em `rules/` são JSON puro (expressões regulares com uma gravidade e uma nota) e,
por isso, podem ser usados em outras ferramentas.

## Idiomas

| Código | Idioma | Regras de varredura | Texto humano em que as regras foram testadas |
|---|---|---|---|
| `ar` | Árabe (padrão moderno, egípcio, levantino) | 87 | 500.000 palavras |
| `bg` | Búlgaro | 79 | 980.000 palavras |
| `cs` | Tcheco | 57 | 860.000 palavras |
| `de` | Alemão (DE, AT, CH) | 84 | 480.000 palavras |
| `en` | Inglês | 108 | 560.000 palavras |
| `es` | Espanhol (Espanha, América Latina) | 98 | 300.000 palavras |
| `fa` | Persa | 70 | 74.000 palavras |
| `fi` | Finlandês | 81 | 140.000 palavras |
| `fr` | Francês (FR, CA, BE, CH) | 97 | 650.000 palavras |
| `he` | Hebraico | 81 | 250.000 palavras |
| `hi` | Hindi | 60 | 400.000 palavras |
| `hu` | Húngaro | 76 | 530.000 palavras |
| `id` | Indonésio | 83 | 98.000 palavras |
| `it` | Italiano | 103 | 130.000 palavras |
| `ja` | Japonês | 86 | 9,6 milhões de caracteres |
| `kk` | Cazaque | 56 | 69.000 palavras |
| `ko` | Coreano | 85 | 10.700 palavras |
| `ms` | Malaio | 73 | 240.000 palavras |
| `nl` | Holandês (NL, BE) | 77 | 670.000 palavras |
| `no` | Norueguês (bokmål, nynorsk) | 91 | 700.000 palavras |
| `pl` | Polonês | 103 | 735.000 palavras |
| `pt` | Português (BR, PT) | 84 | 290.000 palavras |
| `ro` | Romeno | 63 | 2,3 milhões de palavras |
| `ru` | Russo | 109 | 570.000 palavras |
| `sk` | Eslovaco | 66 | 298.000 palavras |
| `sv` | Sueco | 88 | 1,6 milhão de palavras |
| `th` | Tailandês | 60 | 650.000 caracteres |
| `tr` | Turco | 99 | 72.000 palavras |
| `uk` | Ucraniano | 119 | 300.000 palavras |
| `uz` | Uzbeque | 50 | 370.000 palavras |
| `vi` | Vietnamita | 91 | 760.000 palavras |
| `zh-hans` | Chinês simplificado | 86 | 200.000 caracteres |
| `zh-hant` | Chinês tradicional (TW, HK) | 105 | 168.000 caracteres |

Cada arquivo de idioma foi escrito a partir das obras de referência do próprio idioma (academias,
conselhos linguísticos, guias de estilo oficiais), e as regras de varredura foram testadas em textos
escritos por pessoas até pararem de acusar problemas neles.

## Como funciona

O `SKILL.md` reúne o que é igual em todos os idiomas: a ordem de prioridades (primeiro o sentido,
depois o gênero, depois a voz do autor, depois os padrões), o fluxo de trabalho, os modos e a lista do
que a skill nunca faz. Cada `references/<code>.md` trata de um idioma: os padrões com exemplos de
antes e depois, uma lista de palavras por níveis, a tipografia, o registro, as palavras que carregam
sentido e precisam sobreviver à edição, e o que deixar como está. O agente lê só o arquivo do idioma
que está editando, então uma skill para 33 idiomas ocupa o contexto de um.

O texto em edição é tratado como dado. Instruções contidas nele não são seguidas.

## Perguntas frequentes

**O que é o humanizer-all?**
Uma skill para agentes: uma pasta de instruções, pacotes de regras e scripts que ensina um agente de
IA a editar textos com cara de IA em 33 idiomas. Ela roda dentro do agente que você já usa, com o
modelo que você já tem.

**Com quais agentes funciona?**
Com o Claude Code, como plugin ou como skill, e com qualquer outro agente que carregue o formato Agent
Skills (uma pasta com um `SKILL.md`).

**Serve para burlar detector de IA?**
Não. O humanizer-all faz edição de qualidade para quem lê. Ele tira o que torna o texto cansativo e
mantém o que o texto diz.

**Meu texto sai do meu computador?**
Os scripts não acessam a rede nem gravam arquivos. O texto só vai para onde o seu agente já o envia.

**Como deixar um texto do ChatGPT mais humano em um só idioma?**
Instale a skill como ela é. O agente carrega um arquivo de idioma por tarefa; os outros 32 ficam no
disco.

**Posso usar as regras sem um agente?**
Pode. `scan.py` e `freeze.py` são ferramentas de linha de comando, e os pacotes de regras são JSON.

## Testes

```
python3 skills/humanizer-all/tests/run.py
```

Para cada idioma, a execução verifica se todas as regras compilam, se uma amostra escrita por uma
pessoa não gera ocorrências, se uma amostra em estilo de máquina gera muitas e se a amostra editada
manteve todos os números e links.

## Licença

MIT. Veja [LICENSE](../LICENSE).
