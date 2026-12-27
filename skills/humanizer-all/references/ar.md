# Arabic (ar)

Norms checked against published Arabic style guides and academy rulings. Scan rules tested on about 500,000 words of human-written text.

Main body: Modern Standard Arabic (MSA, الفصحى). Egyptian and Levantine have
their own group (D) and register notes. Decide which of the three you are
editing before touching a word, and tell the scanner:
`scan.py --lang ar --variant msa | eg | lev`. The switch turns off rules meant
for the other varieties; for example, «25 دولار» is an error in MSA and normal
in Egyptian. Without the switch the scanner assumes MSA, which misreports
dialect text.
Mixed MSA and dialect: scan once per variety and judge each passage by its own.

## What is specific to this language

- **The main tell is English syntax in correct Arabic.** Each sentence parses; together they read like a localisation file: «الموقع الخاص بك»، «قم بالنقر»، «بشكل فعّال».
- **Verbs dissolve into nouns.** Drafts use a light verb plus a verbal noun (تم إرسال، قام بإرسال) where Arabic has one verb or a real passive (أُرسل).
- **Verb-first order is a normal default** in MSA narration and news. A page with none reads translated.
- **Coordination works through و.** Long sentences chained with و and ف are native, not a fault.
- **Two sorts of padding meet:** translated marketing («إطلاق العنان») and home-grown officialese («تجدر الإشارة إلى أن»). People write the second too; it is still padding.
- **Numbers govern their noun.** 3–10 take a genitive plural and reversed gender, 11–99 an accusative singular (15 يومًا).
- **MSA is a choice, not a neutral default.** A chat reply or a Cairo ad in stiff MSA has the wrong voice; an official notice in dialect is equally wrong.
- **Dialects have no official spelling.** "Correcting" them into MSA is damage, not proofreading.
- **Religious and courtesy formulas are living language.** «السلام عليكم»، «إن شاء الله»، «تحية طيبة وبعد» are not filler. Neither add nor delete them on your own initiative.

## Patterns

**strong** = fix on sight; **medium** = fix when it repeats or carries nothing;
**weak-alone** = act only beside other problems. "Also" lines are variants with
their own repair.

For a doubtful sentence: cut it and see whether the reader loses anything; put
another product or town in it and see whether it still fits; say it to a
colleague and write down what came out.

### A. Calques and light verbs

### A1. تم / يتم + verbal noun (medium; strong when repeated)
Copies "was done". Arabic has the active verb and a one-word passive.
Before: تم نقل المكتب إلى الطابق الثاني، وتم إبلاغ الموظفين، وسيتم تركيب الهواتف غدًا.
After: نُقل المكتب إلى الطابق الثاني وأُبلغ الموظفون، وستُركَّب الهواتف غدًا.
Legitimate when: completion is the point («تم الدفع» on a receipt), or the short passive would be misread. Never name an actor the source does not name.

### A2. قام بـ / قم بـ + verbal noun (medium; the imperative strong)
The action already has a verb. In interfaces «قم بـ» is a localisation habit.
Before: يقوم التطبيق بحفظ المسودة كل دقيقة. لاستعادتها، قم بفتح السجل.
After: يحفظ التطبيق المسودة كل دقيقة. لاستعادتها، افتح السجل.
Legitimate when: قام means rise or carry out a duty («قام بواجبه»، «قام بدور البطولة»).
Also, إجراء or أجرى before a noun that has its own verb. Before: أجرى الفريق مراجعة للعقود. After: راجع الفريق العقود. (إجراء عملية جراحية and إجراء انتخابات are fixed phrases.)

### A3. بشكل / بصورة / بطريقة + adjective (medium)
A mechanical -ly. Arabic prefers a cognate accusative, a حال, a بـ phrase or a more exact verb.
Before: ارتفعت الأسعار بشكل كبير وتغيّر الطلب بشكل سريع.
After: ارتفعت الأسعار كثيرًا وتغيّر الطلب سريعًا.
Legitimate when: no short adverb exists («بشكل غير مباشر»), or it means shape. One per page is ordinary.

### A4. الخاص بك / الخاصة بنا for possession (strong)
"Your account" needs only a suffix.
Before: أدخل كلمة المرور الخاصة بك للوصول إلى الملفات الخاصة بك.
After: أدخل كلمة مرورك للوصول إلى ملفاتك.
Legitimate when: خاص means private or reserved («مدخل خاص بالموظفين»), a suffix cannot attach (brand names, long compounds), or two owners must be told apart.
Also, الخاص بـ or المتعلق بـ between two nouns that need only a construct. Before: اطلع على السياسة الخاصة بالشركة. After: اطلع على سياسة الشركة.

### A5. Two nouns sharing one genitive (weak-alone)
Before: يتولى الفريق تصميم وتطوير الموقع.
After: يتولى الفريق تصميم الموقع وتطويره.
Legitimate when: almost always acceptable. The After is the more eloquent form, but the Before is accepted by modern authorities and common in newspapers. Leave official names alone, and long chains where the pronoun turns unclear.

### A6. من خلال for every "by / through / via" (medium)
Instrument is usually بـ, sometimes عبر or عن طريق, often just another verb.
Before: خفّضت الشركة النفقات من خلال إغلاق فرعين.
After: خفّضت الشركة النفقات بإغلاق فرعين.
Legitimate when: something is seen or reached through something else («من خلال النافذة»، «من خلال عملي معهم»).

### A7. يتيح لك / يمكّنك من / يجعل من السهل (medium; strong when stacked)
"Allows you to", "makes it easy to". When every line opens this way it is an English feature list.
Before: يتيح لك البرنامج إمكانية البحث في الفواتير، ويجعل من السهل العثور على أي عميل.
After: يمكنك البحث في الفواتير داخل البرنامج والعثور على أي عميل بسهولة.
Legitimate when: permission or access is the point («تتيح الباقة المدفوعة تصدير البيانات»).

### A8. كـ for "as" (weak-alone)
Conservative editors prefer بصفتي، بوصفه or a plain حال; modern usage accepts كـ.
Before: كشركة ناشئة، نعتمد على العمل عن بُعد.
After: نحن شركة ناشئة ونعتمد على العمل عن بُعد.
Legitimate when: nearly always inside a sentence («يعمل كمهندس»). The opener «كـ…، نحن…» is the part worth fixing.

