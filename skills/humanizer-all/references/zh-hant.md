# Traditional Chinese (zh-hant): Taiwan and Hong Kong

Norms checked against Taiwan's Ministry of Education punctuation guide and Hong Kong usage. Scan rules tested on about 168,000 Chinese characters of human-written text.

**Settle the variety first.** Taiwan (`zh-TW`) is the default; Hong Kong (`zh-HK`) has its own vocabulary and glyphs. Patterns marked **TW only** damage Hong Kong text, where 軟件, 網絡, 裏 and 着 are correct. When running the scanner, always say which one you mean:

- Taiwan: `scan.py --lang zh-hant --variant tw <file>`
- Hong Kong: `scan.py --lang zh-hant --variant hk <file>` (skips every Taiwan-only rule)

Without `--variant` the scanner assumes Taiwan. Do not convert Simplified input to Traditional, or Taiwan text to Hong Kong text, unless asked.

## What is specific to this language

- There are two separate faults: machine tone, and mainland wording left after conversion from Simplified Chinese. A text can have either one alone. Check both.
- Many mainland words are also Taiwanese words with another meaning (文件, 程序, 項目, 質量, 水平, 通過). Read them; do not replace them mechanically.
- Some pairs are swapped between regions (row and column, 兆). A wrong "fix" there changes a fact.
- One Simplified character can stand for several Traditional ones (发 → 發 or 髮, 复 → 復 or 複), so conversion leaves plausible-looking errors.
- Chinese links clauses into topic chains with commas and drops the repeated subject. English-shaped output puts a full stop after each clause and starts again with the same noun or 它.
- Common calques: 進行 plus a verb, 是一個…的, 當…的時候, stacked 的, 被 for neutral events, 使得…成為可能.
- Paired connectives (因為…所以, 雖然…但是), four-character phrases, 首先 / 其次 / 最後, 本, 該 and 予以 are legitimate. Density and emptiness are the fault, not presence.
- Taiwan has its own human boilerplate (懶人包, 小編, …的部分, 做一個…的動作). Models copy it and people really use it, so judge by register.

## Patterns

"Also" lines are variants of the same habit that need their own repair. When in doubt, ask whether the sentence would fit another shop, town or product unchanged: if so, use a fact the text already has, or cut it.

### Regional leakage

### R1. Mainland vocabulary (TW only): strong
Ordinary words from Simplified sources. Taiwanese readers notice at once and assume a converted text.
Before: 用戶可以在後台上傳視頻，默認保存在服務器上。
After: 使用者可以在後台上傳影片，預設儲存在伺服器上。
Legitimate when: quotations; names of products, laws and organisations; the interface text of a mainland product; a word under discussion. 網絡 is also used in Taiwan for figurative or scientific networks (貿易網絡).
Also keep what belongs to China: 微信小程序, 《個人信息保護法》, 高考 or 北京地鐵 have no Taiwanese equivalent to swap in.

### R2. False friends (TW only): medium
The word exists in Taiwan with another meaning, so blind replacement breaks correct text.
Before: 這個項目的文件都存在雲端，打開程序後，通過密碼就能讀取。
After: 這個專案的檔案都存在雲端，打開程式後，輸入密碼就能讀取。
Legitimate when: 書面文件, 法律程序, 清單中的項目, 水平線, 物體的質量, 通過法案, 統計數據, 電信用戶, 默認 as tacit consent.

### R3. Swapped technical pairs (TW only): medium
Row is 列 in Taiwan and 行 on the mainland; column is 欄 or 行 in Taiwan and 列 on the mainland. "Parallel" is usually 平行. 10¹² is 兆 in Taiwan and 萬億 on the mainland and in Hong Kong, while mainland 兆 can mean "mega".
Before: 表格共有 20 行、5 列（20 rows, 5 columns），總金額 3 萬億元。
After: 表格共有 20 列、5 欄（20 rows, 5 columns），總金額 3 兆元。
Legitimate when: the origin is unknown. Then do not swap; ask outside the text.
Also, parallelism and concurrency. Mainland 並行 is parallel (平行), and mainland 並發 is concurrent (並行). Before: 八個核心並行計算。（in parallel） After: 八個核心平行運算。

### R4. Mainland business jargon (TW only): strong
賦能, 抓手, 閉環, 顆粒度, 底層邏輯, 降本增效. A regional leak and empty wording at once. A Taiwanese synonym does not help; say what happens.
Before: 我們用這套工具賦能業務團隊，形成從接單到出貨的閉環。
After: 業務團隊可以用這套工具，從接單一路處理到出貨。
Legitimate when: quoted, or literal engineering (閉環控制). 對標 is spreading in Taiwanese business media: weak on its own.

### R5. Mainland internet voice (TW only): strong
絕絕子, 保姆級, 乾貨, 誰懂啊, yyds, 建議收藏.
Before: 姐妹們！這份保姆級報稅教程全是乾貨，建議收藏！
After: 這份報稅教學寫得很詳細。
Legitimate when: a joke, or an audience on mainland platforms. Do not substitute Taiwanese slang the author did not use.

### R6. Mainland function words (TW only): medium
早上好, 給到您, 咱們, 這兒. The nouns were localised and the grammar was not.
Before: 早上好，方案明天給到您，咱們先確認一下時間。
After: 早安，方案明天會給您，我們先確認一下時間。
Legitimate when: dialogue. 咱們 and 那兒 also occur in literary and older Taiwanese prose, so they are weak alone.

### R7. Units and foreign names (TW only): medium for names, weak for units
Taiwan writes 平方公尺, 公分, 公里, 川普, 雪梨, 紐西蘭, 義大利.
Before: 特朗普下榻的套房有 120 平方米，離會場 3 千米。
After: 川普下榻的套房有 120 平方公尺，離會場 3 公里。
Legitimate when: quotations; 百米賽跑; 奈米. Rename the unit only. Converting to 坪 changes the figure.

### R8. Wrong character after conversion: strong
An error in any register and either region, not a style choice. Non-Taiwanese glyphs (裏, 着, 綫) belong here for Taiwan only.
Before: 理發後請回復信件，並把資料匯整到日歷。
After: 理髮後請回覆信件，並把資料彙整到日曆。
Legitimate when: both forms are accepted (瞭解 / 了解, 周末 / 週末, 佔 / 占, 盡快 / 儘快). Keep the author's and make the document consistent.

