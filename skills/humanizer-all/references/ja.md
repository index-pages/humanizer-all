# Japanese (ja)

Norms checked against published Japanese style and notation guides. Scan rules tested on about 9.6 million characters of human-written news, blog, encyclopedia and guide text.

## What is specific to this language

- **The subject is normally dropped.** Machine text writes このツールは / 私たちは / それは sentence after sentence because English needs a subject.
- **Every sentence ends in a visible style choice.** です・ます (敬体) and だ・である (常体) should not drift within running text. Holding one style is correct, not a tell; the same ending form over and over is.
- **Ability frames multiply.** "Can", "allows you to" become することができます, を可能にします, できるようになります.
- **Verbs turn into noun + 行う / 実施する / 実現する**, though a plain verb usually exists.
- **Endings soften claims for no reason**: と言えるでしょう, ではないでしょうか, が期待されます.
- **Sino-Japanese abstraction piles up**: 〜的な, 〜性, 〜化, with 活用, 促進, 向上, 実現.
- **Connectives stand at every sentence head** (また、さらに、そのため、) in place of real links between ideas.
- **English punctuation leaks in**: dashes, colons after a predicate, straight quotes, half-width commas.
- **Modifiers stack to the left.** English relative clauses all land in front of the noun.
- **Politeness inflates.** させていただきます and でございます appear in blog posts and manuals.
- **Shared Han code points let Chinese forms in.** Simplified characters sometimes slip into generated text.

## Patterns

`scan.py` finds only the fixed phrases of a pattern and may rate a hit lower than the pattern itself; S4, S5, S8, V8, V12, R8 and R12 need reading. The patterns overlap: name the one whose repair you use.

**Vocabulary**

### V1. Inflated importance (strong)
Ordinary facts are called 極めて重要, 不可欠, 欠かせない存在, a パラダイムシフト. The label replaces the reason.
Before: 予約システムは、窓口業務において極めて重要な役割を果たしています。
After: 予約システムは、窓口業務の大きな助けになっています。
Legitimate when: the text goes on to show why it matters. 重要な役割を果たす by itself is ordinary in history and science writing.

### V2. Dense abstract verbs (medium)
活用する for 使う, 実現する for できる, 提供する for 出す, 促進する for 進める. Each is normal alone; a paragraph built on them says little.
Before: 本アプリの活用により、スムーズな写真共有を実現します。
After: このアプリを使うと、写真をスムーズに共有できます。
Legitimate when: 活用 means making good use of an asset, 提供 is a real supply or service relationship, or the term is official (データ活用推進室).

### V3. Stacked 〜的な / 〜性 / 〜化 (medium)
Three or more in one sentence turn a statement into a policy slogan.
Before: 総合的かつ戦略的な視点から、持続的な効率化を図ります。
After: 全体を見て計画を立て、効率を上げ続けます。
Legitimate when: the word is a term (可用性, 体系的レビュー) or appears once.

### V4. Business katakana (medium)
ソリューション, シナジー, ペインポイント stacked where Japanese words exist.
Before: 現場のペインポイントを洗い出し、次回のアジェンダにします。
After: 現場の困りごとを洗い出し、次回の議題にします。
Legitimate when: the word is settled for these readers (デプロイ, キャッシュ, マーケティング). Do not purge katakana; サーバー has no better form.

### V5. Vague breadth (medium)
さまざまな, 幅広い, 多様なニーズ in place of the items, or added to a list that already gives them.
Before: 写真、音声、手書きメモなど、さまざまな形式の幅広いデータに柔軟に対応しています。
After: 写真、音声、手書きメモなどに対応しています。
Legitimate when: the range is the point. If the text names no items, cut the adjective or ask; do not invent examples.
Also, tailoring to everyone. Before: お客様一人ひとりのニーズに寄り添い、足の幅を測って靴をご提案します。
After: 足の幅を測って靴をお勧めします。

### V6. Advertising adjectives in neutral prose (strong)
息をのむような, 圧倒的な, 究極の, 魅力あふれる, 伝統と現代が融合した in text that is meant to inform.
Before: 息をのむような絶景が広がる、魅力あふれる港町です。
After: 眺めのよい港町です。
Legitimate when: it is an advertisement, a quotation or fiction. 最先端 and 世界初 are fine when literally true, and one 圧倒的な or 究極の is ordinary in news and reviews.
Also, a product making its entrance. Before: お待たせしました！夜間モードがついに登場です。設定画面から選べます。
After: 夜間モードが加わりました。設定画面から選べます。

### V7. Anonymous authority (medium)
専門家によると, 調査によれば with nobody behind them.
Before: 専門家によると、睡眠不足は集中力を下げるとされています。
After: 睡眠不足は集中力を下げるとされています。
Legitimate when: the source is named nearby. Never supply one. Tell the user the source is missing, and keep とされる so the claim does not harden.
Also, a source that does not hold up: a name missing from the reference list, a future date, one DOI on two works. Leave it as it stands and ask the user.

### V8. Synonym cycling (medium)
One thing is called この建造物, 同施設, 当該建物 in turn. Japanese repeats the noun or omits it.
Before: 新しい駅舎が完成した。この建造物は木造である。同施設には売店も入る。
After: 新しい駅舎が完成した。木造で、売店も入る。
Legitimate when: the names mark a real difference, or news style uses 同社, 同氏 after first mention.
Also, drifting terms in manuals and translations. Before: ユーザーは設定画面で言語を選びます。利用者が環境設定を閉じると反映されます。
After: ユーザーが設定画面で言語を選び、画面を閉じると反映されます。 (First check that both names mean the same thing; follow the glossary or the UI label.)