### A9. كلما … كلما … (strong in MSA)
"The more… the more…" with كلما said twice. In MSA it opens the first clause only.
Before: كلما زاد عدد الزوار، كلما طال الانتظار.
After: كلما زاد عدد الزوار طال الانتظار.
Legitimate when: dialect, quotation, or two separate كلما clauses.

### A10. Imported images (strong)
Images found mainly in translated copy: «إطلاق العنان لإمكاناتك»، «التنقل في التحديات»، «المشهد الرقمي»، «نسيج غني»، «دعونا نتعمق»، «في نهاية اليوم» for "ultimately".
Before: أطلق العنان لإمكانات متجرك في المشهد الرقمي: أضف منتجاتك واستقبل الطلبات عبر الإنترنت.
After: أضف منتجات متجرك واستقبل الطلبات عبر الإنترنت.
Legitimate when: naturalised («خارطة طريق» in politics) or literal («في نهاية اليوم أُغلقت الصناديق»). «أطلق العنان لخياله» is an old native idiom; only the marketing object is a calque.
Also, "changes the way you" and "redefines". Before: يغيّر الموقد الطريقة التي تطبخ بها: يصل إلى حرارته في دقيقة. After: يصل الموقد إلى حرارته في دقيقة.

### A11. Noun padding: عملية، القيام، إمكانية، مسألة، من أجل (medium)
Before: تستغرق عملية مراجعة الطلب ثلاثة أيام من أجل التأكد من صحة البيانات.
After: تستغرق مراجعة الطلب ثلاثة أيام للتأكد من صحة البيانات.
Legitimate when: عملية is a real term (عملية جراحية، عملية حسابية).

### A12. هناك العديد من / مجموعة واسعة من (medium)
"There are many", "a wide range of".
Before: هناك العديد من الأسباب التي تدفع الناس إلى تأجيل الفحص.
After: يؤجل الناس الفحص لأسباب كثيرة.
Legitimate when: هناك is a place, or existence is the news («هناك خطأ في الفاتورة»).
Also, counting the factors instead of naming them. Before: هناك عدة عوامل يجب مراعاتها عند اختيار القفل، أهمها الوزن والمتانة. After: أهم ما يُراعى عند اختيار القفل وزنه ومتانته.

### A13. يعمل على / يسهم في + تحسين، تعزيز، تطوير (medium when repeated)
"Works to improve", "contributes to enhancing": two words stand in front of the verb.
Before: يعمل المرشّح على تحسين طعم الماء، كما يعمل على تقليل الرواسب.
After: يحسّن المرشّح طعم الماء ويقلّل الرواسب.
Legitimate when: the effort has no result yet («يعمل الفريق على إصلاح العطل»). «يسهم في» and «يساعد على» claim a partial effect: thin out the rest, but keep them.

### A14. واحد من أهم / واحدة من أكثر for "one of the most" (weak-alone)
من plus the superlative already says it.
Before: طنجة واحدة من أكثر المدن ازدحامًا في أغسطس.
After: طنجة من أكثر المدن ازدحامًا في أغسطس.
Legitimate when: the count matters («واحد من المتهمين الثلاثة»). «أحد أهم» is good Arabic.

### A15. أكثر + noun where one word exists (weak-alone)
Before: أصبح التسجيل أكثر سهولة وأكثر سرعة.
After: أصبح التسجيل أسهل وأسرع.
Legitimate when: no natural elative exists («أكثر استقرارًا»، «أكثر اعتمادًا على») or two qualities of one thing are compared.

### B. Syntax and reference

### B1. Every sentence starts with its subject (medium)
Before: البلدية أغلقت الشارع صباح الأحد. السكان اشتكوا من الضجيج. المقاول وعد بإنهاء العمل قريبًا.
After: أغلقت البلدية الشارع صباح الأحد. واشتكى السكان من الضجيج، ووعد المقاول بإنهاء العمل قريبًا.
Legitimate when: headlines, captions, definitions, contrast («أما المقاول فـ…»), interface text. Join with و when the source shows only sequence: ف would claim that one event caused the next.

### B2. Repeated يُعدّ / يُعتبر / إنّ frames (medium)
A copula English needs and Arabic does not. «يُعتبر» also blurs a fact into an opinion.
Before: يُعتبر النوم عاملًا مهمًا. ويُعد السهر سببًا للتعب. ويُعتبر الضوء مشكلة أخرى.
After: النوم مهم، والسهر يُتعب، والضوء مشكلة أخرى.
Legitimate when: someone does consider or classify («يعتبره القانون مخالفة»), or إنّ answers a doubt.
Also, an observer nobody needs: يُلاحظ أن، يتضح أن، يتجلى ذلك في. Before: يتضح من الجدول أن الإيجارات ارتفعت. After: ارتفعت الإيجارات، كما يبيّن الجدول. Keep the source of the finding.

### B3. Passive with من قِبل + a named actor (medium)
The actor is known, so the passive does nothing.
Before: كُتب التقرير من قِبل لجنة مستقلة.
After: كتبت التقرير لجنة مستقلة.
Legitimate when: legal drafting, or the person acted upon is the topic («أُوقف الصحفي من قِبل…»).

### B4. Subject pronouns the verb already carries (medium)
Before: نحن نختبر كل جهاز، ونحن نشحنه خلال يومين.
After: نختبر كل جهاز ونشحنه خلال يومين.
Legitimate when: contrast or emphasis («أنا دفعت، لا هو»), dialect, nominal sentences.

### B5. Repeating the noun instead of using the verb ending (medium)
Before: وصلت الباحثة إلى القرية في مايو. الباحثة أقامت هناك شهرين. الباحثة سجّلت أربعين حكاية.
After: وصلت الباحثة إلى القرية في مايو، وأقامت هناك شهرين وسجّلت أربعين حكاية.
Legitimate when: two possible referents, legal text, or a defined term. A clear repetition beats an ambiguous pronoun.