### Vocabulary

### V1. Empty lead-ins: weak-alone, medium in clusters
值得注意的是, 值得一提的是, 不可否認, 眾所周知 as openers. They announce importance instead of showing it.
Before: 值得注意的是，這項補助只到六月底。
After: 這項補助只到六月底。
Legitimate when: it separates an exception from a rule, or opens a real warning. 眾所周知的 as a plain adjective is normal, and news writers do use 值得注意的是 once in a while.

### V2. Inflated significance: medium
標誌著, 全新里程碑, 至關重要, 前所未有, 開啟新篇章 attach historic weight to a routine event.
Before: 第二家門市週五開幕，標誌著品牌邁入全新里程碑。
After: 第二家門市週五開幕。
Legitimate when: the text documents a first or a turning point, or 里程碑 is a project-management term.
Also a reaction prescribed to the reader: 發人深省, 令人深思. Before: 館方去年收到 90 封抱怨信，令人深思。 After: 館方去年收到 90 封抱怨信。

### V3. Promotional adjectives: medium
令人驚豔, 無與倫比, 極致, 完美融合, 不二之選. They fit any product, so they say nothing about this one.
Before: 這款極致輕巧的行動電源只有 180 公克，堪稱旅人的不二之選。
After: 這款行動電源只有 180 公克，適合旅行時攜帶。
Legitimate when: the author marks it as an opinion, or evidence follows. Keep calls to action (立即報名, 限額 30 名) on sales pages.
Also the clipped benefit tag, 省時又省力, 輕鬆搞定, 不再煩惱. Before: 線上掛號只要兩分鐘，省時省力，輕鬆搞定。 After: 線上掛號只要兩分鐘。
Also borrowed superlatives, 天花板等級, 教科書級, 像外科手術般精準. Before: 他的刀工堪稱業界天花板，一條魚三分鐘就片好。 After: 他刀工很好，一條魚三分鐘就片好。

### V4. Press-release boilerplate: medium
全方位, 一站式, 攜手, 共創雙贏, 注入新活力, 擘劃藍圖. Native Taiwanese wording, so a vocabulary check passes it.
Before: 本公司攜手三家物流業者，提供全方位一站式服務，共創多贏。
After: 本公司與三家物流業者合作，提供服務。
Legitimate when: a slogan or a formal greeting. If the source never says what 一站式 covers, ask the author.

### V5. Unnamed authority: medium
研究顯示, 專家指出, 業界普遍認為 with no study, name or link. Do not delete the attribution: that turns a reported claim into the author's own. Remove stacked authorities, keep one, and ask for the source outside the text.
Before: 研究顯示，專家也普遍指出，六成小店曾因庫存記錯而虧損。
After: 研究顯示，六成小店曾因庫存記錯而虧損。
Tell the author: which study is this? Never supply one yourself.
Legitimate when: a citation follows, or the source was named just before.

### V6. Avoiding 是 and 有: weak-alone
扮演…角色, 作為, 擁有, 坐擁 where a plain verb is enough.
Before: 圖書館作為社區的學習空間，擁有三間自習室。
After: 圖書館是社區的學習空間，有三間自習室。
Legitimate when: 作為 means "in the capacity of"; 設有 in regulations and facility notices.

### V7. Synonym cycling: medium
One person or thing gets a new label in each sentence. Chinese repeats the noun or drops it.
Before: 陳店長每天五點到店。這位店長先揉麵團，該名負責人七點開門。
After: 陳店長每天五點到店，先揉麵團，七點開門。
Legitimate when: the second label adds information.

### V8. Stacked hedges: medium
可能會在一定程度上, 或許可能. One hedge says the same.
Before: 新班表可能在某種程度上或許會減少加班。
After: 新班表可能會減少加班。
Legitimate when: each qualifier limits something different. Never remove the last hedge.
Also one caveat in every section, 僅供參考, 不宜過度推論. State a limit once, where it belongs, and again beside a conclusion that depends on it (在 30 名受試者中). Two different limits both stay.

### V9. Strings of intensifiers: weak-alone
非常, 十分, 極其, 極致 in sentence after sentence. Swapping 極其 for 非常 changes nothing.
Before: 這條路線非常平緩，風景極其優美，十分適合長輩。
After: 這條路線平緩，風景優美，很適合長輩。
Legitimate when: the degree is the point, or it is the author's speech. Bare adjectives often need 很; that is grammar, not emphasis.

### V10. Engineer or diagnostician pose: medium, strong in clusters
兜住, 收口, 坐實, 根因, 落盤, 揪出來, 掰開揉碎, 補一刀: ordinary work told as an incident report or an operation. Mostly mainland wording too.
Before: 我把問題揪出來了，根因坐實是濾網太髒，洗一洗就能收口。
After: 原因找到了：濾網太髒，洗一洗就好。
Legitimate when: a real incident report, or a concrete technical object (日誌落盤, 閘道器接住尖峰請求).

### V11. Vague link: medium
有著密切的聯繫, 息息相關, 密不可分, although the text itself says what the relation is.
Before: 他與這間劇團有著密切的聯繫，2015 年起負責燈光。
After: 他從 2015 年起負責這間劇團的燈光。
Legitimate when: the relation is unknown. Then keep the vague word: 有關 is not 導致, and 參與 is not 負責.

### V12. Applause without content: medium
廣受好評, 備受矚目, 引發熱烈討論: attention is reported instead of what was said.
Before: 這門課備受矚目，廣受學員好評，第一期有 45 人報名。
After: 這門課第一期有 45 人報名。
Legitimate when: a rating, award, sales figure or named outlet follows. Tell the author what was cut and ask for one.

### V13. Four-character stacking: medium
Several four-character phrases saying one thing. The rhythm is native; the padding is not.
Before: 師傅一絲不苟、精益求精、盡心盡力，每道焊點都檢查兩次。
After: 師傅一絲不苟，每道焊點都檢查兩次。
Legitimate when: each item adds something (數量不變、順序不變), or in couplets, speeches and literary prose.