### V9. Acclaim with nobody named (medium)
大きな注目を集めている, 各方面から称賛の声, 国内外で高い評価 with no outlet, person or figure.
Before: 市の給食アプリは大きな注目を集めており、各方面から称賛の声が上がっています。登録者は1,200人です。
After: 市の給食アプリの登録者は1,200人です。 (Tell the user the praise was cut because no source is given.)
Legitimate when: the text says who praised it, or the scale is given. Do not add an outlet or a quote.

### V10. Intensifiers in every sentence (weak-alone)
非常に, まさに, 真に, 圧倒的に, 大変 press the reader to be impressed and stop working after the second one.
Before: 非常に軽く、まさに旅行に最適な、とても便利な毛布です。
After: 軽くて旅行に向く、便利な毛布です。
Legitimate when: the degree matters (非常に強い台風 is a forecast category), in speech, and in warnings.

### V11. English gloss in brackets (medium)
Every Japanese term is followed by its English original, often each time it appears.
Before: 継続的改善（Continuous Improvement）を重視し、継続的改善（Continuous Improvement）の担当者を置きます。
After: 継続的改善を重視し、担当者を置きます。
Legitimate when: first mention of a term the reader will meet in English, papers, official names and abbreviations.

### V12. Prestige by list (medium)
A row of schools, former employers, awards and outlets stands in for a reason to believe the claim.
Before: 数々の賞に輝き、多数のメディアに掲載された講師が教える陶芸教室です。土曜に開きます。
After: 土曜に開く陶芸教室です。 (Tell the user what went, and ask which award or outlet to name.)
Legitimate when: profiles, speaker introductions and press pages, or the post is relevant to the claim. Named awards and outlets are facts: keep them.

### V13. Benefit with the cost denied (medium)
品質を損なうことなく, 安全性を犠牲にすることなく sound like a guarantee and explain nothing.
Before: 新しい窯は、品質を損なうことなく、一度に倍の数を焼けます。
After: 新しい窯では、一度に倍の数を焼けます。品質は以前と変わりません。
Legitimate when: the means are given, or the wording is contractual. It is still a claim: never just drop it.

**Syntax and calques**

### S1. することができる / することが可能 (medium)
The long form of できる. Correct and common in small doses; in every sentence it reads as translated.
Before: 設定画面から通知を止めることができます。
After: 通知は設定画面から止められます。
Legitimate when: it states a right in a contract or statute (解約することができる), or 〜られる would be ambiguous between ability, passive and respect.
Also, a verb blown up into a state. Before: 祖母は階段を上ることができない状態になりました。
After: 祖母は階段を上れなくなりました。

### S2. を可能にする / できるようになります (medium)
"Enables / allows you to", with the product as agent.
Before: この機能は、複数人での同時編集を可能にします。
After: この機能を使うと、複数人で同時に編集できます。
Legitimate when: something impossible before became possible, and that is the point.

### S3. Noun + を行う / を実施する (medium)
A verb split into a noun and an empty verb.
Before: 担当者が内容の確認を行い、修正を実施します。
After: 担当者が内容を確認し、修正します。
Legitimate when: the noun is an event or official procedure (説明会を行う, 避難訓練を実施する), or carries modifiers the verb cannot take.
Also, 〜が行われます for a routine action. Before: 毎朝、職員による水質の検査が行われます。
After: 毎朝、職員が水質を検査します。

### S4. Overt subjects and pronouns (strong)
The topic is restated every sentence, or 彼は / それは / これらは / 私たちは mirror English pronouns.
Before: この鍋は軽いです。この鍋は洗いやすいです。私たちはこの鍋を毎日使っています。
After: この鍋は軽くて洗いやすく、毎日使っています。
Legitimate when: the subject changes, the sentence contrasts (AはX、BはY), or responsibility must be explicit (contracts, specifications).
Also, 私たちは〜と信じています for "we believe". Before: 私たちは、朝食が一日を変えると信じています。
After: 朝食が一日を変えると考えています。 (The opinion stays an opinion.)

### S5. Inanimate agents (medium)
Data "tells us", a photo "teaches us". Prefer Xを見ると / Xから with a human or intransitive predicate.
Before: この写真は、当時の街のにぎわいを私たちに教えてくれます。
After: この写真を見ると、当時の街のにぎわいがわかります。
Legitimate when: academic convention (本研究は〜を示す) or software acting (サーバーがエラーを返す). Do not name an agent the text does not give.
Also, "have" turned into 持つ. Before: このかばんは大きなポケットを持っています。
After: このかばんには大きなポケットがあります。
Also, 決定が生まれる, 市場が求める, 文化が変わっていく, where people acted. Name them if the text does; if not, ask.

### S6. によって + passive (medium)
The English passive with its "by" phrase, though the actor is known.
Before: 新しい規則は理事会によって承認されました。
After: 理事会が新しい規則を承認しました。
Legitimate when: with creation verbs (漱石によって書かれた), in statutes, or when the topic must stay first. によって meaning "by means of" or "depending on" is not this pattern.

### S7. Heavy particles: において / に関して / における (medium)
Compound particles where で, を, の are enough.
Before: 会議において、予算に関しての説明がありました。
After: 会議で予算の説明がありました。
Legitimate when: papers, law, and places where で would be read as means.