### B6. Cycling synonyms for one thing (medium)
The reader starts looking for three organisations.
Before: أعلنت الشركة أرباحها. وقالت المؤسسة إن الكيان سيتوسع.
After: أعلنت الشركة أرباحها، وقالت إنها ستتوسع.
Legitimate when: the words mean different things (مرض / عَرَض). If you cannot tell whether they are the same entity, ask.

### B7. مما يعكس / مما يؤكد tails (medium)
A clause hung on the end that comments instead of informing.
Before: افتتحت المكتبة قاعة للأطفال، مما يعكس التزامها بدعم الثقافة.
After: افتتحت المكتبة قاعة للأطفال.
Legitimate when: مما states a real consequence («تعطّل المحرك، مما أخّر الرحلة ساعتين»). A consequence is a fact: keep it.
Also, a tail that recommends. Before: الفندق على بُعد خطوات من المحطة، مما يجعله خيارًا مثاليًا للمسافرين. After: الفندق على بُعد خطوات من المحطة.
Also, حيث as all-purpose glue. Before: يغلق المتجر مبكرًا، حيث إن العمال قليلون. After: يغلق المتجر مبكرًا لأن العمال قليلون. (حيث for a place is right.)

### B8. English lists «أ، ب، وج» (weak-alone)
Arabic repeats و before every item. Whether a comma also stands there («أ، وب، وج») is house style.
Before: يبيع المحل الخبز، الجبن، والزيتون.
After: يبيع المحل الخبز والجبن والزيتون.
Legitimate when: long items with their own و, tables, tags.

### B9. Number agreement (strong in MSA)
Not stylistic: an error readers notice at once.
Before: اشترك في الدورة 15 طلاب، وبقي 3 مقعد.
After: اشترك في الدورة 15 طالبًا، وبقيت 3 مقاعد.
Legitimate when: tables, price labels and unit symbols («15 كم»), and dialect.

### B10. Chains of nouns that bury the event (medium)
Four or more nouns in a row, and the news arrives last.
Before: أدى تأخر إنجاز أعمال استبدال أنابيب الحي إلى انقطاع الماء.
After: انقطع الماء لأن استبدال أنابيب الحي تأخر.
Legitimate when: the chain is an official name or a legal term; keep it whole. State a cause only where the source does.

### C. Staging, inflation and structure

### C1. Openings that fit any article (strong)
«في ظل التطورات المتسارعة»، «في عالمنا اليوم»، «منذ فجر التاريخ».
Before: في عصرنا الحديث، أصبحت القهوة جزءًا من حياتنا. يفتتح المقهى فرعه الثالث السبت.
After: يفتتح المقهى فرعه الثالث السبت.
Legitimate when: the time frame is the claim («في ظل ارتفاع أسعار القمح»).

### C2. Announcing a sentence instead of saying it (medium)
«تجدر الإشارة إلى أن»، «من الجدير بالذكر أن»، «من المهم أن نلاحظ»، «مما لا شك فيه أن».
Before: تجدر الإشارة إلى أن المتحف يغلق أبوابه يوم الاثنين.
After: يغلق المتحف أبوابه يوم الاثنين.
Legitimate when: legal or academic convention; one closing «يُذكر أن» in a news item. Real uncertainty (قد، ربما، بحسب) must survive.

### C3. A connector at the head of every paragraph (medium)
«علاوة على ذلك»، «بالإضافة إلى ذلك»، «وفي هذا السياق». Ask what the link is, then use و، ثم، لكن، لأن or nothing. Rotating synonyms only makes the next cliché.
Before: الغرفة واسعة. علاوة على ذلك، تطل على البحر. بالإضافة إلى ذلك، إيجارها معقول.
After: الغرفة واسعة وتطل على البحر، وإيجارها معقول.
Legitimate when: it adds an independent argument. A matter of density, not a banned phrase.

### C4. ليس مجرد X، بل Y (strong); لا يقتصر على X، بل and ليس فقط X، بل (weak-alone)
Denies something nobody claimed in order to enlarge Y.
Before: المكتبة ليست مجرد مكان للكتب، بل هي مساحة للقاء.
After: المكتبة مكان للكتب وللقاء أيضًا.
Legitimate when: it corrects a belief the reader holds, or states a scope («لا يقتصر الخصم على الأعضاء»). بل is a fine classical particle; do not hunt it.
Also, luxury turned necessity. Before: لم يعد النسخ الاحتياطي رفاهية، بل ضرورة: قرص واحد تالف يمحو عمل سنة. After: النسخ الاحتياطي ضروري: قرص واحد تالف يمحو عمل سنة.
Also, «ليس هذا فحسب، بل» and «لا يتعلق الأمر بـ… بل بـ…». Before: المصباح خفيف. ليس هذا فحسب، بل يُشحن بالشمس. After: المصباح خفيف ويُشحن بالشمس.

### C5. Inflated significance (medium; strong in clusters)
«يلعب دورًا محوريًا»، «نقلة نوعية»، «حجر الزاوية»، «علامة فارقة». State the effect.
Before: يلعب الري الليلي دورًا محوريًا في خفض التبخر.
After: يساعد الري الليلي كثيرًا على خفض التبخر.
Legitimate when: the source supports it («نقطة تحوّل» in a history text that gives reasons).

### C6. Brochure adjectives (medium; strong in clusters)
مبتكر، فريد من نوعه، متكامل، سلس، رائد، مصمم خصيصًا لتلبية احتياجاتك.
Before: نقدم حلًا متكاملًا ومبتكرًا لإدارة المواعيد يرسل تذكيرًا قبل الزيارة بيوم.
After: برنامجنا يدير المواعيد ويرسل تذكيرًا قبل الزيارة بيوم.
Legitimate when: a registered slogan, or the proof stands beside the adjective.

### C7. Decorative triads and doubled synonyms (weak-alone)
«بسرعة وكفاءة وموثوقية»، «شامل ومتكامل».
Before: خدمة سريعة وفعّالة وموثوقة تصل خلال ساعتين.
After: خدمة موثوقة تصل خلال ساعتين.
Legitimate when: three real items. Arabic prose has long loved paired synonyms; in speeches and literary text a pair can be the author's style.