### V14. Label nobody explained: medium
A coined compound (內容資產化, 雙軌陪跑機制), or an everyday thing under a grand name. The reader has to guess.
Before: 我們採用「備料出餐一體化」機制，也就是同一組人備料和出餐。
After: 我們由同一組人備料和出餐。
Legitimate when: a term of the trade, or a name the text defines and then uses. If the meaning is not in the text, ask.

### V15. Lifestyle-brand warmth: medium
有溫度的, 質感生活, 儀式感, 職人精神, 用心陪伴. The house style of Taiwanese shop copy; models apply it to anything.
Before: 我們用心打造有溫度的早餐，為你的日常增添儀式感。蛋餅皮每天早上現擀。
After: 我們的蛋餅皮每天早上現擀。
Legitimate when: the client chose it as the brand voice. One such word beside a fact is ordinary.

### Syntax and calques

### S1. 進行, 做出, 加以 plus a verb: medium when repeated
The "conduct an analysis of" shape. The real verb is demoted to a noun.
Before: 我們將對問卷結果進行分析，並對流程做出調整。
After: 我們會分析問卷結果，並調整流程。
Legitimate when: official documents, ongoing processes (手術進行中), or a noun with a long modifier. The spoken Taiwanese 做一個確認的動作 is human; trim it in writing.

### S2. 的 chains: weak-alone
English post-modifiers piled in front of one noun. The reader holds everything until the end.
Before: 這是一個能幫助新手的快速完成報稅的線上的工具。
After: 這個線上工具能幫新手快速完成報稅。
Legitimate when: the 的 belong to different phrases, or literary prose uses the rhythm.

### S3. 是一個…的 for simple statements: weak-alone
The English article translated.
Before: 台南是一個適合步行的城市，它提供了很多小吃。
After: 台南適合步行，小吃也很多。
Legitimate when: counting (只有一個例外), or relaxed speech.

### S4. 它 opening sentence after sentence: medium
Chinese drops the subject or repeats the name.
Before: 這套系統管理庫存。它會記錄進貨。它也提供報表。
After: 這套系統管理庫存，會記錄進貨，也提供報表。
Legitimate when: contrast or real ambiguity. In Taiwan animals take 牠 and deities 祂.
Also the generic English "you". Before: 門診會把號碼牌交給你，病患憑號碼牌領藥。 After: 門診會發號碼牌，病患憑號碼牌領藥。 Keep 你 when it is the reader.

### S5. 當…的時候, 在…的情況下: weak-alone
"When" and "in case of" frames translated in full.
Before: 當你收到通知的時候，請在三天內回覆。
After: 收到通知後，請在三天內回覆。
Legitimate when: the moment is stressed, or a contract states a precise condition. 時 and 後 differ; pick by meaning.

### S6. 被 for neutral or positive events: medium
Traditional usage keeps 被 mostly for something unwelcome. Models use it for every English passive.
Before: 新功能被設計用來縮短等待時間，已經被廣泛使用。
After: 新功能是為了縮短等待時間而設計，已經廣泛使用。
Legitimate when: harm (被偷, 被罰), fixed uses (被稱為, 被視為), unknown agents, method sections. Do not invent a subject to get an active sentence.

### S7. 使得…成為可能, 透過…來: weak-alone
Before: 透過線上表單來報名，使得當天報到成為可能。
After: 用線上表單報名，當天就能報到。
Legitimate when: 透過 names a real channel, once. In Taiwan the preposition is 透過; 通過 means to pass.
Also 讓您能夠, 幫助您輕鬆. Before: 這項服務讓您能夠在超商繳費。 After: 用這項服務，可以在超商繳費。

### S8. English number grouping: medium
Chinese counts by 萬 and 億.
Before: 這條步道每年吸引 2.5 百萬人。
After: 這條步道每年吸引 250 萬人。
Legitimate when: financial tables declare 百萬元 or 千元 as the unit. A related reflex is 最…之一 in every paragraph; where 之一 is a factual limit it must stay.

### S9. 和 joining clauses: medium
和, 與 and 及 join nouns. "And" between two actions becomes a comma, 並, 再 or 也.
Before: 店員核對了訂單和重新列印了收據。
After: 店員核對了訂單，也重新列印了收據。
Legitimate when: short verbs share an object (檢查與更新設定), or 以及 lists duties in formal text.
Also "never X without Y", 不會沒…就…. Before: 編輯不會沒查過出處就刊登照片。 After: 編輯刊登照片之前，都會先查出處。 Keep short set forms (沒查證不引用) and prohibitions; "almost never" is not 每次都.

### S10. Result packed into a noun: medium
實現了…的提升, 完成了對…的整理, 起到了…的作用. S1 swaps one verb; here the whole clause needs turning round. 成為了 and 擁有了 usually lose the 了.
Before: 店家完成了對菜單的調整，實現了等候時間的縮短，從 20 分鐘降到 8 分鐘。
After: 店家調整了菜單，等候時間縮短，從 20 分鐘降到 8 分鐘。
Legitimate when: official wording. A goal stays a goal: 以提升效率為目標 is not 提升了效率.

### S11. Opening without a verb: medium
A noun phrase standing as the first sentence, copied from "A tool that…". Usual in product and project introductions.
Before: 一款專為小型診所設計的掛號系統，讓病患用手機取號。
After: 這是專為小型診所設計的掛號系統，病患可以用手機取號。
Legitimate when: titles, captions, table cells, taglines.

### S12. Frames that delay the point: weak-alone
對於…而言, 從…的角度來看, 在…方面, 在很大程度上, 基於…, 存在…的問題.
Before: 對於素食者而言，在選擇方面，這家店存在菜色偏少的問題。
After: 這家店給素食者的菜色偏少。
Legitimate when: the frame limits the claim (對糖尿病患者而言) or gives a stated reason (基於安全考量).

### S13. Connectives: too many, or the wrong one: medium
此外, 同時, 因此 opening sentence after sentence; or 而且 where the second half is an exception. Name the real relation, and add none the source does not give.
Before: 場館有無障礙坡道，而且坡道常被機車擋住。此外，電梯週一停用。
After: 場館有無障礙坡道，但常被機車擋住，電梯週一也停用。
Legitimate when: manuals and arguments, where the connective carries the logic.