### S8. Long clause in front of the noun (medium)
A whole English relative clause sits before its noun, and the reader waits for it.
Before: 昨年の冬に商店街の有志が集まって始めた毎週土曜に開かれる朝市は、今も続いています。
After: 朝市は、昨年の冬に商店街の有志が集まって始めたものです。毎週土曜に開かれ、今も続いています。
Legitimate when: the modifier is short, or it is a legal definition.

### S9. Chains of の and padded という (medium)
Four nouns joined by の, or という事実 / ということ for "the fact that".
Before: 利用者の減少の原因の調査ということが必要です。
After: 利用者が減った原因を調べる必要があります。
Legitimate when: という names or quotes something (「あさひ」という店) or marks hearsay (〜という。).
Also, 〜ということになります / 〜することとします outside rules. Before: 雨の場合は、中止ということになります。
After: 雨の場合は中止です。

### S10. することで chains (medium)
"By doing X, you can Y" at every step turns cause and result into a conveyor belt.
Before: 毎朝記録することで、体調の変化を把握することができ、早めの受診につながります。
After: 毎朝記録しておけば体調の変化に気づけて、早めの受診につながります。
Legitimate when: used once to stress the means. For condition or reason prefer と, ば, ので.

### S11. Translated slogans (strong)
可能性を解き放つ, 次のレベルへ引き上げる, 新たな地平を切り開く, 未来を切り拓く, 新しい価値を創出する, より良い未来へ, 課題をナビゲートする.
Before: このノートは、あなたの創造性を解き放ち、学習を次のレベルへ引き上げます。
After: 創作にも学習にも役立つノートです。
Legitimate when: it quotes a known slogan, or the phrase is literal.

### S12. より with every adjective (medium)
より良い, より効率的な, より快適に translate "more" where nothing is compared.
Before: より多くの方により快適に、より安心して使っていただくため、席を増やしました。
After: 今より多くの方に快適に、安心して使っていただくため、席を増やしました。
Legitimate when: a real comparison (東京より暖かい), one より in formal text, the set phrase より一層. Where the comparison is real, もっと, 今より or さらに keeps it.

### S13. ながら / しつつ / しており chains (medium)
The "-ing" tail: clauses hang on each other with no stated relation.
Before: 伝統を守りながら、新しい技術を取り入れつつ、若手を育成しており、地域に貢献しています。
After: 伝統を守りながら新しい技術も取り入れています。若手を育て、地域にも貢献しています。
Legitimate when: two actions really happen together. When splitting, do not add a causal link (を通じて, ため) the text does not state.

### S14. Overloaded sentence, comma at every step (medium)
One sentence carries four points, the topic waits for its predicate, and 、 follows every phrase.
Before: 当館は、1987年に開館し、昨年の改修で展示室を2室から4室に増やしたうえ、車いす用の通路も整え、今月から、平日は午後8時まで開いています。
After: 当館は1987年に開館しました。昨年の改修で展示室を2室から4室に増やし、車いす用の通路も整えました。今月から平日は午後8時まで開いています。
Legitimate when: legal text, or an author's long, controlled period. Judge a comma by clause borders and possible misreading, not by number: 私は、昨日、駅前で、傘を買った needs none of the three.

### S15. Doubled or twisted sentences (medium)
A word repeats inside its own predicate (まず最初に), or topic and predicate do not match.
Before: この制度の目的は、子育て世帯の負担を減らすために作られました。
After: この制度は、子育て世帯の負担を減らすために作られました。
Legitimate when: never for the mismatch. Check long sentences by reading only the topic and the final predicate.
Also, one idea named twice. Before: 会員の種類は3種類に分類分けされます。
After: 会員は3種類に分けられます。
Also, active and passive crossed. Before: これらを総称して「早春の花」と呼ばれます。
After: これらを総称して「早春の花」と呼びます。

### S16. となっています / として機能します for です (medium)
A plain "is" gets a longer verb: となっております, という位置づけです, として機能しています.
Before: 営業時間は9時から17時までとなっております。入口は北側となっています。
After: 営業時間は9時から17時までです。入口は北側です。
Legitimate when: a state came about or is set by a rule (全席禁煙となっています), figures in reports, and customer service speech.

**Rhythm and structure**

### R1. Connective at every sentence head (strong when dense)
また、さらに、加えて、そのため、 line up at the start of sentences or paragraphs.
Before: 駅から近い店です。また、席数も多いです。さらに、予約もできます。そのため、宴会に向いています。
After: 駅から近く、席数も多い店です。予約もできるので、宴会に向いています。
Legitimate when: it marks a real turn (しかし, ただし) or orders steps. Never delete one that carries the contrast or cause.
Also, まず、次に、最後に over points that have no order. Before: まず、安いです。次に、軽いです。最後に、丈夫です。
After: 安くて軽く、丈夫です。

### R2. Announcing the content (medium)
本記事では〜を解説します, 詳しく見ていきましょう, 主な特徴は以下の通りです before each part.
Before: それでは、保存方法について詳しく見ていきましょう。野菜は種類ごとに適温が違います。
After: 野菜は種類ごとに保存の適温が違います。
Legitimate when: a long document needs one road map, in lectures, and one 次のとおりです before a list.

