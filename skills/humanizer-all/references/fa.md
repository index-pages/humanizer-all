# Persian (fa)

Norms checked against the Academy of Persian Language and Literature's orthography (دستور خط فارسی, 1401 edition). Scan rules tested on about 74,000 words of human-written text (essays, news, encyclopedia).

## What is specific to this language

- **Officialese is the default failure.** می‌باشد, گردید, نمود, جهت, مورد … قرار گرفت: the language of circulars applied to blog posts.
- **The half-space (نیم‌فاصله, U+200C) is spelling, not decoration.** می‌شود, کتاب‌ها. Any step that strips "invisible characters" destroys Persian.
- **Arabic letters hide in plain sight.** ي and ك look almost like ی and ک but break search and sorting.
- **یک for every English "a/an".** Persian uses the bare noun or the ending ـی.
- **Pronouns and خود pile up.** The verb already marks the person.
- **توسط for every "by".** Persian can put the object first and stay active, thanks to را.
- **را drifts to the end of a relative clause.** Edited prose has فایلی را که فرستادید.
- **The condition comes last too.** Persian notices often greet, explain, and only then say whom they concern (r04).
- **The verb comes last,** so nested که clauses and long ezafe chains push the point out of reach.
- **Written and spoken Persian differ in form** (می‌شود / میشه). Mixing them by accident is a fault; turning a chat message into formal Persian is a worse one.
- **Politeness (تعارف) carries meaning.** English advice to cut softeners makes Persian rude.
- **Digits, calendar and currency are choices:** ۱۴۰۵ or ۲۰۲۶, تومان or ریال. Never convert silently.

## Patterns

Work from the safest repair to the riskiest: spelling, then register, then stock phrases, then structure. For a structural edit, be able to say what is wrong with that sentence; otherwise leave it.

Settle the level first: official, standard written, or spoken-written (شکسته). Scan ids beginning with `fa-o` refer to the Typography section. In official text leave the verbs of `s01` and fix only needless compounds.

### Vocabulary

#### fa-v01 Throat-clearing – strong
Why: شایان ذکر است, لازم به ذکر است, باید توجه داشت که before an ordinary fact.
Before: لازم به ذکر است که کتابخانه جمعه‌ها تعطیل است.
After: کتابخانه جمعه‌ها تعطیل است.
Legitimate when: official letters, or a caution the reader must not miss.
Also, an announcement that the good part is coming: نکتهٔ جالب اینجاست که, حقیقت این است که, بگذارید واضح بگویم.
Before: نکتهٔ جالب اینجاست که این قنات هنوز آب دارد.
After: این قنات هنوز آب دارد.

#### fa-v02 Empty time frame – strong
Why: در دنیای امروز, در عصر دیجیتال, امروزه بیش از هر زمان دیگری. The sentence stands without it.
Before: در دنیای پرشتاب امروز، خواب کافی اهمیت زیادی دارد.
After: خواب کافی خیلی مهم است.
Legitimate when: a dated comparison follows.
Also, در سال‌های اخیر with no change described, and در عصر حاضر.
Before: در سال‌های اخیر، نگهداری گیاهان آپارتمانی کار ساده‌ای است.
After: نگهداری گیاهان آپارتمانی کار ساده‌ای است. (Keep در سال‌های اخیر when something did change: it dates the claim.)

#### fa-v03 Inflated importance – strong
Why: نقش بسزایی ایفا می‌کند, از اهمیت ویژه‌ای برخوردار است, گامی مهم در راستای claim weight and give no content.
Before: این پل نقش بسزایی در رفت‌وآمد دو محله ایفا می‌کند.
After: این پل برای رفت‌وآمد دو محله مهم است.
Legitimate when: the next clause says what the role is. If the text does not say, trim and tell the author; do not invent the mechanism.
Also, milestones and legacies: نقطهٔ عطفی در, سنگ بنای, میراثی ماندگار, تحولی شگرف, گواهی بر. One in a history text is normal; two in a paragraph about a small event are not.
Before: افتتاح کتابخانه در سال ۱۳۹۸ نقطهٔ عطفی در تاریخ محله و میراثی ماندگار بود.
After: کتابخانهٔ محله در سال ۱۳۹۸ باز شد.
Also, a small fact tied to a large trend (روندهای گسترده‌تر, چشم‌انداز در حال تحول). Before: نانوایی سر کوچه بسته شد، که بخشی از دگرگونی گستردهٔ سبک زندگی شهری است.
After: نانوایی سر کوچه بسته شد.

#### fa-v04 Brochure adjectives – medium in clusters
Why: بی‌نظیر, خیره‌کننده, منحصربه‌فرد, در دل طبیعت, فراموش‌نشدنی. Any hotel could use them.
Before: اقامتگاهی بی‌نظیر در دل طبیعت بکر با چشم‌اندازی خیره‌کننده و منحصربه‌فرد.
After: اقامتگاهی در طبیعت بکر با چشم‌اندازی زیبا.
Legitimate when: a personal reaction, literary travel writing, or an advert that wants one such word, not five.
Also, richness and worlds: فرهنگ غنی, تجربه‌ای غنی, دنیایی از, ترکیبی بی‌نظیر از.
Before: بازار قدیم دنیایی از رنگ و عطر با تاریخی غنی است و ۴۰ مغازهٔ ادویه‌فروشی دارد.
After: بازار قدیم ۴۰ مغازهٔ ادویه‌فروشی دارد.