### S14. Empty adverbs and lyrical 著: medium in clusters
持續優化, 積極推動, 全面提升; 彰顯著, 訴說著, 承載著 for a plain statement.
Before: 老街承載著居民的記憶。協會持續積極推動修復，已經修好 12 間店面。
After: 老街有居民的記憶。協會推動修復，已經修好 12 間店面。
Legitimate when: real manner, degree or duration (持續下雨三天); policy papers; one image in a literary essay.

### Rhythm and structure

### T1. 不是 A，而是 B and 不僅…更是: medium; strong when repeated or empty
A contrast with something nobody claimed.
Before: 這不只是一本食譜，更是一場味覺的旅程。書中有 60 道家常菜。
After: 這本食譜有 60 道家常菜。
Legitimate when: the denied half corrects a real misunderstanding (故障的不是主機，而是電源線).
Also the row of denials. Before: 它不是餐廳，不是酒吧，而是一個放鬆的地方。店裡賣簡餐和啤酒。 After: 店裡賣簡餐和啤酒，可以放鬆。
Also 與其說 A，不如說 B and 重點不在 A，而在 B. Turning the frame round (是 B，不是 A) changes nothing: keep the half that says something.

### T2. Era opening: strong for 在這個…的時代, medium for 隨著…的發展
Remove the opening; if nothing is lost it was a warm-up.
Before: 在這個瞬息萬變的時代，記帳方式也日新月異。本文比較三款記帳軟體。
After: 本文比較三款記帳軟體。
Legitimate when: the trend is the topic, or the background is used later. People do open with 隨著.
Also the opener for everybody. Before: 無論你是新手還是老手，都需要一雙好鞋。這雙登山鞋重 420 公克。 After: 這雙登山鞋重 420 公克。

### T3. Announcing the text: medium
本文將帶您深入了解, 讓我們一起來看看, 廢話不多說.
Before: 廢話不多說，讓我們一起來看看怎麼申請。申請要準備身分證和存摺。
After: 申請要準備身分證和存摺。
Legitimate when: a long report needs a roadmap; speech scripts; academic introductions.
Also telling the reader what to notice. Before: 把這兩個數字放在一起，你會發現一件事：平日的客人比假日多。 After: 這兩個數字顯示，平日的客人比假日多。

### T4. Meaning tail: medium
A clause after the fact beginning ，展現了 / 彰顯了 / 體現了, or 這意味著 with no reasoning behind it.
Before: 店家自備 200 個環保杯，展現了對永續的堅定承諾。
After: 店家自備 200 個環保杯。
Legitimate when: the clause gives a real purpose, cause or result, or the text interprets art or history.
Also the inference ladder, 這意味著 → 這說明 → 由此可見. Before: 三月退貨少了一半。這意味著品質變好了，由此可見，換供應商是對的。 After: 三月退貨少了一半，可見換供應商是對的，品質變好了。 Ask who infers, and from what.

### T5. Canned ending: medium
總而言之 with nothing new after it, 未來可期, 讓我們拭目以待, 無限可能. A text may stop at its last concrete sentence.
Before: 第二期工程九月動工。未來可期，讓我們拭目以待！
After: 第二期工程九月動工。
Legitimate when: a long argument reaches a conclusion not yet stated; letters and speeches close by convention (敬祝 商祺).
Also the pep talk. Before: 報名到五月底。與其在原地猶豫，不如勇敢踏出第一步，機會是留給準備好的人，不是嗎？ After: 報名到五月底。
Also the despite-the-challenges formula. Before: 儘管面臨諸多挑戰，我們仍將持續努力，迎接未來。目前最缺的是夜班司機。 After: 目前最缺的是夜班司機。

### T6. Aphorism and false depth: medium
說到底, 本質上, 是一場…的旅程. An ordinary view cast as a poster line.
Before: 說到底，整理房間是一場與自己的對話。先丟掉一年沒穿的衣服。
After: 整理房間時，先丟掉一年沒穿的衣服。
Legitimate when: quoted, or an image of the author's that the text explains. Check that no new slogan took its place.

### T7. Forced threes: medium
Three abstract words where the content has one.
Before: 新版更快速、更智慧、更貼心，開啟檔案的時間少了一半。
After: 新版開啟檔案的時間少了一半。
Legitimate when: there are three separate facts, or steps in order. Do not add or drop a fact to avoid three.
Also grand pairs, 既要…又要…, 有速度也有溫度. Before: 送餐既要兼顧速度，又要兼顧品質，兩者缺一不可。超過 30 分鐘就退運費。 After: 送餐要快，品質也要顧，超過 30 分鐘就退運費。

### T8. Choppy sentences and lost topic chains: medium
A full stop after each clause and the subject restated each time.
Before: 這家店賣麵包。這家店早上七點開門。這家店週一休息。
After: 這家店賣麵包，早上七點開門，週一休息。
Legitimate when: instructions, slides, deliberate emphasis. After 。 the new sentence usually needs its subject back.

### T9. Drama fragments: medium
沒有預兆。沒有退路。 or a stock reaction (我愣了一下) inserted as a cue to feel something.
Before: 停電了。毫無預警。店裡只好提早打烊。
After: 店裡無預警停電，只好提早打烊。
Legitimate when: the reaction really happened and moves the story. Never write one for the author.

### T10. False range: medium
從 X 到 Y where the ends are on different scales, used to sound complete.
Before: 從廚房到人生，從味蕾到心靈，這堂課教你做三種湯底。
After: 這堂課教你做三種湯底。
Legitimate when: both ends share a scale (從 2019 年到 2024 年).

### T11. Invented umbrella claim: medium
A list introduced by the writer's own frame, which does not fit every item.
Before: 退貨原因的差別在於顧客的心態：尺寸不合、寄錯商品、包裝破損。
After: 退貨原因有三種：尺寸不合、寄錯商品、包裝破損。
Legitimate when: the source gives the classification, or every item passes the test.

### T12. Defence against nobody: medium
別誤會, 我並不是說, 或許有人會質疑, where no one objected.
Before: 別誤會，我並不是說電子書不好。這批地圖沒有電子版，只能借紙本。
After: 這批地圖沒有電子版，只能借紙本。
Legitimate when: the objection is real, or the sentence stops a wrong inference (申訴少了，不代表問題少了).