### C8. Sources nobody can check (medium)
«تشير الدراسات»، «يؤكد الخبراء»، «من المعروف أن».
Before: من المعروف أن الخبراء يؤكدون أن المشي بعد الأكل مفيد.
After (tell the user the source is missing): يؤكد خبراء أن المشي بعد الأكل مفيد.
Legitimate when: the source is named nearby. Never invent one, and never turn an attributed claim into a bare fact.
Also, anonymous success. Before: حققت العديد من المؤسسات نتائج ملموسة بهذه الطريقة. After: leave it or cut it, and ask which ones and what results.

### C9. Ceremonial or moral endings (strong)
«وفي الختام»، «يبقى التوازن هو المفتاح»، «والمستقبل يحمل الكثير».
Before: يبدأ التسجيل الأحد. وفي الختام، يبقى التعليم رحلة لا تنتهي.
After: يبدأ التسجيل الأحد.
Legitimate when: a speech, a sermon, a study that needs a خاتمة, a real call to action. «وتفضلوا بقبول فائق الاحترام» is letter etiquette.
Also, a maxim or moral after every section. Before: قرّبنا السلال من الباب فقلّت النفايات إلى النصف. خطوات صغيرة، أثر كبير. After: قرّبنا السلال من الباب فقلّت النفايات إلى النصف.

### C10. Staged questions and reveals (medium)
«والنتيجة؟»، «السر؟ بسيط.»، «هل تساءلت يومًا…؟».
Before: هل تساءلت يومًا لماذا يبرد الشاي بسرعة؟ الجواب بسيط: الكوب رقيق.
After: يبرد الشاي بسرعة لأن الكوب رقيق.
Legitimate when: a genuine question, or a columnist whose voice uses them.
Also, a question used as a bridge. Before: ماذا يعني هذا بالنسبة للمستأجرين؟ سيُدفع الإيجار في الخامس من الشهر. After: وبذلك يدفع المستأجرون الإيجار في الخامس من الشهر.
Also, an objector nobody met («قد يقول البعض»). Before: قد يتساءل البعض عن جدوى الغطاء. الغطاء يحفظ الحرارة. After: الغطاء يحفظ الحرارة. Keep an objection that has an owner.

### C11. Several sentences, one point, one shape (weak-alone)
Before: القراءة مفيدة للأطفال. القراءة توسّع خيالهم. القراءة تزيد مفرداتهم.
After: القراءة تفيد الأطفال: توسّع خيالهم وتزيد مفرداتهم.
Legitimate when: instructions, parallel conditions, refrains.

### C12. Prose turned into bold labels (medium)
Before: - **الموقع:** قرب المحطة. - **السعر:** 40 دينارًا لليلة.
After: الفندق قرب المحطة، والليلة بـ40 دينارًا.
Legitimate when: steps, specifications, comparison, text readers scan. Keep exact interface labels.

### C13. Chatbot leftovers (strong)
«بالتأكيد!»، «سؤال رائع!»، «إليك النص بعد التحسين»، «آمل أن يكون هذا مفيدًا».
Before: بالطبع! إليك الإجابة: يصل الطرد الخميس. آمل أن أكون قد أفدتك!
After: يصل الطرد الخميس.
Legitimate when: a person really is replying and means it.
Also, praise and recap of the question. Before: شكرًا على سؤالك المهم عن الشحن، وأتفهم قلقك تمامًا. الشحن مجاني فوق 200 درهم. After: الشحن مجاني فوق 200 درهم. A real complaint does deserve one specific sentence.
Also, an unfilled slot («عزيزي [اسم العميل]»): ask for the value; never guess it.

### C14. English gloss after every Arabic term (medium)
Before: يعتمد البرنامج على التعلم الآلي (Machine Learning) لتصنيف البريد (Email).
After: يعتمد البرنامج على التعلم الآلي لتصنيف البريد.
Legitimate when: first mention of an unsettled term, academic text, search copy where readers use both.

### C15. Stiff dialogue (medium)
Before: قالت لأخيها: «ينبغي عليك أن تقوم بإغلاق النافذة.»
After: قالت لأخيها: «عليك أن تغلق النافذة.»
Legitimate when: real quotations (never touch them), historical fiction. Simplify within MSA; do not switch to dialect unasked.

### C16. The text announces its plan (medium)
«في هذا المقال سنستعرض»، «دعونا نلقي نظرة على»، «إليك أبرز النصائح».
Before: في هذا المقال، سنستعرض طريقة إزالة الكلس من الإبريق. املأ نصفه بالخل أولًا.
After: لإزالة الكلس من الإبريق، املأ نصفه بالخل أولًا.
Legitimate when: a thesis, a lecture or a long manual needs a map.

### C17. An opening for every reader (medium)
«سواء كنت مبتدئًا أو محترفًا»، «هل تبحث عن…؟»، «تخيّل أن…»، «اكتشف قوة…».
Before: سواء كنت بستانيًا خبيرًا أو مبتدئًا، فالحلزون مشكلة. شريط النحاس يبعده عن الأصص.
After: الحلزون مشكلة، وشريط النحاس يبعده عن الأصص.
Legitimate when: the two groups get different advice later, or the scene is used again.

### C18. The product makes an entrance (medium)
«قل وداعًا لـ…»، «وهنا يأتي دور…»، a row of exclamation marks.
Before: قل وداعًا للفواتير الورقية! وهنا يأتي دور «دفتر»، الذي يرسل الفاتورة إلى هاتف العميل.
After: يرسل «دفتر» الفاتورة إلى هاتف العميل بدل الورق.
Legitimate when: a campaign line the brand has chosen; a person is being introduced.

### C19. Corporate ceremony (medium)
«انطلاقًا من حرصنا على»، «في إطار سعينا الدؤوب»، «يسرّنا ويشرّفنا أن». Home-grown, not translated, and it still delays the news.
Before: انطلاقًا من حرصنا على راحتكم، يسرّنا أن نعلن تمديد ساعات العمل حتى العاشرة مساءً.
After: مدّدنا ساعات العمل حتى العاشرة مساءً.
Legitimate when: invitations, condolences, congratulations and protocol letters. One such line there is manners.