#### fa-v05 Abstract business cluster – weak-alone, strong from three per paragraph
Why: راهکار, بستر, رویکرد, جامع, نوین, پویا, هم‌افزایی, ارتقا, پتانسیل, کلیدی, and figurative زیرساخت, چشم‌انداز, بنیادین, هدفمند, ظرفیت‌سازی. Each is a normal word; together they replace content.
Before: این بستر جامع با رویکردی نوین راهکارهای کلیدی حسابداری را ارائه می‌دهد.
After: این نرم‌افزار ابزارهای اصلی حسابداری را دارد.
Legitimate when: literal use (بستر رودخانه) or a term of the field.

#### fa-v06 Source without a name – weak-alone, medium when it repeats or carries the argument
Why: کارشناسان معتقدند, تحقیقات نشان می‌دهد, بسیاری بر این باورند, آمارها حاکی از آن است with nobody named.
Before: لازم به ذکر است که تحقیقات نشان می‌دهد پیاده‌روی خلق را بهتر می‌کند.
After: تحقیقات نشان می‌دهد پیاده‌روی خلق را بهتر می‌کند.
Legitimate when: the source is cited next to it. People write this too. Keep the attribution, never supply a name, and ask the author for the source outside the text.

#### fa-v07 Tanvin on Persian words – weak-alone (correctness)
Why: گاهاً, ناچاراً, دوماً, تلفناً. Style guides reject them.
Before: گاهاً ناچاراً تلفناً سفارش می‌گیریم.
After: گاهی ناچار می‌شویم تلفنی سفارش بگیریم.
Legitimate when: dialogue and informal voice. It is not a sign of machine text. لطفاً, واقعاً, معمولاً are standard.

#### fa-v08 Empty intensifiers – weak-alone
Why: قطعاً, بی‌شک, کاملاً, واقعاً, به‌شدت, اساساً and stacked بسیار vouch for a sentence that stands without them. Persian has no adverb ending, so "cut the adverbs" makes no sense here: test each word by deleting it.
Before: بی‌شک این پارچه واقعاً نرم و کاملاً سبک است.
After: این پارچه نرم و سبک است.
Legitimate when: the degree is the information (مخزن کاملاً خالی بود), a contrast (واقعاً مریض بود، بهانه نمی‌آورد), or the writer's own speech. Do not cut an adverb that carries a promise or a limit.

#### fa-v09 Comment with no content – medium
Why: پیچیدگی‌های خاص خود را دارد, ابعاد مختلفی دارد, عوامل مختلفی نقش دارند, جای بحث دارد say that there is something to say.
Before: انتخاب قفل دوچرخه پیچیدگی‌های خاص خود را دارد و عوامل مختلفی در آن نقش دارند. وزن و ضخامت از همه مهم‌ترند.
After: در انتخاب قفل دوچرخه، وزن و ضخامت از همه مهم‌ترند.
Legitimate when: the factors or consequences follow and their number helps (سه شرط دارد).

#### fa-v10 Synonym rotation – medium
Why: برنامه becomes پلتفرم, then سامانه, then راهکار, and the reader wonders whether these are three things.
Before: برنامه هر شب به‌روز می‌شود. سپس این پلتفرم گزارش می‌فرستد. اگر سامانه خطا بدهد، پشتیبانی خبردار می‌شود.
After: برنامه هر شب به‌روز می‌شود و گزارش می‌فرستد. اگر خطا بدهد، پشتیبانی خبردار می‌شود.
Legitimate when: the words name different things. In technical text check before merging.

#### fa-v11 Insider framing – strong
Why: رازی که کسی به شما نمی‌گوید, آنچه دیگران از شما پنهان می‌کنند sell a common fact as a secret.
Before: رازی که هیچ‌کس دربارهٔ برنج به شما نمی‌گوید این است که خیساندن، زمان پخت را کم می‌کند.
After: خیساندن برنج زمان پخت را کم می‌کند.
Legitimate when: the text shows that others did miss it.

#### fa-v12 Benefit with the cost denied – medium
Why: بدون کاهش کیفیت, بدون به خطر انداختن امنیت sound like a guarantee and give nothing to check. It is still a claim: say it plainly or ask how it is done.
Before: تنور جدید دو برابر نان می‌پزد، بدون آن‌که کیفیت فدا شود.
After: تنور جدید دو برابر نان می‌پزد و کیفیت نان همان است.
Legitimate when: the means are given, or the wording is contractual.

#### fa-v13 Product brought on like a guest – medium
Why: خوشحالیم که اعلام کنیم, با افتخار معرفی می‌کنیم, دستیار هوشمند شما, آمده است تا delay what the thing is.
Before: با افتخار سبدیار را معرفی می‌کنیم، همراه همیشگی شما در خرید! این برنامه فهرست خرید را بین اعضای خانه مشترک می‌کند.
After: سبدیار فهرست خرید را بین اعضای خانه مشترک می‌کند.
Legitimate when: a person is being introduced, or one warm line in a personal or company announcement.

#### fa-v14 Stock metaphor – medium
Why: قلب تپندهٔ, ستون فقرات, موتور محرک, سفر یادگیری, پلی میان گذشته و آینده. Many are loans from English marketing, and the reader has to guess the plain meaning.
Before: آشپزخانه قلب تپندهٔ این رستوران است و شش نفر در آن کار می‌کنند.
After: مهم‌ترین بخش این رستوران آشپزخانه است و شش نفر در آن کار می‌کنند.
Legitimate when: an image the writer returns to, literary prose, or an established idiom of the field.