### T13. Verdict or moral at the end: medium
Each paragraph closes on 這才是真正的關鍵 or 這件事告訴我們…. A rewritten slogan is still a slogan.
Before: 店員把退換貨規定貼在門口，糾紛少了八成。這才是服務真正的價值。
After: 店員把退換貨規定貼在門口，糾紛少了八成。
Legitimate when: the line is the author's thesis or adds a judgement not made before. Test: could it end any other paragraph?

### T14. Question answered at once: medium
結果呢？, 為什麼？因為…, 如果我告訴你… as a hinge between sentences.
Before: 為什麼選在週四出貨？因為週四的貨車最空。
After: 我們選在週四出貨，因為那天的貨車最空。
Legitimate when: FAQs, teaching, interviews, comic timing, a question the text really works on.

### T15. The same point again: medium
換句話說, 也就是說, 簡單來說 followed by a paraphrase, or a paragraph that circles one idea.
Before: 停車場假日收費。換句話說，週六、週日停車要付錢。簡單來說，每小時 40 元。
After: 停車場週六、週日收費，每小時 40 元。
Legitimate when: it explains a term or corrects the first version. Collect what each version adds before merging.

### T16. 首先, 其次, 最後 and equal blocks: medium
Any topic cut into three parts of the same length and shape; every paragraph claim, gloss, uplift.
Before: 首先，房租低。其次，離車站近。最後，房東好溝通。
After: 房租低，離車站近，房東也好溝通。
Legitimate when: steps, ranking, exam essays, fixed report forms. Regroup by content; do not vary lengths for their own sake.

### T17. Echo of the heading or of the letter: medium
The first sentence repeats the heading, or a reply first retells what the other person has just written.
Before: 您提到包裹已經收到，但杯子破了，希望我們處理。我們會在三個工作天內補寄一個。
After: 很抱歉杯子破了，我們會在三個工作天內補寄一個。
Legitimate when: an order number, amount or date needs confirming, or the letter raised several points.

### T18. Stock scenery: medium
第一縷陽光, 微風輕拂, 空氣中瀰漫著, 眼底閃過一絲 before a text that is not about any of it.
Before: 清晨的第一縷陽光灑進巷弄。巷口的麵店今天重新開張，營業到下午兩點。
After: 巷口的麵店今天重新開張，營業到下午兩點。
Legitimate when: fiction and travel writing, or something the author saw. A specific detail is a fact: ask before cutting.

### Register and voice

### G1. Chat residue: strong
好問題！, 希望對您有幫助, 以下是修改後的版本. Conversation left in a document.
Before: 以下是修改後的公告：本館週一休館。希望對您有幫助！
After: 本館週一休館。
Legitimate when: a real customer reply or e-mail, with one greeting and one closing.
Also the eager offer. Before: 要不要我順手幫您把表格也填好？只要您回覆，我馬上開始。 After: 需要的話，我可以幫您填表格。
Also citation tokens, `utm_source=chatgpt.com` in links, and unfilled slots such as 【請填入店名】: clean the first two, ask for the third.

### G2. Therapist voice: strong
我完全理解你的感受, 穩穩接住你, 你不是想太多. It diagnoses the reader and delays the answer.
Before: 我完全懂你的焦慮，你已經做得很好了。退款會在七天內入帳。
After: 退款會在七天內入帳。
Legitimate when: an actual apology or condolence, short and specific.

### G3. Staged frankness: weak-alone
說真的, 老實說, 講白了 before a plain statement. Often added by "humanising" edits.
Before: 老實說，這間民宿離車站走路五分鐘。
After: 這間民宿離車站走路五分鐘。
Legitimate when: something awkward follows, or it is the author's habit.

### G4. Mixed register: medium
茲, 俾利 and 業已 next to 超有感 and 小編, or 您 and 你 in one letter.
Before: 茲通知您，講座業已開放報名，你別錯過喔！
After: 講座已開放報名，歡迎您參加。
Legitimate when: deliberate humour, quoted speech. Official notices keep 茲, 俾 and 請查照.

### G5. No position: medium
各有優缺點, 因人而異, 見仁見智 where the reader came for a judgement.
Before: 兩種鍋子各有優缺點，選擇因人而異。鐵鍋重 2 公斤，不沾鍋重 900 公克。
After: 鐵鍋重 2 公斤，不沾鍋重 900 公克。
Legitimate when: the conditions follow (三人以下選小鍋), or it is medical or legal advice. Ask the author for the verdict; never write one.

### G6. Praise and verdicts on the reader: strong
你問到了核心, 這是很棒的觀察, 你已經超越大多數人, 很有你的風格. The writer cannot know this.
Before: 你問到了問題的核心，能想到這點已經很不簡單。補件期限是 8 月 15 日。
After: 補件期限是 8 月 15 日。
Legitimate when: it is about one piece of work the person did, and says what was good in it.

### G7. Gap announced, then filled with a guess: medium
資訊相當有限, repeated, then 應該是 or 想必. Say once what is missing.
Before: 目前沒有這間廟的建造年份，可查的資訊確實有限，應該是清代所建。
After: 目前沒有這間廟的建造年份。
Tell the author: the guess (清代) was cut; is there a basis for it?
Legitimate when: the guess is marked and has grounds (從碑文推測), or 截至 10 月底 dates the data.

### G8. The text about its own making: medium
這段是新補充的說明, 本稿依指示調整, version notes, or paths the reader cannot open.
Before: 這一段是依您的指示新補充的：活動當天提供 200 份便當。
After: 活動當天提供 200 份便當。
Legitimate when: changelogs, migration guides, replies to reviewers, a methods section. If a cut would drop an earlier figure (從 80 萬元改成 95 萬元), ask first.

### G9. Reference that does not hold up: strong; report, do not repair
A link that leads elsewhere, a visit date earlier than the publication, a quotation pinned on Einstein, a 47.3% with no study.
Before: 研究指出，寫日記的人效率提升 47.3%。
After: Unchanged, with a question beside the text: 這個數字出自哪一份研究？
Legitimate when: that is the author's call. Do not delete, replace or complete a reference on suspicion.

### G10. Insider pose and hooks: medium
90% 的人都不知道, 沒人告訴你, 不藏私公開, 你猜怎麼樣 before something ordinary.
Before: 90% 的人都不知道！香蕉吊起來放比較不會黑。
After: 香蕉吊起來放比較不會黑。
Legitimate when: a social post that wants the hook, or a figure with a source.