### C20. A bright future with nothing in it (medium)
«يفتح آفاقًا جديدة»، «نحو مستقبل أفضل»، «إمكانات لا حدود لها».
Before: يفتح الخط الجديد آفاقًا واعدة أمام البلدة، ويربطها بالميناء في أربعين دقيقة.
After: يربط الخط الجديد البلدة بالميناء في أربعين دقيقة.
Legitimate when: the text says what the opening is, or the line is a dated plan. Plans and forecasts with a basis stay.

### C21. Despite these challenges (medium)
Vague trouble balanced by vague success, often under «التحديات والآفاق المستقبلية».
Before: رغم شعبية السوق، فإنه يواجه تحديات مثل قلة المواقف. ورغم هذه التحديات، يواصل ازدهاره.
After: ما زال السوق محبوبًا ومزدهرًا، لكن مواقف السيارات قليلة.
Legitimate when: both sides are concrete. Keep every real limitation and the author's verdict.

### C22. Importance stamped on (medium)
«وهذا أمر بالغ الأهمية»، «وهنا تكمن القوة الحقيقية»، «كل دقيقة مهمة». The reader gets the grade, not the reason.
Before: تعمل المضخة الأولى ليلًا والثانية نهارًا فقط، وهنا يكمن الفرق الحقيقي.
After: تعمل المضخة الأولى ليلًا والثانية نهارًا فقط.
Legitimate when: the reason follows. Then lead with the reason.

### C23. Staccato denials (medium)
«لا رسوم. لا عقود. فقط…». English advertising rhythm; Arabic joins the parts.
Before: لا تسجيل. لا إعلانات. فقط وصفاتك في مكان واحد.
After: وصفاتك في مكان واحد، دون تسجيل أو إعلانات.
Legitimate when: a slogan the client approved, one fragment that lands a point, or dialogue. Each denial is a claim: keep them all.

### C24. A benefit with its cost denied (medium)
Before: يخبز الفرن الجديد ضعف الكمية دون المساس بالجودة.
After: يخبز الفرن الجديد ضعف الكمية، ولم تتغير جودة الخبز.
Legitimate when: the means are given, or the wording is contractual («دون المساس بحقوق الطرف الثاني»). It is still a promise: keep it at the same force.

### C25. Secrets and announced candour (medium)
«ما لا يخبرك به أحد»، «السر الذي لا يعرفه كثيرون»، «دعني أكون صريحًا معك».
Before: ما لا يخبرك به أحد عن العجين هو أن المطبخ البارد يبطئ تخمّره.
After: المطبخ البارد يبطئ تخمّر العجين.
Legitimate when: a real disclosure follows, or the author talks like this.

### C26. Stacked hedges (medium)
Two or three doubts on one claim. Reduce to one of the same strength; never to none.
Before: من المحتمل أن التسرب ربما يكون من السقف.
After: قد يكون التسرب من السقف.
Legitimate when: each hedge qualifies something else («بحسب المهندس، قد…» is a source plus a doubt). Medical, legal and scientific hedging stays.

### C27. بدءًا من … وصولًا إلى without a scale (weak-alone)
Before: يعرض المتحف مقتنيات كثيرة، بدءًا من الفخار القديم وصولًا إلى الدراجات الحديثة.
After: يعرض المتحف مقتنيات كثيرة، منها الفخار القديم والدراجات الحديثة.
Legitimate when: there is a real order, route or price range.

### C28. Guesses and sources that do not hold (strong)
«رغم محدودية المعلومات المتاحة»، «حتى آخر تحديث لمعلوماتي», or a study cited in the text and missing from the list.
Before: رغم محدودية المعلومات المتاحة، يُرجَّح أنها نشأت في أسرة فنية. افتتحت الاستوديو عام 2008.
After (tell the user the guess was cut): افتتحت الاستوديو عام 2008.
Legitimate when: a researcher states a real limit of the evidence. A doubtful reference is reported, never repaired or deleted on suspicion.

### C29. A jump in register (medium)
One passage turns into a decree, usually where generated text was pasted into someone's own.
Before: الباب يعلق من جديد، آسفون. وعليه يتعيّن تشحيم الباب المذكور أعلاه بصفة أسبوعية.
After: الباب يعلق من جديد، آسفون. يجب تشحيمه كل أسبوع.
Legitimate when: quotations, legal boilerplate, several credited authors. Move the odd passage towards the author's voice, not the reverse.

### C30. Sealed paragraphs (medium)
Definition, benefits, drawbacks, tips, all of one length, and any two could change places. Sentence edits do not repair it.
Before: ركوب الدراجة صحي. الدراجة قليلة التكلفة. المدن تبني مسارات. ركن الدراجة سهل.
After: الدراجة قليلة التكلفة وسهلة الركن، وركوبها صحي. والمدن تبني لها مسارات.
Legitimate when: reference pages, listings, FAQs. If the link between points is missing, report it; do not invent «لأن».

### C31. The answer comes last (medium)
A reply retells what the reader knows and decides in its last line.
Before: كما تعلم، اتفقنا على انتظار الفحص. جاء المفتش يوم الاثنين واعتمد التمديدات. لذلك نعم، يمكنك الانتقال يوم الجمعة.
After: نعم، يمكنك الانتقال يوم الجمعة. اعتمد المفتش التمديدات يوم الاثنين.
Legitimate when: the reader is new to the matter, or bad news needs a sentence of context.

### C32. An ending that begs for comments (medium)
Before: هكذا اختصرنا وقت التغليف إلى تسع دقائق. ما رأيكم؟ شاركونا آراءكم في التعليقات!
After: هكذا اختصرنا وقت التغليف إلى تسع دقائق.
Legitimate when: the writer wants a particular answer, or the call to action was ordered. Then make the question specific.

### C33. Decoration (weak-alone)
Bold scattered through sentences, an emoji on every heading, «مقدمة» and «خاتمة» over a one-page article.
Before: ## مقدمة / يفتح المسبح **يوميًا** من **السابعة**.
After: ## مواعيد المسبح / يفتح المسبح يوميًا من السابعة.
Legitimate when: a study that must have a خاتمة, defined terms, warnings, interface labels, house style.

