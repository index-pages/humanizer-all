# Ukrainian (uk)

Norms checked against the 2026 state standard «Український правопис». Scan rules tested on about 300,000 words of human-written text.

## What is specific to this language

- **Double interference.** Vocabulary and prepositions leak from Russian (`приймати участь`, `по питанню`), sentence shape leaks from English (`Незалежно від того, чи ви…`, a comma after every opener). One sentence can carry both.
- **Russianisms outrank "AI words".** A reader forgives `ключовий`; `слідуючий` or `на Україні` ends their trust at once. Fix these first.
- **The language runs on verbs.** Machine text runs on `-ння/-ття/-ція` nouns held up by `здійснювати`, `забезпечувати`, `проводити`.
- **`-но/-то` is native.** `Звіт сформовано` is good Ukrainian, without an agent. `Звіт формується системою`, a `-ся` passive with the doer in the instrumental, is officialese.
- **The dash is grammar**: `Київ — столиця`. An English-style dash purge breaks correct sentences.
- **Address takes the vocative** (`Олено`, `пане Андрію`). The nominative looks like a mail-merge field.
- **Word order is free** and carries emphasis; new information goes last. A page of strict subject-verb-object reads as translated.
- **Possessives are sparse**: `Відкрийте застосунок`, not `Відкрийте ваш застосунок`.
- **Many "errors" depend on sense.** `Любий`, `вірний`, `відношення`, `задача`, `відмінити` are good words in another meaning. No blind replacement.
- **Purism is the opposite failure.** Swapping normal words for rare "pure" ones sounds as false as officialese.

## Patterns

### Russianisms and surzhyk

### R1. Russian words in Ukrainian spelling (strong)
A Russian root with Ukrainian endings is simply the wrong word in neutral text.
Before: Слідуючий крок: зайдіть у настройки і нажміть кнопку.
After: Наступний крок: зайдіть у налаштування й натисніть кнопку.
Legitimate when: direct speech, a character's voice, humour, an author who writes surzhyk on purpose.

### R2. Calqued set phrases (strong; medium for `співпадати`, `приймати міри`)
Every word is Ukrainian, the collocation is not: `приймати участь`, `заключатися в`, `привести приклад`, `прийти до висновку`.
Before: У тестуванні прийняли участь 40 людей, і їхні відповіді співпали.
After: У тестуванні взяли участь 40 людей, і їхні відповіді збіглися.
Legitimate when: quotation. `Співпадати` is widespread in live usage: fix it in edited copy, let it be in a chat. Do not extend this rule to phrases listed under "Do not over-correct".
Also a wrong verb with the right noun: `наносити шкоду` (`завдавати шкоди`), `відігравати значення` (`мати значення` or `відігравати роль`), `носити характер`, `грати роль` outside the theatre.
Before: Затримки носять системний характер і наносять шкоду складу.
After: Затримки системні й шкодять складу.

### R3. Prepositions and connectives (strong: `по питанню`, `на протязі року`; medium: the rest)
`по` + dative, `при` for a condition, `згідно` without `з`, `не дивлячись на`, `за виключенням`, `дякуючи` for a cause.
Before: По питанню повернення пишіть у підтримку при наявності чека. Гроші повертаємо згідно правил.
After: Щодо повернення пишіть у підтримку, якщо маєте чек. Гроші повертаємо згідно з правилами.
Legitimate when: `по` of motion or distribution (`по місту`, `по дві штуки`), `по закінченні` with the locative, `при школі`, `сидіти на протязі` (in a draught), `дякуючи вам` as real thanks. `В залежності від` is recorded in dictionaries; `залежно від` is lighter.

### R4. Active participles in -учий/-ючий (medium; weak-alone for `існуючий`, `діючий`)
Replace with an adjective, a noun or a `що/який` clause; the choice depends on the noun.
Before: Існуючі клієнти отримають листа, а бажаючі зможуть змінити тариф.
After: Нинішні клієнти отримають листа, а охочі зможуть змінити тариф.
Legitimate when: settled adjectives (`блискучий`, `квітучий`, `родючий`, `співучий`, `вражаючий`), titles (`керуючий справами`), legal terms. Converbs (`зростаючи`) are not participles.
The replacement depends on what the word names:
- a person: `відпочиваючі` → `відпочивальники`, `завідуючий` → `завідувач`, `бажаючі` → `охочі`;
- a purpose or function: `зволожуючий` → `зволожувальний`, `узагальнюючий` → `узагальнювальний`, `координуючий` → `координаційний`;
- a quality: `захоплюючий` → `захопливий`, `пануючий` → `панівний`, `оточуюче середовище` → `довкілля`;
- a process: `зростаюча кількість` → `дедалі більша кількість`, or `що зростає`.
Before: Зволожуючий крем радять відпочиваючим на морі.
After: Зволожувальний крем радять відпочивальникам на морі.

### R5. «Являється» and a heavy «є» (strong: `являється`; weak-alone: `є`)
As a copula `являтися` is rare in dictionaries and reads as a Russianism today. `Є` plus instrumental (`є важливим`) is correct but wooden when it repeats.
Before: Київ являється столицею, а метро є найшвидшим способом пересування.
After: Київ — столиця, а найшвидше тут пересуватися на метро.
Legitimate when: `мати являється йому уві сні`; `є` in definitions and legal text, or where a dash would be ambiguous.

### R6. Right word, wrong sense (medium: check the meaning)
`Любий` for "any", `вірний` for "correct", `виключення` for "exception", `відношення` for "attitude", `відмінити` for "cancel", `рахувати` for "to think", `задача` for an assigned task, `витікає` for "follows from" (`випливає`), `поступати` for entering a university (`вступати`), `білет` for a travel ticket (`квиток`), `здача` for change (`решта`).
Before: Введіть вірний код у любий момент, виключень немає.
After: Введіть правильний код будь-коли, винятків немає.
Legitimate when: `любий друже`, `вірний пес`, `відношення двох чисел`, `виключення зі списку`, `відмінити іменник`, `розв’язати задачу`, `вода витікає`.