### Syntax and calques

#### fa-s01 Officialese verbs – strong
Why: می‌باشد, گردید, می‌گردد, نمود, می‌نماید in place of است, شد, می‌شود, کرد.
Before: ساعت کار نمایشگاه از ۹ تا ۱۷ می‌باشد و ورود رایگان می‌گردد.
After: نمایشگاه از ۹ تا ۱۷ باز است و ورود رایگان می‌شود.
Legitimate when: legal and administrative genres, older texts, quotation. These verbs are not errors, only heavy, and people use them freely in reference articles, so the scan reports them only when they pile up. In a blog post or a shop text change even a single one. گشتن/گردیدن meaning "turn, search" is ordinary.

#### fa-s02 مورد … قرار گرفتن and other swollen compounds – medium, strong at density
Why: مورد بررسی قرار گرفت, اقدام به … نمود, دارای … می‌باشد: four words for one verb.
Before: درخواست شما مورد بررسی قرار گرفت.
After: درخواست شما بررسی شد.
Legitimate when: fixed uses such as مورد حمله قرار گرفت, مورد انتقاد قرار گرفت, or a single مورد استفاده قرار گرفت in a long factual text.

#### fa-s03 توسط with a named agent – medium, strong at density
Why: a calque of "by". Keep the object first, mark it with را, and use the active verb: order and emphasis survive.
Before: جلد کتاب توسط یک دانشجوی گرافیک طراحی شده است.
After: جلد کتاب را یک دانشجوی گرافیک طراحی کرده است.
Legitimate when: legal texts and credits. A passive with no agent (منتشر شد) is native: leave it and do not make up an agent.

#### fa-s04 Action noun with an empty verb – strong when stacked
Why: انجام, صورت گرفتن, به عمل آوردن plus a noun hide the verb.
Before: پس از انجام بررسی مدارک، صدور کارت صورت می‌گیرد.
After: پس از بررسی مدارک، کارت صادر می‌شود.
Legitimate when: the noun is a term (صدور کارت as the name of a service).

#### fa-s05 Swollen prepositions – medium when repeated
Why: جهت, به منظور, در راستای, در خصوص, در رابطه با, بر روی for برای, دربارهٔ, روی.
Before: جهت دریافت کارت به طبقهٔ دوم مراجعه نمایید.
After: برای دریافت کارت به طبقهٔ دوم مراجعه کنید.
Legitimate when: signs and official letters; جهت meaning "direction".

#### fa-s06 یک as an English article – medium
Why: Persian uses a bare noun for a class and ـی for "some, a certain".
Before: این برنامه یک ابزار ساده برای نوشتن یک یادداشت است.
After: این برنامه ابزار ساده‌ای برای یادداشت‌نویسی است.
Legitimate when: the number one, speech (یه), or a first mention (یک روز، یک مرد…).

#### fa-s07 Redundant شما, ما and خود – weak-alone, medium at density
Why: the verb ending gives the person; "your" becomes خود again and again.
Before: شما می‌توانید سفارش خود را در حساب کاربری خود ببینید.
After: می‌توانید سفارشتان را در حساب کاربری ببینید.
Legitimate when: contrast, politeness, or an otherwise unclear subject.

#### fa-s08 "Can help you to" – medium
Why: می‌تواند به شما کمک کند تا wraps a plain statement in two layers.
Before: این جدول می‌تواند به شما کمک کند تا هزینه‌ها را مقایسه کنید.
After: با این جدول می‌توانید هزینه‌ها را مقایسه کنید.
Legitimate when: possibility is the claim (این دارو می‌تواند باعث سرگیجه شود). Never drop a hedge in medical, legal or scientific text.
Also, "allows you to": به کاربران اجازه می‌دهد تا, شما را قادر می‌سازد. Before: این کلید به راننده اجازه می‌دهد تا چراغ را از داخل خاموش کند.
After: راننده با این کلید می‌تواند چراغ را از داخل خاموش کند. (اجازه stays where permission is meant: قانون به مستأجر اجازه می‌دهد…)

#### fa-s09 Translated set phrases – strong
Why: وقتی نوبت به X می‌رسد, تفاوت بزرگی ایجاد می‌کند, پتانسیل خود را آزاد کنید, به سطح بعدی ببرید, در پایان روز for "ultimately".
Before: وقتی نوبت به قهوه می‌رسد، آسیاب تفاوت بزرگی ایجاد می‌کند.
After: آسیاب در قهوه خیلی اثر دارد.
Legitimate when: literal use (در پایان روز مغازه را می‌بندیم).
Also, پیشنهاد کردن for the "suggest" of evidence. In Persian only people propose. Before: داده‌ها پیشنهاد می‌کنند که مشتری‌ها عصر خرید می‌کنند.
After: از داده‌ها برمی‌آید که مشتری‌ها عصر خرید می‌کنند. (Not ثابت می‌کنند: the strength must not rise.)

#### fa-s10 را after the whole relative clause – medium in edited prose
Why: the object marker belongs to the noun, before که.
Before: فایلی که دیروز فرستادید را باز کردم.
After: فایلی را که دیروز فرستادید باز کردم.
Legitimate when: speech and chat, where late را is common. Linguists defend it; editors of standard prose still move it.