### C34. Stock abstractions in a cluster (weak-alone)
تعزيز، تمكين، استكشاف، ديناميكي، شمولي، رحلة. One is a choice; four in a paragraph is a default.
Before: تعزّز الورش روح التعاون وتأخذ المشاركين في رحلة لاستكشاف الخط العربي.
After: يتعاون المشاركون في الورش ويتعرّفون إلى الخط العربي.
Legitimate when: the word is literal or a term («تعزيز» in psychology, «ديناميكي» in physics).

### D. Dialect writing (Egyptian and Levantine)

### D1. MSA skeleton with dialect words dropped in (strong)
Swapping الآن for دلوقتي or هلق inside an official sentence. Rebuild the clause.
Before (Egyptian): أود إبلاغك أن الطلب سوف يتم شحنه دلوقتي.
After (Egyptian): طلبك هيتشحن دلوقتي.
Before (Levantine): أود إعلامك أن الطلب سوف يتم شحنه هلق.
After (Levantine): طلبك رح ينشحن هلق.
Legitimate when: quoting an official text, or mixing registers on purpose, which educated speech does constantly.

### D2. MSA particles inside dialect (strong)
سوف، سـ، لن، ليس، الذي/التي, and هذا before the noun.
Before (Egyptian): لن أستطيع الحضور، هذا المشوار بعيد.
After (Egyptian): مش هقدر آجي، المشوار ده بعيد.
Before (Levantine): لن أستطيع الحضور، هذا المشوار بعيد.
After (Levantine): ما رح أقدر إجي، هالمشوار بعيد.
Legitimate when: fixed phrases, proverbs, religious formulas, quotations.
Also, MSA question words and connectives of purpose. Before (Egyptian): لماذا نزلت؟ لكي أشتري عيش. After: نزلت ليه؟ عشان أشتري عيش. Before (Levantine): لماذا نزلت؟ لكي أشتري خبز. After: ليش نزلت؟ مشان أشتري خبز.

### D3. Present-tense بـ missing or misplaced (strong)
Habit or fact takes بـ; after عايز، بدّي، رح the verb is bare.
Before (Egyptian): هي تشتغل من البيت وعايزة بتغيّر المكتب.
After (Egyptian): هي بتشتغل من البيت وعايزة تغيّر المكتب.
Before (Levantine): بدّي بروح بكير لأن أختي تستنّاني كل يوم.
After (Levantine): بدّي روح بكير لأن أختي بتستنّاني كل يوم.
Legitimate when: wishes, prohibitions and subordinate clauses take the bare verb.

### D4. Two dialects in one voice (strong)
Before: عايز أعرف شو صار هلق بالموضوع ده.
After (Egyptian): عايز أعرف إيه اللي حصل دلوقتي في الموضوع ده.
After (Levantine): بدّي أعرف شو صار هلق بهالموضوع.
Legitimate when: different speakers, or a writer with mixed roots. Mixed Syrian and Palestinian forms are ordinary. A reason to ask, not a verdict.

### D5. Local colour the writer never used (strong)
والله، يا حبيبي، يا باشا، laughter, stretched letters or Arabizi added to sound human. They change the relationship, and والله is an oath.
Before (over-edited): والله يا حبيبتي الطلب اتأخر أوووي هههه.
After: الطلب اتأخر.
Legitimate when: they are in the source.

### D6. Certainty lost in conversion (strong)
Source: قال البنك إن التحويل قد يصل الأحد.
Before (wrong, Egyptian): الفلوس هتوصلك الأحد.
After (Egyptian): البنك قال إن التحويل ممكن يوصل الأحد.
After (Levantine): البنك قال إنو التحويل ممكن يوصل الأحد.
Legitimate when: never; this is a meaning error.
Also, permission turned into duty. Source: يمكنك الدفع يوم الجمعة. Wrong: لازم تدفع الجمعة. Right (Egyptian): تقدر تدفع الجمعة. Right (Levantine): فيك تدفع الجمعة.
Also, two people lost. MSA هما means exactly two; Egyptian هما means "they". Source: وصلت المهندستان وهما في المكتب. Right (Egyptian): المهندستين وصلوا والاتنين في المكتب.

### D7. Written connectors in speech (medium)
علاوة على ذلك، وبالتالي، في هذا السياق. Speech uses وكمان، بس، يعني، وبعدين, and عشان كده (Egyptian) or لهيك (Levantine).
Before (Egyptian): المحل بيفتح بدري. علاوة على ذلك، فيه ركنة. وبالتالي مش هنتأخر.
After (Egyptian): المحل بيفتح بدري وفيه ركنة كمان، يعني مش هنتأخر.
Before (Levantine): المحل بيفتح بكير. بالإضافة إلى ذلك، في موقف. وبالتالي ما رح نتأخر.
After (Levantine): المحل بيفتح بكير وفي موقف كمان، يعني ما رح نتأخر.
Legitimate when: a talk or a script that marks its turns, or the writer's habit. Do not sprinkle يعني or بقى for flavour: خلاص can make an open question sound settled.

### D8. "Now" and "every day" confused (medium)
Dialect separates a habit from an action in progress, and uses participles for states and movement.
Before (Egyptian): كلّمها بعدين، هي تسوق الآن.
After (Egyptian): كلّمها بعدين، هي سايقة دلوقتي.
Before (Levantine): لا تتصل فيه، هو يأكل الآن.
After (Levantine): لا تتصل فيه، عم ياكل هلق.
Legitimate when: the sentence is about a routine («بتسوق كل يوم»). Participles show gender: use them only when it is known.

## Word and phrase list

Tier 1: replace on sight. Tier 2: look when it repeats. "Cut" = delete and
check that the sentence still stands.