### G11. Stacked platform words: weak-alone, medium in clusters
神器, 無腦推, 直接封神, 手刀, CP 值爆表. Native, so a regional check passes them; people use one, models use six.
Before: 這台氣炸鍋根本神器，CP 值爆表，直接封神，無腦推！我拿來烤地瓜，30 分鐘就好。
After: 這台氣炸鍋我很推！我拿來烤地瓜，30 分鐘就好。
Legitimate when: the author's own posts. Keep the word that fits best.

### Formatting

### F1. Bold labels and emoji as decoration: medium
Before: ✅ **時間：**週六下午 ✅ **地點：**二樓教室
After: 活動週六下午在二樓教室舉行。
Legitimate when: reference material, parallel items, an established post style. LINE, Facebook, Instagram and Threads show Markdown marks as plain characters: remove them there.

### F2. Dash as universal connector: weak-alone
破折號 used for suspense or in place of logic, several per paragraph.
Before: 答案很簡單——換濾芯——每三個月一次。
After: 答案很簡單：每三個月換一次濾芯。
Legitimate when: one real aside or turn, a drawn-out sound, interrupted dialogue, literary prose.

### F3. Clickbait title frame: weak-alone
懶人包, 一篇搞懂, 看這篇就夠了. Often chosen for search traffic. Leave titles alone unless asked, and mention it instead.

### F4. Everything becomes a list or a table: medium
A short answer cut into numbered points, or a table with columns such as 優點 and 意義.
Before: 1. 現況：水管漏水。2. 行動：週二換接頭。3. 結果：不漏了。
After: 水管漏水，週二換了接頭，現在不漏了。
Legitimate when: steps, parameters, real comparison (三個方案的價格與限制). Moving a table into prose must not lose a cell.

### F5. 「」 as a highlighter: medium
Ordinary words in quotation marks to look clever. It often reads as sarcasm.
Before: 這班接駁車解決了長輩「最後一哩路」的「小煩惱」。
After: 這班接駁車解決了長輩最後一哩路的小煩惱。
Legitimate when: real quotation, irony, a term at first use, a word under discussion.

### F6. Oversized or decorated headings: weak-alone
終極指南, 全攻略, 從入門到精通, an emoji in front, or a row of abstractions (效率、體驗與成長) that does not say what the section covers.
Before: 🚀 陽台種菜全攻略：從入門到精通
After: 陽台種菜指南
Legitimate when: an SEO title or a column format. Question headings are fine in blogs and FAQs; formal reports usually prefer 上線時程 to 什麼時候上線？ Do not change headings that serve as anchors.

## Word and phrase list

Tier 1: usually change. Tier 2: only in clusters or in the stated sense. The first two tables are for Taiwan only.

| Mainland word | Taiwan | Tier |
|---|---|---|
| 視頻, 信息 | 影片, 資訊 (訊息 for a message) | 1 |
| 軟件, 硬件, 服務器, 數據庫 | 軟體, 硬體, 伺服器, 資料庫 | 1 |
| 網絡, 互聯網 | 網路, 網際網路 | 1 |
| 屏幕, 鼠標, 硬盤, 內存, 芯片 | 螢幕, 滑鼠, 硬碟, 記憶體, 晶片 | 1 |
| 打印, 鏈接, 加載, 兼容 | 列印, 連結, 載入, 相容 | 1 |
| 緩存, 線程, 異步, 字符串, 數組 | 快取, 執行緒, 非同步, 字串, 陣列 | 1 |
| 人工智能, 智能手機 | 人工智慧, 智慧型手機 | 1 |
| 二維碼, 充電寶, U 盤, 短信 | QR Code, 行動電源, 隨身碟, 簡訊 | 1 |
| 賬號, 移動支付, 知識產權 | 帳號, 行動支付, 智慧財產權 | 1 |
| 出租車, 公交車, 打車 | 計程車, 公車, 搭計程車 / 叫車 | 1 |
| 酸奶, 西紅柿, 方便麵, 保質期 | 優格 / 優酪乳, 番茄, 泡麵, 保存期限 | 1 |
| 納米, 激光, 宇航員 | 奈米, 雷射, 太空人 | 1 |
| 兼容, 調試, 編程, 模塊, 端口, 帶寬 | 相容, 除錯, 程式設計, 模組, 連接埠, 頻寬 | 1 |
| 字節, 哈希, 遞歸, 隊列, 遍歷, 嵌套 | 位元組, 雜湊, 遞迴, 佇列, 走訪, 巢狀 | 1 |
| 分布式, 雲計算, 元數據, 中間件 | 分散式, 雲端運算, 中繼資料, 中介軟體 | 1 |
| 分辨率, 固件, 閃存, 圖標, 狀態欄 | 解析度, 韌體, 快閃記憶體, 圖示, 狀態列 | 1 |
| 粘貼, 拖拽, 激活, 卸載 (software), 重定向 | 貼上, 拖曳, 啟用, 解除安裝, 重新導向 | 1 |
| 筆記本電腦, 台式機, 攝像頭, 掃描儀 | 筆記型電腦, 桌上型電腦, 鏡頭, 掃描器 | 1 |
| 寬帶, 局域網, 宕機, 死機 | 寬頻, 區域網路, 當機 | 1 |
| 短視頻, 直播帶貨, 充值, 網約車 | 短影音, 直播銷售, 儲值, 網路叫車 | 1 |
| 數字化 (digital), 數字簽名, 教程 | 數位化, 數位簽章, 教學 | 1 |
| 駕駛證, 合同, 發貨, 高校, 答辯 | 駕照, 合約, 出貨, 大專院校, 口試 | 1 |
| 復盤, 發力, 體量, 打法, 運營, 接地氣 | 檢討, 投入, 規模, 做法, 營運, 貼近生活 | 2 |
| 性價比, 立馬, 靠譜 | CP 值 / 划算, 馬上, 可靠 | 2 |