### R3. Importance labels (strong when repeated)
重要なのは〜という点です, 注目すべきは, 〜に留意する必要があります.
Before: ここで重要なのは、締め切りが月末であるという点です。
After: 締め切りは月末です。
Legitimate when: it picks one item out of several just discussed, or it is a real safety warning.
Also, a grade on the point or a stock reaction to it: この違いは重要です, 興味深いことに, 特筆すべきことに. Before: 興味深いことに、この時計塔には時計がありません。
After: この時計塔には時計がありません。

### R4. Staged candour and insider framing (medium)
正直に言うと, 結局のところ, 誰も教えてくれない, 本質的には before a plain claim.
Before: 正直に言うと、この設定は誰も教えてくれない落とし穴です。初期値のままだと通知が届きません。
After: この設定は落とし穴です。初期値のままだと通知が届きません。
Legitimate when: a real admission follows (正直、最初は反対だった), or in speech. 結論から言うと is normal in business reports.
Also, everyone else being wrong. Before: ほとんどの人が勘違いしていますが、この鍋は食器洗い機で洗えます。
After: この鍋は食器洗い機で洗えます。 (If the misunderstanding is documented, keep it.)

### R5. Negation set-ups (strong)
単なるAではなく、Bです / Aではない。Bだ。 as the default way to assert.
Before: これは単なる手帳ではありません。毎日を整える相棒です。
After: 毎日を整えるのに役立つ手帳です。
Legitimate when: readers really believe A (締め切りは金曜ではなく木曜です), or the negated half is information. Then keep both halves.
Also, a countdown of denials. Before: 値段ではない。味でもない。客が離れたのは、騒音のせいだった。
After: 客が離れたのは、値段や味ではなく騒音のせいだった。
Also, scale inflated with 〜にとどまらず / 〜のみならず / 〜の枠を超えて. Before: この教室は単なる料理の枠を超えて、器の選び方も教えます。
After: この教室では、料理のほかに器の選び方も教えます。

### R6. Reflex triads, false ranges, announced counts (weak-alone)
Three slogan nouns in a row, "3つのポイント" by default, or 〜から〜まで between things that form no scale.
Before: 安心・信頼・成長を軸に、毎日の家計簿づけを支えるアプリです。
After: 毎日の家計簿づけを支えるアプリです。
Legitimate when: there are three things. Never drop a real item to break a triad; if slogan words go, mention it.
Also, a count or "several factors" in front of the items. Before: 自転車の鍵を選ぶ際に考慮すべき点はいくつかあります。主に重さと強度です。
After: 自転車の鍵は、主に重さと強度で選びます。

### R7. Self-answered questions (medium)
では、なぜ〜なのでしょうか。その理由は〜 as a paragraph hinge.
Before: では、なぜ朝の散歩が続かないのでしょうか。その理由は、準備に時間がかかるからです。
After: 朝の散歩が続かないのは、準備に時間がかかるからです。
Legitimate when: FAQ, interviews, lectures, or a question the text leaves open.

### R8. Staged short lines and maxims (strong)
Clipped fragments and runs of 体言止め for drama, or a closing maxim of the type XはYのZだ.
Before: 速い。軽い。迷わない。道具とは、思考の延長である。
After: 速くて軽く、操作にも迷わない道具です。
Legitimate when: one short sentence lands a point, in advertising, lyrics, or news with occasional 体言止め. If the maxim carries a claim of the author's, keep the claim in plain words.
Also, one short sentence per line all through an article. Join lines that belong together; leave posts, poems and notices alone.

### R9. Tacked-on interpretation (strong)
A fact, then これは〜を示しており / 〜を物語っています with a meaning nothing supports.
Before: 来場者は前年より200人増えました。これは地域の関心の高まりを物語っています。
After: 来場者は前年より200人増えました。
Legitimate when: the inference is argued or is the author's thesis. Then use plain words (関心が高まったためと見ています).
Also, explaining what the reader can see. Before: 診療所は土曜も開きます。つまり、土曜でも受診できるということです。
After: 診療所は土曜も開きます。

### R10. Formula opening (strong)
近年、〜が急速に進展しています / 現代社会において / デジタル時代において. Fits any topic.
Before: 近年、働き方の多様化が急速に進む中、当社は週3日の在宅勤務を始めました。
After: 当社は週3日の在宅勤務を始めました。
Legitimate when: the trend is dated or measured and the text depends on it. 近年 alone is an ordinary word.
Also, an opener for everybody, or 想像してみてください. Before: 初めての方も経験者の方も、ナメクジには悩まされるものです。鉢は銅のテープで守れます。
After: ナメクジから鉢を守るには、銅のテープが使えます。

### R11. Formula closing (strong)
今後の発展が期待されます, いかがでしたか, ぜひ参考にしてください, or a このように〜 recap.
Before: 図書館は夜9時まで開館します。このように、今後ますます便利になることが期待されます。
After: 図書館は夜9時まで開館します。
Legitimate when: the ending adds a decision, date, condition or limit, or a sourced forecast. いかがでしたか is an old SEO-blog habit, not proof of a machine; it is still worth cutting.
Also, a call for comments that fits any post (皆さんはどう思いますか？コメントで教えてください). Cut it, or ask the one thing the writer wants to know.

### R12. Same template in every paragraph (medium)
Claim, 例えば, significance, repeated; or headings every few lines whose first sentence repeats them.
Before: ## 料金　料金は重要です。月額は500円です。
After: ## 料金　月額は500円です。
Legitimate when: reference pages, comparisons and reports where parallel form helps.
Also, sealed paragraphs that could be shuffled: 定義, メリット, 注意点 at equal length, none leaning on the one before. Group what belongs together. If a link is missing, report it; do not invent a だから.