### R7. Broken superlatives (strong)
`Самий кращий` and `більш кращий` are errors. `Більш ефективний` is correct, but a text without a single `-іший` form sounds translated.
Before: Це самий дешевий і більш зручніший варіант.
After: Це найдешевший і зручніший варіант.
Legitimate when: `той самий`, `такий самий`; `більш/менш` with a plain adjective or participle (`більш поширений`).
The long form on every adjective is a milder fault (weak-alone): grammatical, but copied from "more" and "most".
Before: Більш нова версія працює більш швидко й показує більш детальний звіт.
After: Новіша версія працює швидше й показує докладніший звіт.

### R8. Case after 2, 3, 4 (strong)
Nominative plural, not genitive singular.
Before: У команді два програміста і три дизайнера.
After: У команді два програмісти й три дизайнери.
Legitimate when: fractions (`дві третини метра`, `2,5 метра`) and nouns that lose `-ин-` in the plural (`два громадянина`).

### R9. Clock time and dates (strong)
Hours take `о/об` plus an ordinal: `о сьомій`, `об одинадцятій`. Half hours: `пів на восьму` or `о 7:30`.
Before: Зустріч в 10 годин ранку 5-го березня місяця.
After: Зустріч о 10-й ранку 5 березня.
Legitimate when: schedules and tables with bare digits.

### R10. «На Україні» (strong)
Modern usage is `в Україні`, `в Україну`. The `на` form is read politically.
Before: Сервіс працює на Україні з 2019 року.
After: Сервіс працює в Україні з 2019 року.
Legitimate when: verse, songs, historical quotations; `на` governed by a word (`напад на Україну`).

### R11. Wrong case or preposition after a word (medium)
`Дякувати` takes the dative, `відповідно` takes `до`, `згідно` takes `з`. `Оплатити` has a direct object: `оплатити рахунок`, but `заплатити за рахунок`. `По` for a plan or default: `за графіком`, `за замовчуванням`, `у міру`.
Before: Дякуємо вас за оплату по графіку. Заходи по покращенню сервісу тривають відповідно з планом.
After: Дякуємо вам за оплату за графіком. Заходи для покращення сервісу тривають відповідно до плану.
Legitimate when: quotation; `по закінченні`, `по приїзді` with the locative are correct.

### Calques from English

### E1. English idioms word for word (strong)
`адресувати проблему`, `робити різницю`, `на щоденній основі`, `вийти на наступний рівень`, `доставляти цінність`.
Before: Ми адресуємо скарги на щоденній основі, і це робить різницю.
After: Ми розбираємо скарги щодня, і це має значення.
Legitimate when: a term the audience really uses (`деплой` in a developer chat); `на постійній основі` in employment texts.
Business verbs are the same fault: `вирішувати виклики`, `навігувати складнощі`, `розблокувати потенціал`, `драйвити зміни`, `ділитися інсайтами`, `в кінці дня` for "after all", an empty `рухатися вперед`.
Before: Команда навігує складнощі ринку й ділиться інсайтами щоп’ятниці.
After: Команда долає труднощі ринку й щоп’ятниці розповідає, що з’ясувала.

### E2. «Дозволяє» on repeat (weak-alone)
`Дозволяє` for "allows you to" is recorded and normal. Several on a page show an English original. Use `дає змогу`, `можна`, or make the user the subject.
Before: Застосунок дозволяє користувачам створювати рахунки. Він також дозволяє надсилати їх.
After: У застосунку користувачі створюють рахунки й надсилають їх.
Legitimate when: real permission (`закон дозволяє`), one or two uses in technical text.

### E3. «Незалежно від того, чи ви…» (medium)
The landing-page formula "Whether you're a beginner or a pro".
Before: Незалежно від того, чи ви новачок, чи досвідчений бухгалтер, програма вам підійде.
After: Програма підійде і новачкові, і досвідченому бухгалтерові.
Legitimate when: a real condition (`Виплату отримають усі незалежно від стажу`).

### E4. Possessives everywhere (weak-alone)
Drop the pronoun when the owner is obvious; use `свій` when it refers back to the subject.
Before: Візьміть ваш паспорт і покладіть вашу картку у ваш гаманець.
After: Візьміть паспорт, а картку покладіть у гаманець.
Legitimate when: ownership is contrasted (`ваш акаунт, а не робочий`), or a brand voice addresses the reader on purpose.

### E5. English comma after an opener (medium)
`Однак`, `Проте`, `Водночас`, `Наразі`, `Натомість`, `Зазвичай` and adverbials of time or place take no comma at the start of a sentence.
Before: У 2023 році, компанія відкрила склад. Однак, продажі не зросли.
After: У 2023 році компанія відкрила склад. Однак продажі не зросли.
Legitimate when: real parenthetical words (`Отже,`, `По-перше,`, `На жаль,`, `Крім того,`, `Таким чином,`, `Зрештою,`); an inserted phrase follows (`Однак, як з’ясувалося, …`); `однак` in mid-sentence, where it is parenthetical.

### E6. Serial comma (medium)
No comma before a single `і`, `й`, `та`, `або` closing a list.
Before: Замовлення можна забрати, оплатити, або скасувати.
After: Замовлення можна забрати, оплатити або скасувати.
Legitimate when: repeated conjunctions (`і день, і ніч`), two full clauses, the end of an inserted phrase, a deliberate afterthought (`говорити правду, і тільки правду`).