| Phrase | Plainer choice | Tier |
|---|---|---|
| في ظل التطورات المتسارعة / في عالمنا اليوم | cut | 1 |
| في عصرنا الحديث / منذ فجر التاريخ | cut, or give the date | 1 |
| في الآونة الأخيرة | the date, or cut | 2 |
| مما لا شك فيه أن / من المهم أن نلاحظ | cut | 1 |
| تجدر الإشارة إلى أن / من الجدير بالذكر أن | cut | 2 |
| دعونا نتعمق / دعنا نستكشف | cut | 1 |
| عندما يتعلق الأمر بـ | في، أما … فـ | 1 |
| إطلاق العنان لإمكانات / تسخير قوة | الاستفادة من، استخدام | 1 |
| الارتقاء بـ … إلى المستوى التالي | the specific change | 1 |
| يغيّر قواعد اللعبة | what changed | 1 |
| التنقل في التحديات | مواجهة | 1 |
| المشهد الرقمي / المشهد التقني | قطاع التقنية، السوق | 1 |
| نسيج غني / فسيفساء غنية | مزيج, or name the parts | 1 |
| يلعب دورًا محوريًا / حيويًا | يؤثر في, or the effect | 2 |
| يُعد بمثابة | nominal sentence | 1 |
| حجر الزاوية / نقلة نوعية / علامة فارقة | the change itself | 2 |
| حل شامل / حل متكامل | what it does | 2 |
| مصمم خصيصًا لتلبية احتياجاتك | cut | 1 |
| تجربة سلسة / بكل سهولة ويسر | بسهولة, or cut | 1 |
| فريد من نوعه / لا مثيل له | cut, or proof | 1 |
| مبتكر / رائد / ثوري | cut, or the feature | 2 |
| علاوة على ذلك / بالإضافة إلى ذلك | و، كما, or nothing | 2 |
| وفي هذا السياق / وفي هذا الصدد | cut | 2 |
| وبالتالي | لذلك، ف | 2 |
| بشكل كبير / ملحوظ | كثيرًا, or the figure from the text | 2 |
| العديد من / مجموعة متنوعة من | كثير من، عدة | 2 |
| يتيح لك إمكانية | يمكنك | 1 |
| الخاص بك / الخاصة بك | possessive suffix | 1 |
| قم بـ + noun | imperative | 1 |
| سوف لن | لن | 1 |
| تسليط الضوء على | تناول، بيّن | 2 |
| في الختام / ختامًا / خلاصة القول | cut | 2 |
| بالتأكيد! / بالطبع! / سؤال رائع! | cut | 1 |
| لا تتردد في التواصل معنا | راسلنا | 2 |
| في هذا المقال سنستعرض / إليك أبرز | cut | 1 |
| وهنا يأتي دور / قل وداعًا لـ | cut; say what it does | 1 |
| حرصًا منا على / انطلاقًا من إيماننا بـ | cut | 1 |
| ليس هذا فحسب، بل | و، كما | 1 |
| يفتح آفاقًا جديدة / نحو مستقبل أفضل | what becomes possible, or cut | 1 |
| يغيّر الطريقة التي / يعيد تعريف | what is different now | 1 |
| يساهم في تعزيز / يعمل على تحسين | the verb: يقوّي، يزيد، يحسّن | 2 |
| بالغ الأهمية / في غاية الأهمية | مهم, or the reason | 2 |
| للغاية / حقًا / بالفعل | cut | 2 |
| مذهل / استثنائي / مثالي | cut, or the detail | 2 |
| بشكل عام / بصورة عامة | عمومًا, or cut | 2 |
| نهج شمولي / خارطة طريق شاملة | طريقة، خطة | 2 |
| سلاح ذو حدين | the benefit and the risk | 2 |
| في جوهره / في نهاية المطاف (filler) | cut | 2 |
| ومن ناحية أخرى, with no first side | أما، لكن, or cut | 2 |

## Typography and orthography

- **Marks:** ، ؛ ؟ are the Arabic forms; the full stop, colon and exclamation mark are shared with Latin. No space before a mark, one after. Latin `,` `;` `?` after Arabic words is a fix.
- **Semicolon:** ؛ between a statement and its cause or result is textbook usage, not a tell.
- **Quotation marks:** « » and " " are both used by major Arabic guides. Keep the house choice and use one. A mark belongs inside only if it is part of the quotation.
- **Dashes:** paired dashes round a parenthetical are native («وصل القطار -كعادته- متأخرًا»); spacing varies by house, and some guides prefer commas or brackets. What is imported is the single dramatic dash before a punchline: use a comma, a colon or a new sentence. A dash after a list number or a speaker's name is fine.
- **و is written attached:** «والبيت», never «و البيت». The same goes for ف، بـ، لـ، كـ. Before digits or Latin letters join with a tatweel: «بـ25 دولارًا»، «لـGoogle».
- **Digits:** 0123 is the default in the Maghreb and the UAE and frequent online everywhere; ٠١٢٣ is the locale default in Egypt, Saudi Arabia, Lebanon, Syria and Iraq. Follow the publication and use one set, except in codes, URLs and names. Persian digit characters are wrong in Arabic.
- **Separators:** with ٠١٢٣: ١٬٢٥٠٫٥ and ٢٠٪. With 0123: 1,250.5 in most of the Mashreq and the Gulf, 1.250,5 in the Maghreb and often Lebanon. Percent sign after the number, no space. Keep what the source uses.
- **Dates:** day, month, year: «5 مارس 2026». Month names are regional: يناير/أغسطس (Egypt, Gulf), كانون الثاني/آب (Levant, Iraq), جانفي/أوت (Algeria, Tunisia), غشت (Morocco). Do not mix sets or convert Hijri dates.
- **Currency:** number first, unit after, inflected: «25 دولارًا»، «5 دنانير».
- **Tanwin:** «كتابًا» and «كتاباً» both circulate. Keep the one the text uses.
- **Hamza:** none on verbal nouns of forms VII–X (استخدام، اجتماع، انتشار); hamza on form IV (إرسال، إنتاج). إستراتيجية and استراتيجية are both defended by language authorities: keep one.
- **ة / ه and ى / ي:** final ه for ة is an error in MSA. Dotless ى for final ي («فى»، «الذى») is an Egyptian print convention: keep it if consistent.
- **Foreign letters:** Persian ی and ک in place of ي and ك look right but break search. Replace them outside Persian or Urdu quotations.
- **Vowel marks:** put one where it prevents a misreading («عُدّل القرار»), not on easy words. Quran, hadith, poetry and children's text keep every mark.
- **Tatweel:** keep it as a joiner («بـ») and in هـ for Hijri dates; decorative stretching belongs to design. The scanner removes marks and tatweel before matching, so check stretching by eye.
- **Mixed direction:** brand names, numbers and marks can jump sides on screen. Judge the character order in the file and never reorder it to fix how a line looks. U+200E and U+200F may be there on purpose; leave them.