#### fa-s11 Participle left without its auxiliary – medium
Why: کرده و or نموده و followed by a finite verb in another tense.
Before: نویسنده متن را اصلاح کرده و برای ناشر فرستاد.
After: نویسنده متن را اصلاح کرد و برای ناشر فرستاد.
Legitimate when: both verbs share one auxiliary (اصلاح کرده و فرستاده است).

#### fa-s12 Long ezafe chain – medium
Why: four or more linked nouns; the link is usually unwritten, so the reader has to guess.
Before: بهبود کیفیت خدمات پشتیبانی مشتریان شرکت در دستور کار است.
After: شرکت در برنامه دارد کیفیت پشتیبانی مشتریان را بهتر کند.
Legitimate when: official names and titles.

#### fa-s13 Nested که and a stranded verb – medium
Before: مدیر مدرسه‌ای که در خیابانی که پارسال بازسازی شد قرار دارد استعفا داد.
After: مدیر مدرسه استعفا داد. مدرسه در خیابانی است که پارسال بازسازی شد.
Legitimate when: a single که clause, or literary prose in control of its length.

#### fa-s14 این امر as a hinge – medium
Why: turns the previous sentence into a noun to hang a new one on.
Before: برف همچنان می‌بارد. این امر باعث بسته ماندن جاده شده است.
After: برف همچنان می‌بارد و به همین دلیل جاده بسته مانده است.
Legitimate when: این موضوع points at a topic actually named. Keep the causal link.

#### fa-s15 Commentary tail – strong
Why: ، که نشان‌دهندهٔ … است or ، امری که بیانگر … attached to a finished fact.
Before: شهرداری دو پارک تازه ساخت، که نشان‌دهندهٔ تعهد آن به شهروندان است.
After: شهرداری دو پارک تازه ساخت.
Legitimate when: the tail gives a result (، که ترافیک را کم کرد) or interprets data.
Also, the tail ending in a verb: ، که اهمیت … را نشان می‌دهد, ، که تعهد … را برجسته می‌کند. Before: موزه جمعه‌ها رایگان شد، که اهمیت فرهنگ را برای شهر نشان می‌دهد.
After: موزه جمعه‌ها رایگان شد.

#### fa-s16 Plural after a numeral – strong (error)
Before: پنج کتاب‌ها را پس دادم.
After: پنج کتاب را پس دادم.
Legitimate when: names of known groups. In چهار تا از کتاب‌ها the plural is right.

#### fa-s17 Decision with nobody behind it – weak-alone
Why: تصمیم شکل گرفت, نیاز احساس شد, فرهنگ سازمان تغییر کرد. An abstract noun acts just where the reader wants to know who did.
Before: هیئت‌مدیره شنبه جلسه داشت و تصمیم به بستن استخر شکل گرفت.
After: هیئت‌مدیره شنبه تصمیم گرفت استخر را ببندد.
Legitimate when: the system really acts (سرور درخواست را رد می‌کند), the wording is conventional, or the text does not say who. Then ask; do not supply ما or شما.

#### fa-s18 Dressed-up است – medium
Why: به‌عنوان … عمل می‌کند, به شمار می‌رود, محسوب می‌شود for a plain "is". The first is a calque of "serves as".
Before: زیرزمین به‌عنوان کارگاه انجمن عمل می‌کند و دو دستگاه خراطی را در خود جای داده است.
After: زیرزمین کارگاه انجمن است و دو دستگاه خراطی دارد.
Legitimate when: a temporary role, or a classification (این کار تخلف محسوب می‌شود). محسوب می‌شود is common in human reference prose: one or two are nothing.

#### fa-s19 Stacked hedges – medium
Why: ممکن است احتمالاً, شاید بتوان گفت که احتمال دارد: several qualifiers on one claim. Keep one of the same strength. Removing all of them changes the claim.
Before: ممکن است احتمالاً نشتی از پشت‌بام شروع شده باشد.
After: ممکن است نشتی از پشت‌بام شروع شده باشد.
Legitimate when: each hedge covers a different thing. Scientific, legal and medical caution stays.

#### fa-s20 Range without a scale – weak-alone
Why: از … گرفته تا … joins two things with nothing between them, to sound wide.
Before: این موزه همه‌چیز دارد، از سفال باستانی گرفته تا دوچرخه‌های امروزی.
After: این موزه سفال باستانی، دوچرخه‌های امروزی و چیزهای دیگر دارد.
Legitimate when: a real scale or route, or one colourful range in an essay. The form itself is old and native; the tell is one in every section.

### Rhythm and structure

#### fa-r01 Repeated paragraph connectors – strong when stacked
Why: همچنین, علاوه بر این, از سوی دیگر at the head of consecutive paragraphs.
Before: قیمت کم شد. همچنین ارسال رایگان شد. علاوه بر این، پشتیبانی تلفنی راه افتاد.
After: قیمت کم شد، ارسال رایگان شد و پشتیبانی تلفنی هم راه افتاد.
Legitimate when: now and then in a long text. Keep اما, ولی, چون when they carry the logic.

#### fa-r02 نه تنها … بلکه – weak-alone, strong from two
Why: an old and respectable form; the tell is repetition, along with فقط یک X نیست، Y است.
Before: این دوچرخه نه تنها سبک است، بلکه ارزان هم هست.
After: این دوچرخه سبک و ارزان است.
Legitimate when: one meaningful escalation, or a real correction.