### E7. «Один із найбільш…» (weak-alone)
A hedged superlative on every noun. State the property.
Before: Львів є одним із найбільш популярних міст серед туристів.
After: Львів популярний серед туристів.
Legitimate when: a ranking exists and is named.

### E8. Loanword and native word for one thing (medium)
The problem is the mix, not the loanword.
Before: Юзери лишають фідбек, а менеджер відповідає на відгуки користувачів.
After: Користувачі лишають відгуки, а менеджер на них відповідає.
Legitimate when: terms without a short equivalent (`CRM`, `конверсія`), team jargon in an internal channel.
A stray English sentence left in Ukrainian prose (`No setup needed.`) is translated. Commands, field names, button labels and official names stay as they are.

### E9. Hyphenated English compounds (medium)
Before: Це дані-кероване, клієнт-орієнтоване рішення для магазинів.
After: Це рішення для магазинів спирається на дані й орієнтується на клієнта.
Legitimate when: settled terms (`об’єктно-орієнтований`), native hyphens (`синьо-жовтий`, `інтернет-магазин`, `будь-який`).

### Syntax

### S1. Split predicate (weak-alone; medium when it repeats)
An empty verb plus a noun: `здійснювати перевірку`, `проводити аналіз`.
Before: Менеджер здійснює перевірку заявки та проводить узгодження ціни.
After: Менеджер перевіряє заявку й узгоджує ціну.
Legitimate when: a named procedure (`провести аудит`), legal texts.
Two empty words around one action (`здійснювати проведення`, `забезпечувати реалізацію виконання`) are strong even once.
Before: Відділ здійснює проведення перевірки заяв.
After: Відділ перевіряє заяви.

### S2. Genitive chains (medium)
Three or more nouns hanging on each other hide who does what.
Before: Відділенню потрібне забезпечення підвищення якості обслуговування клієнтів.
After: Відділенню потрібно краще обслуговувати клієнтів.
Legitimate when: official names and fixed terms.

### S3. Passive in -ся with a doer (medium)
Before: Заявки обробляються операторами, а рішення приймається директором.
After: Заявки обробляють оператори, а рішення приймає директор.
Legitimate when: no doer (`Магазин зачиняється о восьмій`); statutes and definitions, where the form is the norm of the genre.

### S4. -но/-то with a doer (medium)
`Рішення ухвалено` is native and concise. `Рішення було ухвалено комісією` is a passive in disguise.
Before: Проєкт було затверджено міською радою у травні.
After: Міська рада затвердила проєкт у травні.
Legitimate when: no doer is named. Never "correct" `ухвалено`, `закрито`, `продано`. If the doer is unknown, do not invent one.
Without a doer, drop only the padding: `було прийнято рішення про перенесення` → `вирішили перенести`.
Before: У травні було здійснено проведення ремонту даху.
After: У травні відремонтували дах.

### S5. Commenting converb tail (medium)
`…, підкреслюючи / забезпечуючи / сприяючи …` at the end copies English "-ing" and adds a comment, not a fact.
Before: Банк оновив застосунок, підкреслюючи важливість турботи про клієнтів.
After: Банк оновив застосунок.
Legitimate when: a real simultaneous action by the same subject (`Він читав, роблячи нотатки`). If the tail holds a fact, make it a clause.

### S6. Dangling converb (strong)
The converb must share its subject with the main verb. This is a grammar error.
Before: Відкривши сайт, користувачеві показується реклама.
After: Коли користувач відкриває сайт, йому показують рекламу.
Legitimate when: set phrases (`чесно кажучи`, `судячи з усього`).

### S7. Fixed subject-first order (medium)
Move time, place or the known thing forward, the new thing to the end.
Before: Компанія відкрила магазин у Луцьку в травні. Компанія планує другий магазин восени.
After: У травні компанія відкрила магазин у Луцьку. Восени планує другий.
Legitimate when: instructions, reference entries, deliberate parallelism.

### S8. Officialese pointers (medium)
`Даний` for `цей`, `вищезазначений`, `вказаний`, an empty `відповідний` or `певний`, `на сьогоднішній день`, `з метою`, `шляхом`, `в рамках`, `у разі якщо`, `є необхідним`, `має можливість` (`може`).
Before: З метою економії часу даний розділ можна пропустити.
After: Щоб заощадити час, цей розділ можна пропустити.
Legitimate when: contracts, statutes, orders; `даний` as a participle (`слово, дане другові`); `за певних умов`, where `певний` limits the claim.

### S9. Avoiding a plain «є» (weak-alone; medium when it repeats)
`Слугує`, `виступає в ролі`, `являє собою`, `постає як`, `позиціонується як`. Use nothing, a dash, `є`, or the verb for what the thing does.
Before: Підвал слугує складом, а перший поверх виступає в ролі магазину.
After: У підвалі склад, а на першому поверсі магазин.
Legitimate when: a real function or role (`Стара вежа слугувала маяком`, `Вона виступає як свідок`).

### Content inflation

### C1. Inflated significance (medium)
`Відіграє ключову роль`, `є свідченням`, `знаменує новий етап`, `підкреслює важливість`. Keep the fact, drop the wrapper.
Before: Відкриття бібліотеки у 2021 році стало знаковою подією та ознаменувало новий етап у житті громади.
After: Бібліотеку відкрили 2021 року.
Legitimate when: the text proves the turning point, or it is the author's own argued opinion.