| Check the sense | Taiwan | Keep when |
|---|---|---|
| 質量, 水平 | 品質, 水準 / 程度 | mass; horizontal |
| 數據 | 資料 | statistics |
| 文件, 程序, 項目 | 檔案, 程式, 專案 | document; procedure; list item |
| 通過 | 透過 | passing a test or a bill |
| 支持, 設置, 保存, 登錄 | 支援, 設定, 儲存, 登入 | support a person; set up a body; preserve; register |
| 默認, 菜單, 操作系統 | 預設, 選單, 作業系統 | tacit consent; food menu; "operate the system" |
| 註銷 | 登出 or 刪除帳號 | ask which one is meant |
| 用戶 | 使用者 | telecom and utility customers; also widely used for apps |
| 代碼, 調用, 返回, 響應 | 程式碼, 呼叫, 回傳, 回應 | stock or error code; deploy people; go back; answer a call |
| 訪問, 刷新, 導出, 遠程 | 存取, 重新整理, 匯出, 遠端 | visit or interview; beat a record; derive; long-range |
| 進程, 協議, 性能, 指針 | 行程, 協定, 效能, 指標 | course of events; an agreement; of materials or cars; clock hand |
| 社區, 渠道, 小區, 保安 | 社群, 管道 / 通路, 社區, 保全 | housing community; water channel; small area; 保安警察 |
| 音頻, 數碼, 模板, 插件 | 音訊, 數位, 範本, 外掛 | audio frequency; brand names; widely used too; DIP parts |
| 保修, 招聘, 工資, 簡歷 | 保固, 徵才, 薪水, 履歷 | aircraft upkeep; some school notices; labour law; short biography |
| 函數, 對象, 接口, 運行 | 函式, 物件, 介面, 執行 | mathematics; ordinary senses |
| 土豆 | 馬鈴薯 | in Taiwan 土豆 is usually peanuts: find out which |
| 優化, 落地, 上線, 痛點, 打造, 盤點 | common in Taiwan now | change only when empty |

| Phrase (both regions) | What to do | Tier |
|---|---|---|
| 值得注意的是, 不可否認, 眾所周知 as openers | cut | 1 |
| 至關重要, 舉足輕重, 不容忽視 | 重要, or say why | 1 |
| 標誌著, 見證了, 彰顯了, 體現了 | cut the tail | 1 |
| 前所未有, 史無前例, 劃時代 | give the comparison or cut | 1 |
| 未來可期, 拭目以待, 無限可能 | cut | 1 |
| 廢話不多說, 讓我們一起來看看 | cut | 1 |
| 歸根結底, 不言而喻, 顯而易見, 不難發現 | cut | 1 |
| 展望未來, 任重道遠, 機遇與挑戰並存 | cut, or name the plan | 1 |
| 奠定堅實基礎, 影響深遠, 意義非凡 | name the effect | 1 |
| 顛覆性, 典範轉移, 重新定義 | say what changed | 1 |
| 不得不說, 更重要的是, 誠然 | cut; keep a real concession or ranking | 2 |
| 某種程度上, 從某種意義上說 | keep one hedge, or say how far | 2 |
| 在此過程中, 在此基礎上 | cut, or 後來 | 2 |
| 堪稱, 首屈一指, 獨樹一幟 | keep with evidence | 2 |
| 助力, 深耕, 聚焦, 布局 | 幫, 長期做, 專注, 進入 | 2 |
| 梳理, 拆解, 沉澱 | 整理, 分析, 累積 | 2 |
| 算了一筆帳 (no sums follow) | give the figures or cut | 2 |
| 綜上所述, 總而言之 | cut, or give the conclusion | 2 |
| 一站式, 全方位, 攜手, 共創雙贏 | say what is included and who does it | 2 |
| 致力於, 旨在 | use the main verb, but keep aim apart from result | 2 |
| 此外, 然而, 同時, 因此 | keep where the logic needs them | 2 |
| 深入探討, 深度剖析 | 討論, 分析 | 2 |
| 小編, 手刀, 必收, 超有感 | social posts only | 2 |
| …的部分, 做一個…的動作 | 價格的部分 → 價格 | 2 |

**Characters to choose by meaning after conversion:** 發送 / 頭髮; 只有 / 一隻; 表面 / 麵條; 恢復 / 複製 / 回覆; 匯款 / 彙整; 獲得 / 收穫; 乾淨 / 幹部 / 干擾; 之後 / 皇后; 裡面 / 公里; 系統 / 關係 / 聯繫; 歷史 / 日曆; 制度 / 製造; 沖水 / 衝突; 批准 / 準備; 松樹 / 放鬆; 計畫 / 規劃 / 划船; 剩餘; 特徵 / 出征; 合併 / 並且; 北斗 / 戰鬥; 游泳 / 旅遊; 試卷 / 捲入; 時鐘 / 鍾情; 颱風 / 台灣; 防禦 / 御用; 生薑; 鬍鬚 / 必須; 憂鬱 / 濃郁; 標誌 / 意志; 稻穀 / 山谷; 雲端 / 人云亦云; 盡力 / 儘管; 分別 / 彆扭; 木板 / 老闆; 表格 / 手錶; 諮詢; 委託; 雜誌.

## Typography and orthography

The punctuation points follow the handbook of Taiwan's Ministry of Education (《重訂標點符號手冊》修訂版, 2008).