#### fa-r03 Rhythmic triads – weak-alone
Before: تیم ما با تلاش، کوشش و پشتکار کار را تمام کرد.
After: تیم ما با پشتکار کار را تمام کرد.
Legitimate when: three distinct items. Pairs of synonyms are an old device of Persian prose; leave them in literary or ceremonial text.

#### fa-r04 Audience and condition at the end – medium
Why: greeting, background, news, and only in the last line whom it concerns. People do this too, so it is a repair for the reader and not a sign of anything. It helps in every genre, above all in notices and channel posts.
Before: ثبت‌نام دوره از فردا شروع می‌شود و ظرفیت محدود است. این اطلاعیه فقط برای دانشجویان ترم اول است.
After: این اطلاعیه فقط برای دانشجویان ترم اول است: ثبت‌نام دوره از فردا شروع می‌شود و ظرفیت محدود است.
Legitimate when: a story, or a delay with a purpose. A greeting stays first.
Also, a reply that explains everything and decides last. Before: همان‌طور که می‌دانید قرار بود منتظر بازرسی بمانیم. بازرس دوشنبه آمد و سیم‌کشی را تأیید کرد. پس بله، جمعه می‌توانید اسباب‌کشی کنید.
After: بله، جمعه می‌توانید اسباب‌کشی کنید. بازرس دوشنبه آمد و سیم‌کشی را تأیید کرد.

#### fa-r05 Article scaffolding – medium
Why: در این مقاله قصد داریم, با ما همراه باشید, آیا تا به حال فکر کرده‌اید. Human-written Persian web articles use it too; it is still padding.
Before: در این مقاله قصد داریم روش شستن فرش را بررسی کنیم. با ما همراه باشید.
After: فرش را این‌طور بشویید:
Legitimate when: an abstract, or a long document that needs a map.
Also, invitations and "whoever you are" openers: بیایید نگاهی بیندازیم به, در ادامه به بررسی … می‌پردازیم, چه تازه‌کار باشید چه حرفه‌ای. Before: چه تازه‌کار باشید و چه حرفه‌ای، آفت گلدان دردسر دارد. بیایید نگاهی به راه‌حل بیندازیم: برگ‌ها را با آب صابون بشویید.
After: آفت گلدان دردسر دارد. برگ‌ها را با آب صابون بشویید.

#### fa-r06 Formula ending – strong
Why: در نهایت می‌توان نتیجه گرفت که, آیندهٔ روشنی در انتظار … است.
Before: در نهایت می‌توان نتیجه گرفت که آموزش زبان آیندهٔ روشنی دارد.
After: (cut; end on the last concrete point)
Legitimate when: a paper whose conclusion says something new.
Also, به‌طور کلی می‌توان گفت, در پایان به یاد داشته باشید, با این حال امید می‌رود که. Before: چادر سبک‌تر گران‌تر است. به‌طور کلی می‌توان گفت انتخاب چادر یعنی پیدا کردن تعادل میان وزن و قیمت.
After: چادر سبک‌تر گران‌تر است.
A plain در مجموع or در نهایت in front of a real decision or result is ordinary Persian.

#### fa-r07 Broken rhythm – weak-alone
Why: a long chain of و clauses, or a stack of fragments for effect.
Before: در زد و وارد شد و نشست و چای خواست و چیزی نگفت.
After: در زد و وارد شد. نشست، چای خواست و چیزی نگفت.
Legitimate when: storytelling, where the chain is a voice.
Also, fragments for suspense. Before: بدون هشدار. بدون ایمیل. فقط یک حساب بسته.
After: حساب بدون هشدار و بدون ایمیل بسته شد.

#### fa-r08 Staged denial – strong
Why: مسئله X نیست، مسئله Y است; سؤال این نیست که …; دیگر یک X نیست، به Y تبدیل شده. The first half denies what nobody claimed, so that the second feels like a discovery.
Before: این دیگر یک نانوایی نیست؛ به نمادی از محله تبدیل شده. هر روز ساعت ۶ باز می‌کند.
After: این نانوایی نمادی از محله شده و هر روز ساعت ۶ باز می‌کند.
Legitimate when: a real misunderstanding is corrected (هزینه برای هر نفر است، نه هر حساب), or in debate and speech.
Also, a countdown of denials. Before: قیمت نبود. منو نبود. سروصدا بود که مشتری‌ها را فراری داد.
After: مشتری‌ها را سروصدا فراری داد، نه قیمت یا منو.

#### fa-r09 Quotable closer – strong
Why: the paragraph ends on a maxim or a stated moral that repeats the point in grander words. Delete it; a rewritten maxim is still a maxim.
Before: سطل‌ها را نزدیک در گذاشتیم و زباله نصف شد. تغییرات کوچک، نتایج بزرگ.
After: سطل‌ها را نزدیک در گذاشتیم و زباله نصف شد.
Legitimate when: the line adds something, or a columnist always ends so. A proverb or a line of verse at the end is an old Persian habit: leave the author's own.
Also, the lesson spelled out. Before: به آخرین قطار نرسیدم و پیاده برگشتم. درس این ماجرا؟ همیشه برنامهٔ قطارها را نگاه کنید.
After: به آخرین قطار نرسیدم و پیاده برگشتم.