### C2. Brochure language (medium)
`У самому серці`, `може похвалитися`, `справжня перлина`, `широкий спектр послуг`. The tell is density.
Before: Розташований у самому серці Карпат, готель може похвалитися басейном і неповторною атмосферою.
After: Готель стоїть у Карпатах, є басейн.
Legitimate when: advertising, where one well-chosen epithet is the job.
Sales pathos and the stock post layout (`Прокачайте`, `вийдіть на новий рівень`, `Чому обирають нас`, `Чекаємо на вас!`) go; the terms stay. A deadline or a number of places is a fact: keep it, and ask if it looks invented.
Before: Прокачайте знання та вийдіть на новий рівень: курс має 12 занять. Встигніть записатися до 5 березня!
After: Курс має 12 занять. Запис до 5 березня.

### C3. Abstract business nouns in a pile (medium)
`Ландшафт`, `екосистема`, `синергія`, `трансформація`, `потенціал`, `комплексний`, `безшовний`.
Before: Комплексна трансформація освітнього ландшафту розкриває потенціал дистанційних курсів.
After: Освіта змінюється, і дистанційні курси отримують більше можливостей.
Legitimate when: literal senses (`гірський ландшафт`, `безшовна труба`).

### C4. Empty scene-setting (strong)
`У сучасному світі`, `В епоху цифровізації`, `Сьогодні як ніколи`, `У нинішніх реаліях`, `В умовах стрімких змін`, `У світі, де…`.
Before: У сучасному динамічному світі дедалі більше людей купують ліки онлайн.
After: Дедалі більше людей купують ліки онлайн.
Legitimate when: a real comparison of periods follows.

### C5. Borrowed authority (medium)
Before: Експерти вважають, що короткі листи читають частіше.
After: Короткі листи, схоже, читають частіше.
Legitimate when: the source is named nearby. Without one, soften, cut, or ask the author; never make one up.

### C6. «Попри виклики…» (medium)
Obligatory difficulties followed by obligatory optimism.
Before: Попри низку викликів, зокрема нестачу водіїв, компанія впевнено дивиться в майбутнє.
After: Компанія має низку труднощів, зокрема їй бракує водіїв.
Legitimate when: the difficulties and plans are specific.

### C7. Synonym carousel (medium)
One object is renamed in every sentence, and the reader wonders whether it is still the same one. A plain repeat, a pronoun or one joined sentence is always acceptable.
Before: Застосунок рахує кроки. Програма нагадує про воду. Цифровий помічник працює без інтернету.
After: Застосунок рахує кроки, нагадує про воду й працює без інтернету.
Legitimate when: the second name adds information (`Луцьк`, then `обласний центр`).

### C8. Stacked hedges (medium)
Before: Можливо, це потенційно могло б певною мірою вплинути на ціну.
After: Це може вплинути на ціну.
Keep one hedge, so that certainty does not rise.
Legitimate when: a single `мабуть`, `імовірно`, `здебільшого` that carries real doubt.

### C9. Unsupported emotion (medium)
`Неймовірний`, `революційний`, `безпрецедентний`, `захопливий`, `незабутній`, `важко переоцінити`, exclamation marks in a row. Keep the fact that impressed someone.
Before: Неймовірний фестиваль подарував незабутні враження: за вечір виступили 12 гуртів!
After: На фестивалі за вечір виступили 12 гуртів.
Legitimate when: a personal text, where the author really was `неймовірно радий`; criticism that argues its praise. Cut a cluster, not every epithet.

### C10. Tied to a wider trend (medium)
A detail is declared part of something global, and the link is never shown.
Before: У дворі встановили дві стійки для велосипедів, що відображає глобальну тенденцію до сталої мобільності.
After: У дворі встановили дві стійки для велосипедів.
Legitimate when: the text gives data for the trend and explains the link.

### C11. Mentions as proof of weight (medium)
`Провідні видання`, `активна присутність у соцмережах`, a list of media with nothing about what they said.
Before: Про пекарню писали провідні видання, зокрема «Наше місто», а в соцмережах вона має активну присутність: 8 тисяч підписників.
After: Про пекарню писало, зокрема, «Наше місто», у соцмережах у неї 8 тисяч підписників.
Legitimate when: the text says what was written and when. Keep the names that the author gave.

### C12. Vague link, false actor (weak-alone)
`Пов’язаний з`, `співпрацював з` hide a role the text names elsewhere: `заснував`, `консультує`. `Технологія диктує`, `стаття прагне` hand a human action to a thing.
Before: Засновниця пов’язана з фондом, який вона очолює з 2020 року. Технологія диктує нам перехід на електронні чеки.
After: Засновниця очолює фонд із 2020 року. Через цю технологію ми переходимо на електронні чеки.
Legitimate when: the role is unknown (leave the vague wording, do not guess); `закон вимагає`, `дослідження показало` with a named study.

### Rhythm and structure

### T1. «Не просто X, а Y» (medium)
Also `це не про X, це про Y`, `більше ніж просто`. It refutes something nobody said.
Before: Це не просто кав’ярня, а простір для натхнення, де можна працювати до 22:00.
After: У кав’ярні можна працювати до 22:00.
Legitimate when: both halves inform (`не лише паперові, а й електронні квитки`) or a real misconception is corrected.
The same move hides in two sentences and in a clipped tail:
Before: Справа не в ціні. Справа в строках: склад звільняють до п’ятниці. Кошторис надсилаємо наперед, жодних сюрпризів.
After: Річ у строках: склад звільняють до п’ятниці. Кошторис надсилаємо наперед.
`Не лише…, а й…` is ordinary grammar: act only when it repeats. If a dash holds up the contrast (`Анкета — спосіб, а не формальність`), cut the contrast and keep the dash.

### T2. Reflex triads (medium)
Test each item: does it say something separate?
Before: Доставка швидка, зручна та надійна: кур’єр приїздить за дві години.
After: Доставка швидка: кур’єр приїздить за дві години.
Legitimate when: there really are three things.

