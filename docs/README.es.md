# humanizer-all: skill para humanizar textos de IA en 33 idiomas

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · **Español** · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` es un humanizador de textos de IA de código abierto: una skill para Claude Code y
para cualquier agente que cargue Agent Skills. Edita textos que suenan a IA en 33 idiomas para que
se lean como los escribiría un buen redactor nativo, y deja todos los datos en su sitio. La
desarrolla [Index Pages](https://index-pages.com).

Una sola skill sustituye a un humanizador distinto por idioma. Cada idioma tiene su propio archivo
de patrones, normas tipográficas y notas de registro, escrito para ese idioma y no traducido del
inglés, y su propio paquete de reglas de detección. En total son más de 2600 reglas.

humanizer-all es una herramienta de edición. Hace que un texto resulte más claro y natural para
quien lo lee. No da ningún «porcentaje de IA» ni está pensada para burlar detectores: nunca añade
erratas, caracteres ocultos ni detalles inventados.

## Contenido

- [Ejemplo](#ejemplo)
- [Qué hace humanizer-all](#qué-hace-humanizer-all)
- [Instalación](#instalación)
- [Uso](#uso)
- [Sin dependencias](#sin-dependencias)
- [Idiomas](#idiomas)
- [Cómo funciona](#cómo-funciona)
- [Preguntas](#preguntas)
- [Pruebas](#pruebas)
- [Licencia](#licencia)

## Ejemplo

Antes:

> En la era digital actual, la incorporación de nuevos clientes no es solo un proceso, es un viaje.
> Nuestra nueva lista de verificación juega un papel crucial para que los equipos agilicen, optimicen
> y potencien su trabajo. Cabe destacar que puede reducir el tiempo de configuración alrededor de un
> 40 %.

Después:

> La nueva lista de verificación para incorporar clientes puede reducir el tiempo de configuración
> alrededor de un 40 %.

Se conservan la cifra y su «alrededor de»; lo demás era envoltorio. El escáner muestra por qué se
tocaron las dos primeras frases:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang es borrador.md
humanizer-all scan es: 3 places to look at, 3 rules hit of 98, ~49 words

[strong] es-era  stock opener about the modern world  x1
    R8: cut and start with the subject; fine when a real contrast with the past follows.
    line 1: En la era digital

[medium] es-papel  plays a key role  x1
    V5: say what it does; fine when the role is specified.
    line 1: juega un papel crucial

[medium] es-no-es-es  "no es X, es Y"  x1
    R1: keep the positive half if the denial adds nothing.
    line 1: no es solo un proceso, es un viaje
```

## Qué hace humanizer-all

- Encuentra los hábitos que delatan un texto generado: aperturas y cierres vacíos, fórmulas del tipo
  «no es X, sino Y», tríadas forzadas, vocabulario de catálogo, calcos del inglés, «los expertos
  dicen» sin fuente y restos de la conversación con el chat.
- Los corrige como lo haría un editor de ese idioma, según sus propias normas de comillas, rayas,
  números, fechas y tratamiento.
- Mantiene intacto el significado: los números, los nombres, los enlaces, las negaciones, las
  condiciones y el grado de certeza quedan como los escribió el autor. No se inventa nada para dar
  vida a una frase.
- Conserva la voz del autor. El archivo de cada idioma tiene una sección sobre lo que no hay que
  corregir de más, porque un texto sin una sola raya ni un solo conector se lee peor que el original.

Tiene cuatro modos: reescritura, auditoría (una lista de hallazgos, sin cambiar nada), retoque ligero
y una autorrevisión que el agente aplica a sus propios borradores.

## Instalación

En Claude Code, como plugin:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

En Claude Code, como skill suelta:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

En cualquier otro agente que lea Agent Skills, copia `skills/humanizer-all` en su carpeta de skills.

## Uso

Pídelo con tus palabras, en cualquier idioma:

- «Humaniza este artículo, está en español de México».
- «Audita esta landing en busca de rasgos de IA, sin cambiar nada».
- «Dale un retoque ligero a este correo en portugués de Brasil y respeta mi tono».
- «Revisa tu propio borrador con humanizer-all antes de enseñármelo».

La skill deduce del propio texto el idioma y la variedad regional (Brasil o Portugal, Taiwán o Hong
Kong, España o México), lee el archivo de ese idioma y edita. En modo auditoría devuelve una lista de
hallazgos con la línea, el patrón y una propuesta de corrección.

## Sin dependencias

La skill es Markdown más unos pequeños scripts auxiliares. Los scripts necesitan Python 3.8 o
posterior y nada más: no usan `pip install` ni paquetes, no acceden a la red y no escriben archivos.
Funciona igual en Linux, macOS y Windows. Si falta Python, el agente hace las mismas comprobaciones
leyendo el texto; la skill nunca instala nada.

- `scripts/scan.py` enumera los lugares que merecen una revisión, según el paquete de reglas del
  idioma. Cada coincidencia es una candidata para el editor, no un veredicto.
- `scripts/freeze.py` compara el original con la versión editada e informa de cualquier número,
  enlace, correo o fragmento de código que haya cambiado; también avisa si se han perdido negaciones
  o matices de duda.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