#### fa-r10 Despite-the-challenges formula – medium
Why: vague trouble balanced by vague success: با وجود این چالش‌ها، … همچنان, مسیر پیش رو هموار نیست، اما.
Before: این بازار با چالش‌هایی مانند جای پارک روبه‌روست. با وجود این چالش‌ها، همچنان محبوب است.
After: این بازار همچنان محبوب است، ولی جای پارک کم دارد.
Legitimate when: both sides are concrete. Keep every real limitation and the author's verdict.

#### fa-r11 Staged reveal and bridge question – medium
Why: نتیجه؟, نکته همین‌جاست, اما این برای شما چه معنایی دارد؟ only announce the next sentence.
Before: مجوز رایگان است. مشکل؟ هر سال باید دستی تمدیدش کنید.
After: مجوز رایگان است، ولی هر سال باید دستی تمدیدش کنید.
Legitimate when: an FAQ, an interview, teaching, speech, or a question the piece works to answer. Leave an open question open.

#### fa-r12 Same skeleton everywhere – medium
Why: every section runs background, challenges, outlook, or definition, benefits, drawbacks, at the same length; or a paragraph says one thing in four ways. Delete the wrap-ups and merge what shares a point. Lengths need not vary for their own sake.
Before: پشتیبان‌گیری مهم است. از دست رفتن داده‌ها دردناک است. بدون نسخهٔ دوم، کارتان در خطر است. باید از فایل‌ها محافظت کرد.
After: بدون نسخهٔ پشتیبان ممکن است کارتان از دست برود.
Legitimate when: reference pages, listings, teaching. In a light edit name the problem and keep the order. If a paragraph shrinks to one sentence, tell the author that was all it said.

#### fa-r13 Generic call for comments – medium
Why: نظر شما چیست؟ در کامنت‌ها بنویسید fits any post.
Before: این‌طور زمان بسته‌بندی را به ۹ دقیقه رساندیم. نظر شما چیست؟ در کامنت‌ها با ما به اشتراک بگذارید!
After: این‌طور زمان بسته‌بندی را به ۹ دقیقه رساندیم.
Legitimate when: the author wants a particular answer, or a call to action was asked for. Then make it specific.

### Register

#### fa-g01 Formal and spoken forms mixed by accident – strong
Why: می‌باشد beside میشه, or شما with a singular verb. No single speaker is behind it.
Before: ارسال رایگان می‌باشد و سفارشتون فردا می‌رسه.
After: ارسال رایگانه و سفارشتون فردا می‌رسه.
Legitimate when: dialogue inside formal narration, or irony. Decide which level dominates and move the outliers.

#### fa-g03 Assistant voice left in the text – strong
Why: سؤال بسیار خوبی است, حتماً! در ادامه…, امیدوارم مفید بوده باشد, unfilled brackets.
Before: حتماً! در ادامه متن آگهی را می‌بینید: دوچرخهٔ دست‌دوم، سالم، ۲۶ اینچ. امیدوارم مفید باشد.
After: دوچرخهٔ دست‌دوم، سالم، ۲۶ اینچ.
Legitimate when: a real reply between people.
Also, offers and praise of the question: اگر سؤالی داشتید بپرسید, نکتهٔ بسیار خوبی را مطرح کردید, این نسخهٔ بازنویسی‌شده است. Before: نکتهٔ بسیار خوبی را مطرح کردید و نگرانی‌تان کاملاً قابل درک است. سفارش‌های بالای ۵۰۰ هزار تومان ارسال رایگان دارند.
After: سفارش‌های بالای ۵۰۰ هزار تومان ارسال رایگان دارند. (A complaint or bad news still deserves one specific sentence of acknowledgement.)

#### fa-g04 Loanword balance – weak-alone
Why: two faults: translating دیپلوی or کش for developers, and stacking business English for a general reader.
Before: برای بوست کردن سیل، کانتنت خود را اپتیمایز کنید.
After: برای فروش بیشتر، محتوایتان را بهینه کنید.
Legitimate when: the audience uses the term. Repeat a technical term as often as needed.

#### fa-g05 Politeness stacked – medium
Before: لطفاً فرم را پر کنید و لطفاً کد ملی را وارد کنید و لطفاً دکمهٔ ارسال را بزنید.
After: لطفاً فرم را پر کنید، کد ملی را وارد کنید و دکمهٔ ارسال را بزنید.
Legitimate when: ceremonial letters, condolences, invitations. Keep one instance of each formula, not zero.

#### fa-g06 Performed candour – medium
Why: صادقانه بگویم, واقعیت این است که, بیایید روراست باشیم, حقیقت تلخ announce frankness. If deleting the phrase loses nothing, it was a pose.
Before: صادقانه بگویم، سری اول شمع‌ها کند فروش رفت.
After: سری اول شمع‌ها کند فروش رفت.
Legitimate when: a real disclosure follows, or it is the author's way of talking. راستش in a personal post stays. واقعیت این است که is common in columns: act when it repeats.

#### fa-g07 Knowledge-gap filler – strong
Why: a cutoff notice, or a guess covering a gap: اطلاعات دقیقی در دسترس نیست، اما احتمالاً …, تا جایی که اطلاعات من به‌روز است.
Before: جزئیات زیادی در دسترس نیست، اما احتمالاً در خانواده‌ای هنرمند بزرگ شده است. او کارگاه را در سال ۱۳۸۷ باز کرد.
After: او کارگاه را در سال ۱۳۸۷ باز کرد. (Tell the author the guess was cut.)
Legitimate when: a researcher or reporter states a real limit of the evidence.