### T3. Announcing instead of saying (medium)
`Варто зазначити, що`, `У цій статті ми розглянемо`, `Не секрет, що`, `Давайте розберемося`, `Розгляньмо детальніше`, `Без зайвих слів`. `Давайте` + future is also a Russian pattern: a real invitation is `подивімося`, `розгляньмо`.
Before: Варто зазначити, що подати заяву можна лише особисто.
After: Подати заяву можна лише особисто.
Legitimate when: a long document needs a roadmap; `зауважте` before a real trap; `давайте` in conversation.

### T4. Moral or slogan at the end (medium)
`Отже, можна зробити висновок`, `Це лише початок`, a `Висновок` section that retells the text.
Before: Заявки приймають до 1 червня. Не зволікайте, адже ваше майбутнє починається сьогодні!
After: Заявки приймають до 1 червня.
Legitimate when: academic conclusions, a summary of a long report, a call to action with a concrete step.
A flag of importance after a fact is the same habit in small: `І це важливо`, `Ось чому це має значення`, a one-line verdict closing each section.
Before: Резервні копії робимо щодня. І це важливо.
After: Резервні копії робимо щодня.

### T5. Chopped drama (medium)
Before: Без черг. Без паперів. Просто застосунок.
After: Застосунок замінює черги й папери.
Legitimate when: one short sentence for emphasis; chatty personal text where fragments are the voice.

### T6. Aphorism formula (medium)
`X — це мова Y`, `валюта довіри`, `архітектура успіху`, `X стає пасткою`, data as a `компас`.
Before: Дизайн — це мова довіри, тому форму замовлення скоротили до трьох полів.
After: Форму замовлення скоротили до трьох полів, щоб вона викликала більше довіри.
Legitimate when: the author's own joke, or a thesis that the text develops; literal use (`Python — мова програмування`).

### T7. Connector at every sentence start (weak-alone)
`Крім того`, `Також`, `Таким чином`, `Водночас`, `Своєю чергою`, `У результаті`, `З іншого боку` in a row.
Before: Крім того, квитки подорожчали. Також змінився розклад. Таким чином, їздити стало незручно.
After: Квитки подорожчали, змінився розклад, тож їздити стало незручно.
Legitimate when: the connector shows real logic. Do not strip `однак`, `натомість`, `утім`, `зокрема`.

### T8. False range «від X до Y» (medium)
Before: У меню є все: від сніданків до затишної атмосфери.
After: У меню є сніданки, а в залі затишно.
Legitimate when: a real scale (`від 200 до 500 грн`, `від Ужгорода до Харкова`).

### T9. Same opening again and again (weak-alone; medium for three in a row)
Lengths may vary while every sentence starts with the same word (`Сервіс…`, `Це…`), or with a year. Join them, or open one with time, place or the action.
Before: 1890 року в місті збудували вокзал. 1904 року відкрили театр. 1912 року пустили трамвай.
After: 1890 року в місті збудували вокзал, 1904-го відкрили театр, а трамвай пустили 1912-го.
Legitimate when: instructions, tables, deliberate anaphora, a timeline. A timeline has its own format (`1904 рік — відкрито театр`): do not mix it with running prose.

### T10. Staged depth (medium)
`Справжнє питання полягає в тому`, `Правда в тому, що`, `Усе зводиться до`, `по суті`, `у своїй основі`. A ceremony before an ordinary claim.
Before: Правда полягає в тому, що в цьому тендері ціна важить 40 %.
After: У цьому тендері ціна важить 40 %.
Legitimate when: a mistaken view was set out just before; `по суті` with its real meaning, "in effect".

### T11. Staged candour (medium)
A separate `Чесно?`, `Скажу прямо:`, `А що, як я скажу…` before a routine statement.
Before: Чесно? Ремонт затягнувся на два місяці.
After: Ремонт затягнувся на два місяці.
Legitimate when: an actual confession; `чесно кажучи` inside the author's own conversational sentence.

### T12. Arguing with nobody (medium)
`Не зрозумійте мене неправильно`, `Це не означає, що…`, `Хтось скаже, що…`, an option rejected that nobody proposed. Drop the defence, keep any claim inside it.
Before: Не зрозумійте нас неправильно, паперові квитки теж зручні. Але електронний не загубиться.
After: Паперові квитки теж зручні, але електронний не загубиться.
Legitimate when: the objection is real or likely; a limit on the claim (`Це не означає, що строк продовжено`).

### T13. Sales question as a hinge (medium)
`Що це означає для вас?`, `Звучить знайомо?`, `Готові почати?` The writer asks and answers at once.
Before: Що це означає для вас? З 1 липня рахунок приходитиме електронною поштою.
After: З 1 липня рахунок приходитиме електронною поштою.
Legitimate when: FAQ headings, a question the reader is expected to answer, a columnist's habit.

### T14. Empty balance (weak-alone)
`Є свої плюси та мінуси`, `З одного боку… з іншого…`, `Усе залежить від ситуації` with nothing weighed.
Before: Оренда має свої плюси та мінуси: платити треба щомісяця, зате ремонт робить власник.
After: За оренду треба платити щомісяця, зате ремонт робить власник.
Legitimate when: the sides are named and compared. If they are not, ask the author which one matters.

### T15. One template for every paragraph (weak-alone)
Claim, explanation, three points, mini-conclusion, and again. Merge or reorder by meaning; do not add disorder for its own sake.
Before: По-перше, новий графік зручніший. Отже, це важливо для команди. По-друге, він дешевший. Отже, це важливо для бюджету.
After: Новий графік зручніший для команди й дешевший для бюджету.
Legitimate when: a table or a specification, where the reader compares equal fields.