- **Width**: full-width ，。、；：？！（） in Chinese sentences. Half width stays in code, URLs, numbers (3,200; 12:30) and whole English sentences.
- **Quotation marks**: 「」 outside, 『』 inside. A fully quoted sentence keeps its 。 inside (他說：「明天見。」); a quotation that is part of the sentence usually takes no mark before 」.
- **Titles**: 《》 for books, newspapers, films, programmes, laws and other documents; 〈〉 for chapters, articles, songs and paintings.
- **頓號 、** separates short parallel items inside a sentence.
- **破折號** fills two cells, for a turn, a drawn-out sound, or an explanation. The handbook prints it as `──`; `——` is also common. Accept either, keep one per document, no spaces around it. A pair around an aside (── … ──) is standard punctuation.
- **連接號** is one cell, `—` or `～`, for ranges of time, place and quantity (臺北—左營, 81～93 頁). A single `—` is therefore not always a mistake.
- **刪節號** is `……`, two cells, not `...` or `。。。`. Do not add 等 after it.
- **間隔號** fills one cell. The handbook uses `．`: 馬克．吐溫, 瓦歷斯．貝林, 《禮記．禮運》. `‧` is also widespread. For Taiwan, change the mainland `·` and keep one form.
- **Semicolons** between parallel clauses are standard.
- **A space between Chinese and Latin letters or digits** is a layout convention; practice varies. Keep the author's choice and make it consistent. No space next to a full-width mark or between Chinese characters.
- **Numbers**: official Taiwanese guidance uses Arabic numerals for dates, times, codes, measures and statistics (80%, 2 萬元), and Chinese numerals for descriptive wording, names and idiom (一律, 星期一, 十分之一, 二三百架次). Mixed grouping such as 6 億 3,944 萬 is correct. Other genres vary: keep the author's system.
- **Dates**: 2026 年 7 月 7 日, or 民國 115 年 (Gregorian minus 1911). Do not convert an era silently: 115 年 is not the year 115.
- **Currency**: 新臺幣 1,200 元 or NT$1,200, not both at once. In Hong Kong 元 means Hong Kong dollars. Do not add a currency the source does not name; ask.
- **台 / 臺**: both are in general use; one per document. Taiwanese official documents prefer 臺, and registered names keep their own form (台灣電力公司).
- **Taiwan glyphs**: 裡 not 裏, 著 not 着, 為 not 爲, 線 not 綫, 群 not 羣, 床 not 牀, 啟 not 啓, 內 not 内, 說 not 説, 戶 not 户.
- **Legal and government text in Taiwan** follows an official word list: 計畫 (noun) but 規劃, 策劃 (verbs); 紀錄 (noun), 記錄 (verb); 身分, 部分, 公布, 帳戶, 占有. Elsewhere 計劃 and 身份 are common; do not correct them.
- **First mention**: 中譯（English）, then one form throughout. Do not gloss ordinary words (回饋（feedback）). English words are native in Taiwanese office and tech prose: leave them.
- **Commas**: none after a short time or place phrase copied from English (在 2023 年，公司…→ 公司 2023 年…). Clauses with different subjects do need one.
- **Headings**: no closing 。. Keep the official casing of brands (iPhone, GitHub).
- **HTML**: suggest `lang="zh-Hant-TW"` or `zh-Hant-HK`; a wrong value can make the browser choose another region's glyphs. Do not change markup unasked.

## Register notes

- **你 / 您**: 您 for customers, elders and formal letters; 你 for posts, blogs and most tutorials. One per text. 妳 is a living Taiwanese form: keep it, do not introduce it.
- **Official and legal style**: 茲, 擬, 俾, 惠請, 依…辦理 are correct. Fix errors only.
- **Academic style**: passives, repeated terms and 本研究 stay. 顯著 may be a statistical term.
- **Business letters** are polite, but need not retell the recipient's own message.
- **Sales pages**: price, code, deadline, seats, refund terms and the push of 立即報名 stay exactly as strong as they were.
- **Notices and customer service**: 敬請見諒, 依規定辦理 and 依發卡銀行作業為準 are correct here. Answer first, then explain. Add no promise (會盡快回覆) the source does not make.
- **Status reports, release notes, API pages**: keep dates, owners, risks, versions and the order of steps. A list of changes stays a list; the thanks and declarations around it can go. 系統會重新載入設定 needs no human subject.
- **Reports**: cover, summary and conclusion must use the same figures and labels as the body. If they differ, report it.
- **Social posts**: 喔, 啦, 欸, 耶, 有 plus a verb (我有看到) and Taiwanese Hokkien words are native. Keep them; do not add them.
- **Hong Kong**: normal words include 軟件, 網絡, 打印, 屏幕, 數碼, 互聯網, 質素, 智能電話, 的士, 巴士, 悉尼, 萬億. School glyph standards use 裏, 着, 衞, 羣 and 牀, though computer text often shows 衛, 群 and 床: keep the author's. 信息, 視頻 and 質量 (for quality) read as mainland to many readers; 資訊, 影片 or 短片, and 質素 are the local words. Flag these and replace only if the text is meant for local readers. Taiwanese words (軟體, 網路, 計程車, 捷運) are the opposite leak: check for them by eye.
- **Written Cantonese** (係, 嘅, 喺, 唔, 咗) is a choice, not an error. Never turn it into standard written Chinese unasked.

## Frozen words

If one of these disappears or appears in an edit, check that the claim did not change.

- **Negation**: 不是, 不會, 不能, 不可, 不得, 不必, 不需, 不要, 不應, 不再, 不含, 不包括, 不適用, 沒有, 並未, 尚未, 從未, 未經, 無法, 無須, 無需, 未必, 並非, 禁止, 請勿, 切勿.
- **Certainty**: 可能, 或許, 也許, 大概, 大約, 似乎, 據說, 疑似, 推測, 估計, 預計, 可望, 有望, 初步, 應該, 通常, 尚待.
- **Limits and conditions**: 至少, 最多, 至多, 最高, 不超過, 超過, 以內, 以上, 未滿, 為限, 僅限, 限於, 除非, 否則, 除外, 截至, 前提, 必須, 才能, 只有, 逾期.

Easy to lose and too short for the script: 約, 近, 逾, 僅, 擬, 將, 未. Numbers written in characters (四十天, 三成) are not compared by `freeze.py` either: check them by reading.

## Do not over-correct

1. Do not apply Taiwanese words or glyphs to a Hong Kong text, and do not "unify" the two on a guess.
2. Do not replace 文件, 程序, 項目, 水平, 質量 or 通過 without reading the sentence. Many are right.
3. Do not delete half of a pair such as 因為…所以 or 雖然…但是. English drops one; Chinese does not have to.
4. Do not cut every four-character phrase, 的, 了 or 被. Remove the ones that carry nothing and leave the rhythm.
5. Do not chop comma-linked clauses into short sentences. A long topic chain is good Chinese.
6. Do not swap formal text for chatty text by adding 說真的, 其實, 喔 or 啦.
7. Do not treat ──, ；, 《》 or a 您 in a letter as machine traits. They are correct usage.
8. Do not modernise 公文, contracts or legal wording.
9. Do not add a detail to make a sentence concrete. If only an empty sentence is left, cut it and tell the author what is missing.
10. Do not replace one empty phrase with its cousin (標誌著 → 象徵著, 賦能 → 加值, 綜上所述 → 總的來說).
11. Do not work out sums for the reader (三月上線、九月改版 is not 半年後改版), and do not add 最划算 or 很簡單.
12. Do not repair 研究指出 when a citation follows, or 顯著 in statistics.