### Formatting

#### fa-f01 Bold label, colon, restatement – medium
Before: **سرعت:** سرعت برنامه بالاست. **امنیت:** امنیت برنامه بالاست.
After: برنامه سریع و امن است.
Legitimate when: a reference list with distinct content. Emoji in headings go; one at the end of a personal message is the author's.

#### fa-f02 Em dash as a joint – weak-alone
Why: Persian has a dash for asides and dialogue turns; dense English-style dashes read as translated.
Before: موزه — که سال‌ها بسته بود — دوباره باز شد — رایگان.
After: موزه، که سال‌ها بسته بود، دوباره باز شد؛ ورود هم رایگان است.
Legitimate when: dialogue lines, one pair around an aside.

#### fa-f03 Bold scattered through prose – weak-alone
Before: این طرح به **هر خانه** یک سطل می‌دهد و **دوشنبه‌ها** زباله را **رایگان** می‌برد.
After: این طرح به هر خانه یک سطل می‌دهد و دوشنبه‌ها زباله را رایگان می‌برد.
Legitimate when: defined terms, interface labels, warnings, or one key phrase per section on a page people scan.

#### fa-f04 Decorated or stock headings – weak-alone
Why: an emoji in the heading, راهنمای جامع, هر آنچه باید بدانید, سخن پایانی fit any page; so does a first sentence that repeats the heading.
Before: ## 🚀 راهنمای جامع شستن فرش
After: ## شستن فرش
Legitimate when: the site titles all its pages this way, or the author marked the heading as a search phrase. جمع‌بندی over a section that decides something is fine.

## Word and phrase list

Tier 1: change on sight outside official and quoted text. Tier 2: change when it repeats or adds nothing.

| Word / phrase | Plainer | Tier |
|---|---|---|
| می‌باشد / می‌باشند | است / هستند | 1 |
| می‌گردد, گردید | می‌شود, شد | 1 |
| نمود, می‌نماید | کرد, می‌کند | 1 |
| شایان ذکر است, لازم به ذکر است | cut | 1 |
| در دنیای پرشتاب امروز, در عصر دیجیتال | cut | 1 |
| نقش بسزایی ایفا می‌کند | say what it does | 1 |
| از اهمیت ویژه‌ای برخوردار است, حائز اهمیت است | مهم است | 1 |
| پتانسیل خود را آزاد کنید | cut | 1 |
| به سطح بعدی ببرید | بهتر کنید | 1 |
| امیدوارم این مطلب مفید بوده باشد | cut | 1 |
| در نهایت می‌توان نتیجه گرفت که | cut | 1 |
| حقیقت این است که, نکتهٔ جالب اینجاست که | cut | 1 |
| گردیده است, نموده است | شده است, کرده است | 1 |
| مبادرت ورزید, به انجام رساند | کرد, انجام داد | 1 |
| تحولی شگرف, میراثی ماندگار | say what changed | 1 |
| اگر سؤالی داشتید بپرسید (at the end of an article) | cut | 1 |
| جهت, به منظور, در راستای | برای | 2 |
| با عنایت به | با توجه به | 2 |
| مضاف بر این, افزون بر این | هم, or cut | 2 |
| در باب | دربارهٔ | 2 |
| نیز, when it sits in every sentence | هم | 2 |
| در خصوص, در رابطه با | دربارهٔ | 2 |
| بر روی | روی | 2 |
| توسط | active, with را | 2 |
| مورد بررسی قرار گرفت | بررسی شد | 2 |
| دارای … است, از … برخوردار است | … دارد | 2 |
| اقدام به … کردن | the verb | 2 |
| طیف گسترده‌ای از | انواع, چند | 2 |
| ارائه دادن | دادن, داشتن, or the actual verb | 2 |
| راهکار, رویکرد, بستر | راه, روش, name the thing | 2 |
| جامع, نوین, پویا | cut or specify | 2 |
| کلیدی, حیاتی, محوری | مهم, or why | 2 |
| ارتقا دادن, بهبود بخشیدن | بهتر کردن | 2 |
| بی‌نظیر, خیره‌کننده, منحصربه‌فرد | the detail | 2 |
| همچنین, علاوه بر این | هم, و, or cut | 2 |
| در واقع, به عبارت دیگر | cut if nothing is restated | 2 |
| قطعاً, بی‌شک, کاملاً | cut if the claim stays the same | 2 |
| این امر | و, or the noun | 2 |
| به شما کمک می‌کند تا | the verb | 2 |
| بایستی, می‌بایست | باید | 2 |
| نقطهٔ عطف, سنگ بنا | the change itself | 2 |
| نفس‌گیر, شگفت‌انگیز, حیرت‌انگیز, بی‌بدیل | the detail | 2 |
| غنی (فرهنگ، تاریخ، تجربه), دنیایی از | the detail | 2 |
| زیرساخت, چشم‌انداز (figurative) | name the thing, وضعیت | 2 |
| بنیادین, هدفمند, ظرفیت‌سازی | cut or specify | 2 |
| به‌عنوان … عمل می‌کند | است | 2 |
| به شمار می‌رود, محسوب می‌شود | است | 2 |
| اجازه می‌دهد تا, قادر می‌سازد | می‌تواند, with the person as subject | 2 |
| بسیاری بر این باورند, صاحب‌نظران | who, if the text says | 2 |