### T16. Answer buried under what the reader knows (medium)
A short reply retells the problem and the checks, and the solution comes last. In a reply or a letter the answer goes first.
Before: Ви пишете, що друкарня не відкриває файл. Ми перевірили сервер і права доступу. Причина в назві: приберіть із неї пробіли.
After: Приберіть пробіли з назви файлу: через них друкарня його не відкриває. Сервер і права доступу ми перевірили.
Legitimate when: a report whose method matters; bad news that needs its reasons first.

### Register and voice

### G1. Chatbot residue (strong)
`Звісно! Ось ваш текст`, `Чудове запитання!`, `Сподіваюся, це допоможе`, unfilled `[Ім’я]`.
Before: Звісно! Ось опис товару: чайник на 1,7 л. Сподіваюся, це допоможе!
After: Чайник на 1,7 л.
Legitimate when: a genuine letter closing (`Якщо будуть запитання, телефонуйте`). Report placeholders, do not fill them.

### G2. Nominative in address (medium)
Before: Добрий день, Олександр! Шановна пані Ірина, дякуємо за замовлення.
After: Добрий день, Олександре! Шановна пані Ірино, дякуємо за замовлення.
Name and patronymic both take the vocative (`Олено Іванівно`). After a title a masculine surname may stand in either form: `пане Ковалю` or `пане Коваль`.
Legitimate when: form fields, signatures, lists; a `{name}` template that cannot be declined (then greet without the name).

### G3. ти and ви mixed (strong)
Before: Обери тариф і введіть номер картки.
After: Оберіть тариф і введіть номер картки.
Legitimate when: quoted speech. In a split text follow the majority form.

### G4. Inconsistent feminine titles (medium)
`Авторка`, `редакторка`, `директорка` are in the standard. The tell is switching inside one text.
Before: Наша авторка Оксана, досвідчений редактор, веде колонку.
After: Наша авторка Оксана, досвідчена редакторка, веде колонку.
Legitimate when: consistent masculine forms or a quoted job title. Do not convert either way unasked, and never guess a person's gender.

### G5. Wrong register for the genre (medium)
Before (a post): Повідомляємо про здійснення перенесення заходу на суботу у зв’язку з несприятливими погодними умовами.
After: Через негоду переносимо подію на суботу.
Legitimate when: the genre is official.

### G6. Limits of the model's knowledge, then a guess (strong)
`Станом на останнє оновлення`, `У доступних джерелах інформації небагато`, and then `ймовірно…` with a plausible detail.
Before: Точна дата відкриття в доступних джерелах відсутня. Ймовірно, кав’ярня запрацювала наприкінці 1990-х.
After: Точної дати відкриття в джерелах немає.
Legitimate when: the author did search and says where; an estimate with a stated basis. Report the removed guess to the author.

### G7. Text about itself or its edits (medium)
`У цьому розділі описано…`, `Цю функцію додали замість…`, `Тепер вона також…`. Describe the thing as it is now.
Before (a manual): Кнопку «Копія» додали замість старого меню; тепер вона зберігає файл у вибрану теку.
After: Кнопка «Копія» зберігає файл у вибрану теку.
Legitimate when: a changelog, release notes, a migration guide, a pull request.

### Formatting

### F1. Decorative dash (weak-alone)
Target only dashes that stand in for a comma or colon, especially pairs in mid-sentence.
Before: Новий тариф — який діє з травня — дешевший — але без роумінгу.
After: Новий тариф, який діє з травня, дешевший, але без роумінгу.
Legitimate when: any grammatical dash (see Typography).
Before a reason the norm is a colon, not a dash. A result or a contrast does take a dash.
Before: Промокод не потрібен — знижку вже враховано.
After: Промокод не потрібен: знижку вже враховано.

### F2. Bold-label lists (medium)
Before: **Швидкість** — відповідаємо за годину. **Ціна** — від 300 грн. **Гарантія** — рік.
After: Відповідаємо за годину, беремо від 300 грн і даємо рік гарантії.
Legitimate when: parameters, glossaries, documentation meant for scanning.
The same list without bold (`Діагностика — шукаємо несправність`) takes a colon or a full sentence. A heading joined to a slogan by a dash takes a colon.

### F3. Title Case (medium)
Only the first word and proper names are capitalised; after a colon the lowercase continues unless direct speech or a quotation starts.
Before: ## Як Обрати Ноутбук: Поради Для Студентів
After: ## Як обрати ноутбук: поради для студентів

### F4. Emoji as structure (weak-alone)
Before: 🚀 Запуск у травні ✅ Реєстрація відкрита
After: Запуск у травні, реєстрація відкрита.
Legitimate when: posts by an author who uses them. Keep theirs, add none.

### F5. Bold scattered through sentences (medium)
Before: Сервіс приймає **PDF**, **DOCX** і **HTML** розміром до **20 МБ**.
After: Сервіс приймає PDF, DOCX і HTML розміром до 20 МБ.
Legitimate when: one warning that must not be missed, button names in a manual.

### F6. Headings that do no work (medium)
Four cases: a heading over a single sentence (merge); a first line that repeats the heading (cut); a heading for effect (`Магія одного екрана`) where the section has a subject (`Порівняння шести тарифів`); a horizontal line between all sections.
Before: ## Доставка ⏎ Доставка важлива для кожного покупця. Кур’єр приїздить за дві години.
After: ## Доставка ⏎ Кур’єр приїздить за дві години.
Legitimate when: reference pages, where a short section is still looked up by its heading.

### F7. Markup the channel does not show (strong)
Remove the symbols, keep the order and the paragraphs. If the channel is unknown, leave the markup and mention it.

| Channel | What to do |
|---|---|
| Letter, SMS, form field, product card | no `**`, `#`, `---`; a heading becomes its own line, list items become lines or sentences |
| Instagram, Facebook, LinkedIn | no `**`, `#` headings or `---`; the author's emoji and hashtags stay |
| Messengers | bold in the messenger's own syntax, no `#` or `---` |
| Site, blog, documentation | keep the structure, thin out the excess |