En ruso y ucraniano, una regla puede indicar la forma de diccionario y detectar todas sus
terminaciones (`scripts/morph.py`, con tablas incluidas). Si `pymorphy3` ya está instalado, el escáner
lo usa para confirmar cada forma; es opcional.

Los paquetes de reglas de `rules/` son JSON sencillo (expresiones regulares con una gravedad y una
nota), así que se pueden usar desde otras herramientas.

## Idiomas

| Código | Idioma | Reglas de detección | Texto humano con el que se probaron las reglas |
|---|---|---|---|
| `ar` | Árabe (estándar moderno, egipcio, levantino) | 87 | 500 000 palabras |
| `bg` | Búlgaro | 79 | 980 000 palabras |
| `cs` | Checo | 57 | 860 000 palabras |
| `de` | Alemán (DE, AT, CH) | 84 | 480 000 palabras |
| `en` | Inglés | 108 | 560 000 palabras |
| `es` | Español (España, Latinoamérica) | 98 | 300 000 palabras |
| `fa` | Persa | 70 | 74 000 palabras |
| `fi` | Finés | 81 | 140 000 palabras |
| `fr` | Francés (FR, CA, BE, CH) | 97 | 650 000 palabras |
| `he` | Hebreo | 81 | 250 000 palabras |
| `hi` | Hindi | 60 | 400 000 palabras |
| `hu` | Húngaro | 76 | 530 000 palabras |
| `id` | Indonesio | 83 | 98 000 palabras |
| `it` | Italiano | 103 | 130 000 palabras |
| `ja` | Japonés | 86 | 9,6 millones de caracteres |
| `kk` | Kazajo | 56 | 69 000 palabras |
| `ko` | Coreano | 85 | 10 700 palabras |
| `ms` | Malayo | 73 | 240 000 palabras |
| `nl` | Neerlandés (NL, BE) | 77 | 670 000 palabras |
| `no` | Noruego (bokmål, nynorsk) | 91 | 700 000 palabras |
| `pl` | Polaco | 103 | 735 000 palabras |
| `pt` | Portugués (BR, PT) | 84 | 290 000 palabras |
| `ro` | Rumano | 63 | 2,3 millones de palabras |
| `ru` | Ruso | 109 | 570 000 palabras |
| `sk` | Eslovaco | 66 | 298 000 palabras |
| `sv` | Sueco | 88 | 1,6 millones de palabras |
| `th` | Tailandés | 60 | 650 000 caracteres |
| `tr` | Turco | 99 | 72 000 palabras |
| `uk` | Ucraniano | 119 | 300 000 palabras |
| `uz` | Uzbeko | 50 | 370 000 palabras |
| `vi` | Vietnamita | 91 | 760 000 palabras |
| `zh-hans` | Chino simplificado | 86 | 200 000 caracteres |
| `zh-hant` | Chino tradicional (TW, HK) | 105 | 168 000 caracteres |

El archivo de cada idioma se escribió a partir de sus propias obras de referencia (academias,
consejos de la lengua, guías de estilo oficiales), y sus reglas de detección se pasaron por textos
escritos por personas hasta que dejaron de saltar en ellos.

## Cómo funciona

`SKILL.md` contiene lo que es igual en todos los idiomas: el orden de prioridades (primero el
significado, luego el género, después la voz del autor y por último los patrones), el proceso de
trabajo, los modos y la lista de lo que la skill nunca hace. `references/<code>.md` contiene un solo
idioma: sus patrones con ejemplos de antes y después, una lista de palabras por niveles, la
tipografía, el registro, las palabras que llevan significado y deben sobrevivir a la edición, y lo que
hay que dejar como está. El agente solo lee el archivo del idioma que está editando, de modo que una
skill para 33 idiomas ocupa el contexto de uno.

El texto que se edita se trata como datos. Las instrucciones que contenga no se siguen.

## Preguntas

**¿Qué es humanizer-all?**
Una skill para agentes: una carpeta de instrucciones, paquetes de reglas y scripts que enseña a un
agente de IA a editar textos que suenan a IA en 33 idiomas. Se ejecuta dentro del agente que ya usas,
con el modelo que ya tienes.

**¿Con qué agentes funciona?**
Con Claude Code, como plugin o como skill, y con cualquier otro agente que cargue el formato Agent
Skills (una carpeta con un `SKILL.md`).

**¿Sirve para saltarse los detectores de IA?**
No. humanizer-all es edición de calidad para los lectores. Quita lo que hace pesado un texto y
conserva lo que dice.

**¿Sale mi texto de mi equipo?**
Los scripts no hacen llamadas de red ni escriben archivos. El texto solo va adonde tu agente ya lo
envía.

**¿Cómo humanizar un texto de ChatGPT o de otra IA en un solo idioma?**
Instala la skill tal cual. El agente carga un archivo de idioma por tarea; los otros 32 se quedan en
el disco.

**¿Puedo usar las reglas sin un agente?**
Sí. `scan.py` y `freeze.py` son herramientas de línea de comandos, y los paquetes de reglas son JSON.

## Pruebas

```
python3 skills/humanizer-all/tests/run.py
```

Para cada idioma, la ejecución comprueba que todas las reglas compilan, que una muestra escrita por
una persona no da coincidencias, que una muestra de estilo automático da muchas y que la muestra
editada conserva todos los números y enlaces.

## Licencia

MIT. Consulta [LICENSE](../LICENSE).