## Typography and orthography

Points marked (A) follow the Academy's orthography.

- **Half-space, U+200C.** After می and نمی, always (A). Before تر and ترین, except بهتر, بیشتر, کمتر, مهتر, کهتر (A). After final silent ه: خانه‌ها, خانه‌ای, خسته‌ام (A). After د ذ ر ز ژ و ا no half-space is needed, because these letters do not join.
- **Plural ها.** Joined or with a half-space are both correct (کتابها / کتاب‌ها); the Academy recommends the separate form, and requires it after silent ه, foreign words and proper names (A). Repair the inconsistency, not the style.
- **Never delete U+200C in a clean-up.** Remove only a doubled one, or one next to a space or a punctuation mark.
- **Letters.** ی U+06CC, not ي U+064A or ى U+0649; ک U+06A9, not ك U+0643; ه or ت, not ة. Quoted Arabic, Quranic text and Arabic titles keep Arabic letters.
- **Ezafe after silent ه.** The Academy writes the small ye: خانهٔ ما (A). خانه‌ی ما is widespread in good books and blogs. One of them throughout; with no mark at all the phrase can be ambiguous.
- **Hamza.** مسئله, مسئول, هیئت, جرئت (A); مسأله and هیأت are older variants. رؤیا, مؤسسه, تأثیر.
- **Tanvin** is written where it is pronounced: واقعاً, لطفاً (A).
- **Quotation marks.** « ». Straight quotes are common online but are not the edited form.
- **Marks.** ، ؛ ؟ and not , ; ?. The full stop and colon are shared. No space before, one after. No comma is needed before the last و of a list; one that prevents misreading is fine.
- **Digits.** ۰–۹ (U+06F0–06F9), not the Arabic set (٤ ٥ ٦ look different from ۴ ۵ ۶). Latin digits in code, versions, URLs and wherever the publication uses them. One system per context.
- **Separators.** Decimal ٫ (۳٫۵), with / still common by hand; thousands ٬ (۱٬۲۵۰٬۰۰۰). Percent: ۲۰٪ or ۲۰ درصد.
- **Dates.** Day, month, year: ۴ دی ۱۴۰۵, ۲۵ دسامبر ۲۰۲۶. Do not convert calendars unasked.
- **Currency.** Unit after the number: ۲۵۰ هزار تومان. One تومان is ten ریال; never swap.
- **Latin terms.** The owner's spelling, with a normal space on both sides.
- **Headings.** No final full stop.
- **Emphasis.** Slanted type suits Persian badly; use guillemets or bold, sparingly.

Two checks to do by eye, because they need counting: Persian and Latin digits in the same prose, and both ه‌ی and هٔ in one text. Report the minority form.

## Register notes

- **Address.** شما with a plural verb is the default for sites, business and strangers; تو is intimate or a deliberate brand voice. Keep the author's choice.
- **Spoken spelling** (میشه, نمی‌خوام, رو, اینا, ـشون) is a register, not a mistake. The half-space can be made consistent; the forms stay.
- **Lengthened letters, repeated marks and closing emoji** in personal messages belong to the writer. Do not add them to anything.
- **Varieties.** This file covers Iranian Persian. Dari has its own standard words (پوهنتون, موتر, شفاخانه) and month names (حمل, ثور): do not "correct" it. Tajik is written in Cyrillic and is not covered.
- **Poetry, proverbs and Quranic phrases** may be quoted without marks. Check before editing.

## Frozen words

- **Negation:** نه, نیست (all persons), ندارد, any verb with نمی‌, نباید, نشده, نکنید, هیچ, هرگز, بدون
- **Hedges:** شاید, ممکن است, احتمالاً, احتمال, ظاهراً, گویا, به نظر, معمولاً, گاهی, اغلب, تقریباً, حدود, می‌تواند
- **Limits and conditions:** فقط, تنها (as "only"), حداقل, حداکثر, دست‌کم, مگر, به شرط, به‌جز, اگر, تا before a number

تنها and تا have other meanings, so the script does not count them: check them by eye.

## Do not over-correct

- **Making a message formal.** بچه‌ها فردا جلسه نداریم دیگه must not become به اطلاع می‌رساند جلسه برگزار نمی‌گردد. When in doubt, keep the lower register.
- **Cutting all courtesy.** One لطفاً, one ممنون and a greeting stay.
- **Adding warmth.** Slang, a joke or a rhetorical question dropped into neutral prose is a new fault, and so is switching between book and spoken forms inside a paragraph on purpose.
- **Smoothing out a mind at work.** An aside, an unfinished thought or a contradiction the writer is aware of stays.
- **Banning the passive.** منتشر شد, ساخته شد with no agent are native.
- **Banning inanimate subjects.** داده‌ها نشان می‌دهد is ordinary Persian, and so is a singular verb with an inanimate plural (قیمت‌ها بالا رفت).
- **Purging Arabic-derived words,** or adding more to raise the tone. They are Persian.
- **Forcing one house spelling** on a text that is consistent: کتابها, خانه‌ی ما and آنها are all in use.
- **Deleting position markers.** به نظرم, شاید, مطمئن نیستم are the author's stance.
- **Splitting every long sentence.** A verb-final sentence of 25 words can be perfectly clear.