### R13. Colon reveal (medium)
A short set-up, a colon, then the "surprise": 驚きなのは：, オチ：, 実は：.
Before: 工事は3日で終わりました。驚きなのは：費用がゼロだったこと。
After: 工事は3日で終わり、しかも費用がかかりませんでした。
Legitimate when: a label in a list, a definition, a cited heading, or one deliberate use in a short post.

### R14. Definition by metaphor (medium)
XはYの設計図だ, 信頼の通貨, 組織の鼓動, 〜の羅針盤 give an ordinary link the shape of a law.
Before: 朝礼は職場の鼓動であり、日報は信頼の通貨です。
After: 朝礼は職場を動かし、日報は信頼を支えています。
Legitimate when: a settled image (日本の屋台骨 in a headline), a textbook definition, or an image the text explains and uses. Keep the claim under the image.

### R15. Challenges-and-hope formula (strong)
Vague trouble is balanced by vague progress: さまざまな課題は残るものの、今後の発展が期待されます.
Before: 駐輪場の不足など課題は残るものの、市の自転車施策は着実に前進しており、今後に期待が高まります。
After: 市の自転車施策は前進していますが、駐輪場はまだ足りません。
Legitimate when: both sides are concrete and weighed. Keep every named problem. 百年に一度の変革期 as an opener is the same habit.

### R16. Stated moral (medium)
The story is told, then its lesson: この経験から〜の大切さを学びました, この話が教えてくれるのは.
Before: 傘を忘れて、駅で1時間雨宿りをしました。この経験から、準備の大切さを学びました。
After: 傘を忘れて、駅で1時間雨宿りをしました。
Legitimate when: reviews, reflections and school reports ask for it, the lesson is not obvious, or it is the only claim the author makes. Never supply a moral.

### R17. Recap signals and restating (medium)
結論として, まとめると, 総じて, 言い換えれば, つまり, followed by what was just said.
Before: 木の床は冬も冷たくなりにくい素材です。言い換えれば、冬でもひんやりしにくい床なのです。
After: 木の床は冬も冷たくなりにくい素材です。
Legitimate when: a long report sums up, or つまり introduces a real consequence or a plainer wording for lay readers.

### R18. Guessing at the reader's worry (medium)
〜と感じている方も多いのではないでしょうか, 〜でお悩みではありませんか before the answer.
Before: 「予約は難しそう」と感じている方も多いのではないでしょうか。予約は電話1本でできます。
After: 予約は電話1本でできます。
Legitimate when: sales pages, advice columns, or the worry is the subject. Also cut the phantom critic (〜と思われるかもしれませんが) unless the objection is a real one.

### R19. Social-media hooks (medium)
知らないと損, 保存必須, 神アプデ, 未来の自分が感謝する in text that is meant to inform.
Before: 知らないと損！保存必須の裏ワザです。窓の溝は古い歯ブラシで掃除できます。
After: 窓の溝は古い歯ブラシで掃除できます。
Legitimate when: ads and personal posts that want this tone. A shock figure with no source (93%の人が知らない) is a claim: leave it and ask where it comes from.

### R20. Nuance announced, not given (medium)
実はもう少し複雑です, より正確に言えば, then the same claim again.
Before: 在宅勤務で通勤時間は減ります。ただ、現実はもう少し複雑です。移動がなくなるぶん、時間に余裕が生まれます。
After: 在宅勤務で通勤時間は減り、時間に余裕が生まれます。
Legitimate when: a real condition or correction follows. Then keep the condition and drop only the preface.

**Register and voice**

### T1. Drift between です・ます and だ・である (strong)
Styles switch inside running text with no reason. Unify to the style the document mostly uses.
Before: 受付は9時に始まります。混雑するため早めの来場が望ましい。駐車場はありません。
After: 受付は9時に始まります。混雑するため、早めにお越しください。駐車場はありません。
Legitimate when: quotations, lists, captions, tables, and essays or blogs where the author slips into 常体 for inner speech on purpose.

### T2. Same ending again and again (medium)
Several sentences in a row end in 〜ています。 or 〜です。 Vary inside the chosen style: join sentences, or use a verb instead of noun + です.
Before: 店は駅前にあります。人気があります。駐車場もあります。
After: 駅前の人気店で、駐車場もあります。
Legitimate when: procedures and specifications. Do not alter tense or aspect for variety: している may be a real ongoing state.
Also, a string of 〜ています. Before: 市は歩道を広げています。街灯も増やしています。花壇も整えています。
After: 市は歩道を広げ、街灯を増やし、花壇も整えています。

### T3. Stacked or reflex hedges (medium)
可能性があると言えるかもしれません, or と言えるでしょう on a plain fact.
Before: この方法は、費用を抑えられる可能性があると言えるかもしれません。
After: この方法なら、費用を抑えられるかもしれません。
Legitimate when: one hedge matches real uncertainty. Keep one; never turn 可能性がある or 示唆される into a flat statement. と考えられる is normal in papers, and one と言えるだろう in a column or review.
Also, the author's own view dressed as a finding. Before: 本稿の筆者としては、この設計が有効であると考えられる。
After: 筆者は、この設計が有効だと考える。
Also, double negatives with no shade of meaning. Before: 予約なしでも入れないわけではありません。
After: 予約なしでも入れることがあります。 (Partial negation is a limit: keep it as one.)