## Word and phrase list

Only items the patterns above do not already show. Tier 1: usually worth fixing. Tier 2: only in clusters or when empty.

| Phrase | Plainer | Tier |
|---|---|---|
| співставити | зіставити | 2 |
| так як (cause) | бо, оскільки | 1 |
| на рахунок (= щодо) | щодо, про | 1 |
| завдяки аварії | через аварію | 1 |
| на українській мові (written in) | українською мовою | 1 |
| саме тут на допомогу приходить | cut | 1 |
| індивідуальний підхід | say what is adjusted | 1 |
| команда професіоналів | say who | 1 |
| біля 100 людей | близько 100 людей | 2 |
| мова йде про | ідеться про | 2 |
| відноситися до | стосуватися, належати, ставитися | 2 |
| знаходитися (place) | бути, стояти, міститися | 2 |
| надає можливість | дає змогу, можна | 2 |
| сприяє підвищенню | підвищує, допомагає | 2 |
| невід’ємна частина | частина, or cut | 2 |
| ключовий, вирішальний | головний, or cut | 2 |
| інноваційний, унікальний, комплексний | specify, or cut | 2 |
| приймати до уваги, до відома | брати до уваги, до відома | 2 |
| прийти до висновку | дійти висновку | 2 |
| задати питання | поставити запитання, запитати | 2 |
| принести вибачення; вибачаюсь | просити вибачення; перепрошую | 2 |
| у якості (= as) | як | 1 |
| з ціллю | з метою, щоб | 1 |
| потрібно відмітити | cut, or `зазначимо` | 1 |
| поставщик | постачальник | 1 |
| учбовий | навчальний | 2 |
| вияснити; більше всього | з’ясувати; найбільше | 2 |
| тим не менш; в той же час | проте, утім; водночас | 2 |
| в кінці кінців | зрештою, врешті-решт | 2 |
| до цих пір; з тих пір | досі; відтоді | 1 |
| в силу обставин | через обставини | 2 |
| за рахунок (cause) | завдяки, через | 2 |
| займати посаду | обіймати посаду | 2 |
| складає 5 % | становить 5 % | 2 |
| слідувати правилам | дотримуватися правил | 2 |
| любима пісня | улюблена пісня | 1 |
| надавати допомогу, підтримку | допомагати, підтримувати | 2 |
| займатися вивченням | вивчати | 2 |
| робити вагомий внесок | say what was done | 2 |
| мозаїка, гобелен культур | cut | 1 |
| інтуїтивно зрозумілий | say what is easy | 2 |
| висока якість за доступними цінами | the price | 1 |
| підводячи підсумок, резюмуючи | cut | 1 |

### Interface and product terms

One action has one name throughout the product.

| Avoid | Write |
|---|---|
| мобільний додаток | застосунок (`додаток` is an appendix or add-on) |
| юзер, фідбек, таск | користувач, відгук, завдання |
| аккаунт | обліковий запис, or `акаунт` with one `к` |
| залогінитися, вилогінитися | увійти, вийти |
| скачати, обновити, ввід (даних) | завантажити, оновити, введення |
| відмінити (button) | скасувати |
| по замовчуванню | типово, за замовчуванням |
| невірний пароль | неправильний пароль |
| деплой, реліз, баг, мердж | in documentation `розгортання`, `випуск`, `помилка`, `злиття`; in a team chat leave them |

## Typography and orthography

The current norm is the state standard «Український правопис» in force since 28 March 2026. It keeps the rules of the 2019 edition.

- **`пів` = half is a separate word**, also before a proper name: `пів години`, `пів яблука`, `пів Європи`. Solid when the whole names one thing: `півострів`, `півкуля`, `півколо`, `півзахист`.
- **Solid first parts**: `віцепрезидент`, `віцепрем’єр`, `експрезидент`, `ексміністр`, `вебсайт`, `вебсторінка`, `топменеджер`, `мініблок`, `медіаграмотність`, `кібербезпека`. A hyphen before a proper name or an abbreviation: `екс-Югославія`, `веб-API`, `міні-ПК`.
- **`є` after a consonant**: `проєкт`, `проєкція`, `траєкторія`.
- **Doublets are both correct**, keep the author's: `ефір/етер`, `кафедра/катедра`, `міф/міт`, `радості/радости` (genitive).
- **Apostrophe**: `п’ять`, `об’єкт`, `комп’ютер`, `зв’язок`, `ім’я`; none in `свято`, `різдвяний`, `буряк`. The standard prescribes where the sign goes, not its code point: `’`, `'` and `ʼ` are all in use. One per text. Never a backtick, an accent or a double quote.
- **Quotation marks**: outer «ялинки» without inner spaces; inner “…” or „…“: `«Це мій “Кобзар”»`. Do not nest the same pair. Closing punctuation: a full stop goes after the quotation mark, `?`, `!` and `…` before it if they belong to the quotation.
- **Dash**: spaced between words. Publishers use both `—` and `–`; keep the text's choice. The spaced hyphen ` - ` is a typing shortcut: fix it in published text.
- **The dash is required or normal** between noun subject and noun predicate, between infinitives, before `це`, for an omitted verb (`Ціни — у прайсі`), before a generalising word after a list, for a sharp contrast or result, in dialogue. **Usually absent** after a pronoun subject (`Він лікар`), before `не` (`Серце не камінь`), before `як`, `мов`.
- **Ranges**: digits without spaces (`у 2010–2018 роках`, `10–15 хвилин`), words with spaces (`потяг Київ — Львів`, `січень — квітень`).
- **Numbers**: decimal comma `3,5`; groups of three split by a non-breaking space `1 250 000`.
- **Percent**: both `15 %` and `15%` are in use; keep one.
- **Abbreviations**: no full stop in `грн`, `млн`, `млрд`, `кг`, `год`, `хв`; full stop in `тис.`, `коп.`, `дол.`. The currency follows the number: `100 грн`, `50 доларів`.
- **Dates**: `10 травня 2026 року`, `10.05.2026`; no ordinal ending after a digit in a date. `У 2024 році` and `2024 року` are equally correct.
- **Time**: `о 7:30`, `о 18:00`; 24-hour format, no `AM/PM`.
- **Spacing**: none before `,` `.` `!` `?`, one after. A doubled word (`в в`) is usually a slip.
- **Mixed alphabets**: Latin `a c e i o p x y` inside a Cyrillic word breaks search and spellcheck. Retype it.
- **Ordinals**: `5-й`, `7-ї`, `36-му`, `90-ті`, `40-ві`.
- **Lowercase**: months, weekdays, languages, nationalities, job titles (`директор`, `міністр`). The highest state offices take a capital in the full official title (`Президент України`).
- **у/в, і/й, з/із/зі** alternate for euphony. `У` between consonants, before a cluster and at the start before a consonant (`у школі`, `у Львові`, `У вівторок`); `в` between vowels and after a vowel (`була в Одесі`); `й` between vowels or after a vowel before a consonant (`Ірина й Олег`); `зі` before awkward clusters (`зі Львова`, `зі мною`). Fix what is hard to say (`Він був в Львові` → `у Львові`), not every instance: a text with every pair smoothed out looks processed. Names and terms never change.
- **Headings**: no final full stop.