## Frozen words

Loss or gain of these changes the claim. `freeze.py` counts most of them.

- **Negation:** لا، لم، لن، ليس، ليست، غير، دون، بدون; Egyptian مش، مفيش and ما…ش; Levantine ما، مو، مش، ما في. «لم يصل» may rightly become «ما وصلش»: compare the claim, not the word.
- **Hedges:** قد + imperfect, ربما، لعل، يبدو، يُحتمل، على الأرجح، من المتوقع، تقريبًا، نحو، حوالي، زهاء، بحسب، وفقًا لـ; dialect ممكن، يمكن.
- **Limits and conditions:** فقط، إلا، ما لم، بشرط، شريطة، باستثناء، على الأقل، على الأكثر، بحد أقصى، لا يزيد على، لا يقل عن، إذا، حتى with a date; dialect بس.
- **قد is two words.** قد + imperfect is "may" and stays; قد + perfect («وقد وصل») marks completion and may go.
- **Who decides:** يمكن، يجوز، يجب، ينبغي، يُنصح and dialect ممكن، لازم، تقدر، فيك. Permission, advice and duty are three different sentences. Compare them by eye.
- **لا يجب أن** literally means "need not", but many writers mean "must not" (يجب ألا). Keep it and ask; do not settle it silently.

## Do not over-correct

1. **Do not break long و and ف sentences** into English-length ones. A string of short sentences without connectives is the more foreign text.
2. **Do not ban connectives.** كما، إذ، غير أن، فضلًا عن، من ثم carry real links.
3. **Do not turn every nominal sentence into a verbal one.** Both are native; definitions and headlines want the nominal.
4. **Do not enforce purist lists.** يعتبر، تواجد، هام، «كـ» for role and «تصميم وتطوير الموقع» are all used by educated writers. Change them only for a house style.
5. **Do not remove a passive whose actor is unknown** by inventing «الشركة» or «الفريق».
6. **Do not swap a plain word for a rare classical one**, or add سجع, proverbs, metaphors or historical references to sound eloquent. Their absence is not a fault.
7. **Do not "fix" dialect into MSA**, or MSA into dialect.
8. **Do not swap digit sets, month names or quotation marks** when the text is consistent.
9. **Do not swap one formula for another.** فضلًا عن ذلك in place of علاوة على ذلك, or a neater maxim in place of the old one, changes nothing.
10. **Do not lose one-word claims** when joining sentences: أول، وحده، معًا، كلاهما، في الوقت نفسه.
11. **Do not cut or join by word count.** Even sentence length is a fault only when the text is dull to read.

## Register notes

### MSA

- **Set the register first.** Legal and religious text: only clear errors. News: verb first, attribution intact, no ornament. Technical: exact terms, steps in order. Opinion and essay: the writer's rhythm rules. Web and product copy: short verbs.
- **Address.** Singular أنت is normal in ads and apps; أنتم and حضرتكم are more formal; سيادتكم is official. Choose one and check every verb, suffix and imperative. Keep feminine, plural or paired forms («اختر/ي») when the source has them.
- **Letters.** One greeting and one closing are correct etiquette. Neither strip nor pile up titles (الدكتور، المهندس، الحاج).
- **Academic.** أُجريت التجربة على 120 مشاركًا is better than تم إجراء; غير أن، إذ، ويُعزى ذلك إلى carry the argument. Keep every citation, figure and hedge.
- **News and corrections.** The change goes in the first line. Keep each claim with its source, and say what is still unknown.
- **Ads.** Tie the price or offer to its exact object: a free inspection is not a free repair. Keep conditions next to the promise.
- **Messages and support.** Answer first. A proposed date stays a question («هل يناسبك الاثنين؟»), not a commitment.
- **Captions.** Add what the picture cannot show; invent no story behind it.

### Egyptian (عامية مصرية): keep

- هـ or حـ for the future; بـ for habit and progress; مش، مفيش، ما…ش.
- ده / دي / دول after the noun, or alone as a subject: «الكتاب ده» (this book) is not «ده كتاب» (this is a book).
- Free spellings: إزاي / ازاي، كده / كدة، عشان / علشان، برضه / برضو، ماعرفش / معرفش. Match the writer.
- ق and ج as normally written, whatever the pronunciation; English work terms if the team uses them (الـmeeting، الـdeadline).
- شكرًا، طبعًا، مثلًا and جدًا (beside أوي) are Egyptian too.
- عايز/عايزة and other participles reveal the speaker's gender. If unknown, use a neutral form («نفسي أعرف») or ask.

### Levantine (شامي): keep

- رح for the future (also حـ, لح); عم for progress, with or without بـ; منـ or بنـ for "we".
- مش and مو are both native: مو mainly Syrian, مش Lebanese and Palestinian. ما…ش is mostly southern.
- هاد / هاي, Lebanese هيدا / هيدي, and هالـ everywhere («هالبيت»).
- شو everywhere, إيش also Palestinian and Jordanian; هلق / هلأ; بدّي; كتير; عشان هيك / مشان هيك; contracted عالبيت.
- Pairs such as تاني / ثاني، تلاتة / ثلاثة، هني / همّ: follow the writer.
- French or English words the writer uses. Do not add any for flavour, and do not remove them.

### Dialect in general

- Keep every dialect verb, negator, pronoun and spelling variant in dialogue, reviews, lyrics, proverbs and quotations. Keep Arabizi (3 = ع, 7 = ح) unless asked to change the script.
- Switching between MSA and dialect in one piece is normal in columns, talk shows and brand copy. Check where the switch falls before calling it an error.
- "Proofread only" on dialect: missing or doubled letters, broken spacing, wrong marks, and nothing else.
- Other varieties (Gulf, Iraqi, Sudanese, Maghrebi) have no list here. Apply group C and these general rules only, and say so.