### T4. Politeness inflation (medium)
させていただく where nobody gives permission and nobody benefits, でございます in articles, double honorifics (お読みになられる).
Before: 本ページでは、使い方をご説明させていただきます。
After: このページでは使い方を説明します。
Legitimate when: customer service, apologies, formal notices, or permission is involved (休業させていただきます is widely accepted). お召し上がりになる and お伺いする are established. Do not flatten keigo in a letter to a client.

### T5. Assistant residue (strong)
素晴らしいご質問ですね, 以下に〜を作成しました, knowledge-cutoff notes, unfilled [会社名] slots.
Before: 承知しました。以下に案内文を作成しました。展示は10月3日に始まります。
After: 展示は10月3日に始まります。
Legitimate when: a real chat, support mail or transcript. If a cutoff note covers a doubtful figure, delete the note and tell the user which figure.
Also, praise or a recap of the reader's words. Before: おっしゃる通り、送料は気になりますよね。とても鋭いご指摘です。5,000円以上は送料無料です。
After: 5,000円以上は送料無料です。 (In a complaint, one specific sentence of acknowledgement stays.)

### T6. Editorial stiffness in everyday text (medium)
と言わざるを得ない, 鑑みるに, 一助となれば幸いである, 感は否めない in a guide or a blog post.
Before: 朝晩の冷え込みに鑑みるに、早めの衣替えが望ましいと言わざるを得ない。
After: 朝晩は冷え込むので、早めに衣替えをしたほうがよい。
Legitimate when: papers, editorials, legal and official text. One stiff passage inside a casual text usually comes from pasting: bring it towards the author's voice, not the reverse.

### T7. あなた and constant invitations (medium)
あなたの for "your", and 〜してみましょう closing each section. Japanese leaves the reader unnamed.
Before: あなたの好みに合わせて、あなただけの一杯を見つけてみましょう。
After: 好みに合う一杯を見つけてください。
Legitimate when: advertising copy, quizzes, letters to one person, teaching material.

### T8. Guess dressed as knowledge (strong)
詳細は公表されていませんが、〜と思われます: a gap in the facts is filled with something plausible.
Before: 創業年は公表されていませんが、長く地域に親しまれてきた老舗と思われます。
After: 創業年は公表されていません。 (Tell the user the rest was a guess.)
Legitimate when: a named person makes the estimate, or the grounds are given.

### T9. Caveats nobody asked for (weak-alone)
効果には個人差があります, 専門家にご相談ください attached to a statement that did not need them.
Before: 玄関の壁を白く塗りました。仕上がりは状況によって異なりますので、専門家にご相談ください。
After: 玄関の壁を白く塗りました。
Legitimate when: health, law, money, safety, or a real limit on the claim. Then it is frozen. When unsure, keep it.

**Formatting**

### F1. Bold label + colon bullets (strong)
- **速度：**〜 on every line, chopping prose into cards.
Before: - **軽さ：** 本体は300gです　- **電池：** 10時間使えます
After: 本体は300gで、電池は10時間使えます。
Legitimate when: parameter lists, glossaries, spec sheets. In a real list, remove the bold and keep the label.
Also, bullets that only name virtues. Before: - 安定性の向上　- 書き出しの高速化　- 検索の改善
After: 新しい版は前より安定し、書き出しが速く、検索も改善しました。 (In a changelog the list can stay.)
Also, a bold **注意：** or **ポイント：** on every other paragraph. Keep the one that warns.

### F2. Scattered or broken bold (medium; broken bold is strong)
Several bold phrases per paragraph. In CommonMark, `まず**「予約」**を` leaves the asterisks visible, because `**` sits between a bracket and a letter.
Before: まず**「予約」**を押し、**日時**を選び、**確定**します。
After: まず「予約」を押し、日時を選んで確定します。
Legitimate when: warnings, UI labels. To keep the bold, put the brackets outside: 「**予約**」を.
Also, bold inside a heading. The heading is already emphasis: remove it.

### F3. Colon after a predicate (weak-alone)
"Do the following:" becomes 次のように設定します：. A Japanese sentence ends in 。
Before: 次の順に設定します：
After: 次の順に設定します。
Legitimate when: a noun label takes the colon (使用例：, 日時：). Before a code block it is common in software documentation; follow the project.
Also, a lone connective before a list. Before: 持ち物があります。具体的には。
After: 持ち物は次のとおりです。

### F4. Dash insertions (medium)
English asides set off with — or ――.
Before: 新店舗――駅の東口にあります――は来月開きます。
After: 駅の東口にある新店舗は、来月開きます。
Legitimate when: fiction, essays and subtitles use ―― for a pause. Never replace the long-vowel mark ー.

### F5. 「」 around ordinary words (medium)
Brackets for emphasis: 「つながり」を大切にする「学び」の場. They make plain words sound coined.
Before: この講座は、「気づき」を通じて「自分らしさ」を育てます。
After: この講座は、気づきを通じて自分らしさを育てます。
Legitimate when: quotation, UI labels, a term being defined or discussed, real irony.

### F6. Decorative emoji (medium)
✅ 🚀 💡 at the head of headings and bullets.
Before: 🚀 新機能：下書きを自動で保存します
After: 新機能：下書きを自動で保存します
Legitimate when: social posts, chat, or a brand that writes this way.