## Frozen words

Losing one of these changes the meaning.

- Negation: `не`, `ні`, `ані`, `без`, `нема(є)`, `жоден`, `ніхто`, `ніколи`, `неможливо`, `заборонено`.
- Certainty: `може`, `можливо`, `мабуть`, `імовірно`, `приблизно`, `орієнтовно`, `майже`, `близько`, `нібито`, `здебільшого`, `зазвичай`, `переважно`, `здається`, `плануємо`.
- Limits and conditions: `лише`, `тільки`, `щонайменше`, `щонайбільше`, `не більше`, `не менше`, `понад`, `якщо`, `крім`, `окрім`, `за умови`, `за винятком`, `хіба що`.

`Не просто`, `не лише` contain `не` without a negation of fact: removing the T1 formula lowers the count, and that is fine.

## Do not over-correct

1. **Do not ban a word because Russian has it too.** Standard and accepted: `точка зору`, `мати місце` (bookish), `у першу чергу`, `у цілому`, `як правило`, `головним чином`, `виглядати` (to look), `дійсно`, `приймати рішення`, `нести відповідальність`.
2. **Do not swap normal words for rare ones**: `фото` is fine without `світлина`, `зараз` without `наразі`, `магазин` without `крамниця`.
3. **Do not remove grammatical dashes** or replace them with `є`.
4. **Do not "activate" `-но/-то` forms** without a doer, and do not invent the doer.
5. **Do not strip commas from real parenthetical words** (`отже`, `на жаль`, `крім того`) while chasing E5.
6. **Do not cut `однак`, `натомість`, `зокрема`, `адже`, `тож`**: without them the text falls into a list.
7. **Do not add folksiness**: no inserted `ну`, `таки`, `чесно кажучи`, no diminutives the author did not use.
8. **Do not replace hyphens that belong to the word** (`будь-який`, `по-перше`, `дизель-мотор`).
9. **Do not hunt accepted words on purist lists**: `ряд питань`, `в основному`, `в результаті`, `підписка`, `ціль`, `спасибі`, `приймати гостей` are normal.
10. **Do not raise the register to avoid a repeat**: `поселення приголомшувало` for `місто вражало` reads like a thesaurus.
11. **Do not "correct" an informal text into neutral prose**: lowercase, broken-off phrases and `Жах. Просто жах.` are the register of a chat or an angry review. Keep the anger at full strength.
12. **Do not smooth away the odd concrete detail**, mixed feelings, self-correction in brackets or dated slang. That is the author.

## Register notes

- **ти/ви**: one per text. Lowercase `ви` for a general audience and interfaces; capital `Ви` in a personal letter to one person. Never mix the two spellings.
- **Interface copy**: buttons in the infinitive (`Зберегти`, `Скасувати`), instructions in the `ви` imperative. Avoid gender traps: `Вхід виконано`, not `Ви увійшли/увійшла`. An error message says what happened and what to do: `Не вдалося зберегти. Перевірте з’єднання`.
- **Greeting**: `Добрий день` and `Доброго дня` are both alive; do not "correct" the second.
- **Regional and older words** (`файно`, `горнятко`, `філіжанка`, `відтак`, `позаяк`) are legitimate: leave the author's, add none.
- **Surzhyk**: an error in neutral copy, a device in dialogue, fiction and memes. Never touch it inside quotation marks.
- **Lowercase `росія`, `путін`** is a deliberate choice, accepted in unofficial texts; official texts capitalise. Do not change it either way unasked. Use Ukrainian place names (`Бахмут`, not `Артемівськ`).
- **Legal and official text**: officialese there is terminology. Correct clear errors, not the genre.
- **By format**: a landing page gives one idea per screen with figures; a post opens with the point in the first line; a message to a client has one next step; a long article may keep long sentences.
- **Fiction**: the words are only the top layer. Look for a narrator who explains the moral, dialogue run as a debate, a neat inner acceptance as the ending, feelings shown only through the body and the weather, a smell in every scene, vague allusions instead of names. These are plot decisions: offer them to the author as a list, do not rewrite them unasked. Particles (`ж`, `таки`, `аж`) and diminutives in the author's prose stay; add none.