### F7. Over-structured short text (medium)
概要, 特徴, メリット, まとめ over two lines each, headings that skip a level or repeat the title, a rule between all sections, or a drama heading (〜の真実).
Before: ## 概要　朝市を開きます。　## 特徴　野菜が買えます。　## まとめ　日曜の朝市です。
After: 日曜に朝市を開きます。野菜が買えます。
Legitimate when: manuals, reports with a fixed form, and long pages people scan. Order by what the reader needs, not by the template.

### F8. Chinese forms in Japanese text (strong)
Simplified characters (说明, 应用) or Chinese words used as if Japanese (视频 for 動画).
Before: 设定画面で言語を選びます。
After: 設定画面で言語を選びます。
Legitimate when: Chinese names, quotations, language teaching. Old or variant forms in names (國, 髙, 﨑) are not errors.

## Word and phrase list

Tier 1: usually worth changing in informative prose. Tier 2: act on clusters only.

| Word or phrase | Plainer choice | Tier |
|---|---|---|
| 極めて重要な役割を果たす | say what it does | 1 |
| 今後ますます重要になる | cut, or give the reason in the text | 1 |
| さらなる発展が期待されます | cut | 1 |
| 現代社会において / デジタル時代において | cut | 1 |
| 急速に変化する時代 | cut, or name the change | 1 |
| 可能性を解き放つ / 切り開く | 引き出す, 生かす | 1 |
| 次のレベルへ引き上げる | 高める, 伸ばす | 1 |
| 未来を切り拓く / 無限の可能性 | cut, or name the result | 1 |
| 多様なニーズに応える | name the need, or cut | 1 |
| 見ていきましょう / いかがでしたか | cut | 1 |
| 素晴らしいご質問 | cut | 1 |
| 革命的な / 究極の | cut, or state the difference | 1 |
| ゲームチェンジャー / パラダイムシフト | 転機, 大きな変化 | 1 |
| 新たな価値を創出する / より良い未来 | name the result, or cut | 1 |
| 潜在能力を最大限に引き出す | 生かす, or say what improves | 1 |
| 業界を再定義する / 常識を覆す | say what changed | 1 |
| 新たな基準を打ち立てる / 根本的に変革する | say what changed | 1 |
| 知らないと損 / 保存必須 | cut | 1 |
| 物語っています / 浮き彫りにしています | わかります, or cut | 2 |
| と言えるでしょう | です, だ | 2 |
| 注目を集めています | say who noticed, or cut | 2 |
| ぜひ参考にしてください / お役に立てれば幸いです | cut outside letters | 2 |
| 活用する | 使う, 生かす | 2 |
| 実現する | できる, かなう | 2 |
| 促進する / 推進する | 進める, 増やす | 2 |
| 提供する | 出す, 用意する, ある | 2 |
| 向上させる | 上げる, 高める | 2 |
| 貢献する / 寄与する | 役立つ | 2 |
| につながります | なります, or state the result | 2 |
| が求められます | 必要です, or say who must act if the text does | 2 |
| 包括的 / 総合的 / 多角的 | 全体の, or cut | 2 |
| スムーズに / 柔軟に / シームレスに | cut, or say how if the text does | 2 |
| まとめると / 総じて / 本質的に | cut | 2 |
| こうした中 / これを踏まえて | cut, そこで | 2 |
| 寄り添う / 刺さる / 解像度が高い | say what is done or became clear | 2 |
| ソリューション | 製品, 仕組み, 方法 (whichever the text means) | 2 |
| シナジー / モメンタム / アジェンダ | 相乗効果 / 勢い / 議題 | 2 |
| 結論として / 総じて / 言い換えれば | cut | 2 |
| テクノロジーの進化により / 社会の変化に伴い | name the change, or cut | 2 |
| 長期的に見ると / 多角的に見ると | give the period or the angle, or cut | 2 |
| 理解を深める | 知る, わかる | 2 |
| 新たな選択肢となる | say what one can now choose | 2 |
| 大きなメリットがあります | name the benefit | 2 |
| 最適な / 本質的な / 効果的な | say for whom or why if the text does, or cut | 2 |
| 課題解決に貢献する | say which problem is solved | 2 |
| 画期的な / 次世代の / 珠玉の | say what is new, or cut | 2 |
| 民主化する (of a tool) | 誰でも使えるようにする | 2 |
| に落とし込む / 効いてくる (figurative) | say what is done or what changes | 2 |
| イノベーティブ / トランスフォーメーション / サステナブル | 新しい / 変革 / 長く続けられる | 2 |
| となっております / という位置づけです | です | 2 |
| の観点から / に基づいて (stacked) | で, から, をもとに | 2 |
| 周知の通り / と言わざるを得ない / と言っても過言ではない | cut in everyday text; fine in editorials and speeches | 2 |

完全に, 適切な, 必要に応じて, 大幅に and 最高の are too common to act on.

## Frozen words

Losing one of these changes the claim. The first three groups are counted by `freeze.py`.

- **Negation:** ません, なかった, ではない, ではなく, しない, できない, いない, せずに. Also 〜ず, 〜まい, 〜わけではない (partial negation: "not that…").
- **Certainty:** かもしれ(ない), 可能性があ(る), と思われ(る), と考えられ(る), とみられ(る), とされてい(る), おそらく, たぶん, はずだ / はずで(す), 見込み, 予定, 目指(す), およそ, ほぼ. Also 約, 〜という, 〜らしい, 〜ようだ, 〜おそれがある, which the script cannot count safely.
- **Limits and conditions:** 以上, 以下, 未満, 以内, のみ, に限り / に限ら(ない), 最大, 最低, 少なくとも, ただし, 場合, を除き / を除く, 原則, 一部, ほとんど, 必ず. Also だけ, まで, しか〜ない, 限り, 等.
- **Boundaries:** 以上 / 以下 include the number, 未満 / 超える exclude it. 5年ぶり and 5年目 count differently. Never swap them.
- **Obligation:** しなければならない, してはならない, ものとする, することができる, 努めるものとする.

## Typography and orthography

- **Punctuation:** full-width 、 and 。 with no space after them. ， for 、 is allowed in horizontal official and academic text, and some technical fields use ，．; if the document does so throughout, keep it. Do not mix.
- **Quotation marks:** 「 」, nested 『 』, which also marks book and film titles. “ ” is used sparingly in some house styles. Official documents put 。 before a closing 」 when a whole sentence is quoted (「決める。」と発言した); most publishing and web text does not. Follow the document.
- **Parentheses:** full-width （ ） around Japanese text is the usual norm; half-width is common on the web. Make it uniform.
- **! and ?:** full-width ！？ in edited prose. If a sentence follows, leave one space (full- or half-width). No 。 after them.
- **Dash:** ― or ―― marks a pause, mostly in literary text. ー is a letter, − is minus, 〜 is a range.
- **Ranges:** 10〜20人, 9時〜17時. Two code points exist (〜 U+301C, ～ U+FF5E); keep the one in use. Not a half-width ~.
- **Ellipsis:** …… in print, a single … is common on the web. Not `...` or ・・・ in edited prose.
- **Middle dot:** ・ separates parallel nouns and parts of foreign names (マルコ・ポーロ), and may head list items.
- **Spaces:** none between Japanese words. A half-width space between Japanese and Latin text (iPhone を) is a house choice: many style guides omit it, some platforms add it. Keep whichever dominates; it is not a tell.
- **Digits:** Arabic numerals in horizontal text, commas for thousands (12,500円). Large numbers take 万, 億, 兆 (3億5,000万円 or 3億5000万円). Kanji in fixed words and native counting (一人, 二者択一, 数十人); 1つ and 一つ are both seen.
- **Dates and time:** 2026年4月1日（水）, 午後3時 or 15時, 3か月 or 3カ月. Era years (令和8年) are normal in official documents; do not convert unless asked.
- **Currency and percent:** 1,000円 or ¥1,000, not both; 30% or 30％, one form throughout.
- **Headings:** usually no 。; noun endings are normal. "〇〇：完全ガイド" is a translated heading; 〇〇の使い方 is plainer.
- **Emphasis:** italics are not a Japanese convention. Print uses 傍点, the web sparing bold.
- **Kana or kanji:** function words are often in kana (こと, とき, ため, ください, できる), but usage varies. Unify within the document; do not rewrite a consistent 様々 or 出来る in personal writing.
- **Long vowels:** サーバー, ユーザー, コンピューター are the general form; サーバ, ユーザ survive in engineering and patents. Unify, do not "correct" a house style.
- **Okurigana:** variants exist (申し込み / 申込み / 申込). Match the document; fixed terms (申込書) stay.

## Register notes

- **Take the style from the input.** Guides, mail and product text mostly use です・ます; news, papers, reports and many essays use だ・である. Never convert unless asked.
- **である and だ differ.** である is expository, bare だ is blunter and more personal. Do not swap them in bulk.
- **Lists may differ from the body.** Noun endings or 常体 in bullets under 敬体 prose are fine if the list is uniform.
- **Keigo has direction.** 尊敬語 raises the other party, 謙譲語 lowers one's own side. Check who acts before changing いただく / くださる or 伺う / いらっしゃる. 弊社 is humble, 当社 neutral.
- **First person is identity.** 私, 僕, 俺, 筆者 stay as written. Delete repeats, do not swap.
- **Casual forms** (〜してる, ら抜き 見れる, ぶっちゃけ) belong to the author or not at all: leave them, never add them.
- **Role language and dialect.** Keep わ, ぜ, じゃ and 関西弁 where the source has them; do not add them.
- **Protected wording.** Contracts, rules and specifications: offer changes as suggestions only.

## Do not over-correct

- **Do not strip every することができる, において or によって.** One in a paragraph is ordinary Japanese, and in law and papers they are standard.
- **Do not delete connectives in bulk.** Without しかし, ただし or そのため the reader loses the logic, and freed sentences turn into a row of short stumps.
- **Do not mix です・ます with だ・である for liveliness.** Vary by joining sentences, not by switching style.
- **Do not put a subject into every sentence** to be "clear", and do not remove the one that shows who changed.
- **Do not replace settled katakana or Sino-Japanese terms** with long native paraphrases. 導入, 確認 and 提供 are everyday words.
- **Do not turn と考えられる, とみられる or という into plain です.** They carry the evidence level.
- **Do not make text explicit.** No added background, referents, links or emphasis the source leaves to the reader.
- **Do not sharpen or coarsen words.** 考え is not 思惑 or 本音; 男性 and 男 differ. Keep irony and period tone; a smooth, neutral version of a voiced text is a loss.
- **Do not thin out terms** to sound natural. For lay readers add a short gloss only if the text supplies it.
- **Do not make text casual to make it human.** No added ね, よ, 笑 or 正直.
- **Do not normalise 「」, 〜, ・, or Japanese–Latin spacing** that is already consistent.
