# Simplified Chinese (zh-hans)

Norms checked against the national punctuation and number standards. Scan rules tested on about 200,000 characters of human-written text.

Scope: written Simplified Chinese, Mainland norm by default. Traditional Chinese is `zh-hant`; it differs in vocabulary and quotation marks, not only in characters, so never convert between the two as part of an edit.

## What is specific to this language

- **The skeleton is English, the characters are Chinese.** The usual fault is one long clause with the main verb late and everything else packed before a noun with 的. Native prose runs in short clauses (流水句) linked by order and topic, often with no connective and no repeated subject.
- **Dummy verbs plus nouns** (进行分析, 做出调整, 实现提升) stand in for the verb itself.
- **Words Chinese usually leaves out:** 一个 for "a/an", plural 们, 被 for every passive, 它/其 for "it", 和 between clauses.
- **Two clichéd registers get mixed:** officialese (切实, 着力, 扎实推进) and internet-company jargon (赋能, 抓手, 闭环). Each has a home genre; in a consumer article both are out of place.
- **Newer chatbot prose has another accent:** clipped sentences, 不是X，是Y in every paragraph, 说白了, 一句话总结, the therapeutic 稳稳接住你. Removing 赋能 does not remove this.
- **Tiny words carry facts:** 了, 才, 就, 都, 只, 等, 约 and 的 mark completion, scope, exclusivity and open lists. Deleting one can change who did what.
- **了 and plans:** the verb has no tense, so 将/拟/计划 and 已/了 get blurred. After editing, check whether each action is done, under way or only planned.
- **Words are not separated by spaces.** A search can cut through a word (内线 in 期间内线电话). Check the boundary before deleting.

## Patterns

Edit for a reader's problem, not for a match. Formal genres (公文, contracts, papers) raise the threshold for almost everything here.

### Content and evidence

**C1. Claims of wide attention** (medium)
广受关注, 引发热议, 一致好评, 社会各界: applause reported instead of what was applauded.
- Before: 这个读书会在社区引发热议，广受好评。晚报三月登过一篇介绍，报名人数从20人增加到60人。
- After: 晚报三月介绍过这个读书会，报名人数从20人增加到60人。
- Legitimate when: the coverage is the subject. If the text offers nothing else, keep one plain statement and ask for the source; never supply a media name.

**C2. Vague link in place of the stated role** (medium)
与…有着密切联系, 存在关联, 相关方面, 多个维度, although the text itself says who does what.
- Before: 这次停电与多个方面的因素存在关联，具体包括线路老化和变压器过载。
- After: 这次停电与线路老化和变压器过载有关。
- Legitimate when: the relation really is unknown (两人有联系，具体关系不详). Do not turn 参与 into 负责, or a link into a cause.

**C3. The same point, said again** (medium)
换句话说, 也就是说, 更准确地说, 简而言之 followed by a paraphrase; also a paragraph that circles one idea in new words.
- Before: 这条路周末限行。换句话说，周六和周日车辆不能随便走。更准确地说，限行时间是7点到20点。
- After: 这条路周六、周日限行，时间是7点到20点。
- Legitimate when: it glosses a term for newcomers, corrects the first version, or the repetition carries tone (头一遍…第二遍…). Collect what each version adds before merging.

**C4. Inference ladder** (medium)
这意味着 → 这说明 → 由此可见: each step sounds like progress and says nothing new.
- Before: 三月的订单比二月少了一成。这意味着需求在变化，这说明市场在调整，由此可见，淡季已经来了。
- After: 三月的订单比二月少了一成，可见淡季已经来了。
- Legitimate when: every step adds something, or one 这意味着 explains a consequence. Never add 因此 where the text gives only a sequence.

**C5. Stock scene-setting** (medium)
清晨的第一缕阳光, 微风轻拂, 夜幕降临, 空气中弥漫着 before a text that is not about any of it.
- Before: 清晨的第一缕阳光洒向小镇，微风轻拂。镇上的邮局今天恢复营业，办理时间是9点到16点。
- After: 镇上的邮局今天恢复营业，办理时间是9点到16点。
- Legitimate when: fiction, travel writing, or something the author saw that matters later (那天下雨，修车铺没开门). A specific detail (凌晨三点) is a fact: ask the author, do not cut it on suspicion.

**C6. Balance with nothing on the scales** (medium)
既要…又要…, 有利也有弊, 是一把双刃剑, 尽管仍面临诸多挑战，但前景广阔.
- Before: 选餐桌既要考虑美观，又要考虑实用，两者缺一不可，需要找到平衡。家里有小孩的，先挑圆角的。
- After: 选餐桌要兼顾美观和实用，家里有小孩的，先挑圆角的。
- Legitimate when: each side names a real cost, condition or choice. Keep a difficulty the text names, and keep which side the author puts first.

### Vocabulary

**V1. Corporate jargon cluster** (strong)
赋能, 抓手, 闭环, 底层逻辑, 颗粒度, 链路 and 心智 hide the action. Replace them only with an action the text supplies; if the meaning is unclear, ask or keep the word.
- Before: 我们以会员日为抓手，赋能门店运营：每月8日，店员给老会员打电话。
- After: 每月8日是会员日，店员会给老会员打电话。
- Legitimate when: a term of art (闭环控制, 端到端加密), or an internal text whose readers use the word precisely.

**V2. Officialese in ordinary prose** (strong)
切实, 着力, 扎实推进, 狠抓落实 and 压实责任 turn a notice or blog post into a work report.
- Before: 物业将切实做好电梯检修工作，着力保障居民出行，检修时间为周三上午。
- After: 物业将在周三上午检修电梯，并保障居民出行。
- Legitimate when: government documents, state media, formal internal reports, quotations.

**V3. Inflated significance** (strong)
里程碑, 开启新篇章, 奠定坚实基础 or 注入新活力 attached to an ordinary event. Keep the event and any real judgement.
- Before: 新馆开放具有里程碑意义，为全民阅读注入了新的活力。新馆有两百个座位，是旧馆的两倍。
- After: 新馆已经开放，有两百个座位，是旧馆的两倍。
- Legitimate when: a true first that the text supports, or the author's own stated opinion.

**V4. Tacked-on "embodies" clause** (strong)
A final clause with 彰显了, 体现了, 展现了 or 诠释了: the Chinese form of the English tail "highlighting…".
- Before: 餐厅把菜单印成了大字版，充分体现了对老年顾客的人文关怀。
- After: 餐厅照顾老年顾客，把菜单印成了大字版。
- Legitimate when: the clause gives a real inference or result. If the purpose is not clear from the text, stop after the fact.

**V5. Brochure adjectives** (medium)
卓越, 极致, 匠心, 沉浸式, 全方位, 一站式 with nothing concrete behind them.
- Before: 民宿匠心打造极致的山居体验，每间房都有朝南的露台。
- After: 民宿在山里，每间房都有朝南的露台。
- The place-writing version (如诗如画, 人间仙境, 璀璨明珠, 令人流连忘返):
- Before: 古镇坐落于河畔，如诗如画，宛如人间仙境，是一颗璀璨的明珠。镇上有十二座石桥。
- After: 古镇在河边，风景很美，镇上有十二座石桥。
- Legitimate when: slogans, quoted ads, an opinion marked as one. In promotional copy keep the selling point and its enthusiasm; drop only the empty adjective.

**V6. Four-character stacking** (medium)
Several four-character phrases that say the same thing, or idioms used as decoration. The rhythm itself is native.
- Before: 他做事一丝不苟、精益求精、兢兢业业，每张图纸都要核对两遍。
- After: 他做事一丝不苟，每张图纸都要核对两遍。
- Legitimate when: each item adds something (数量不变、顺序不变); speeches, couplets, literary style.

**V7. Empty comparative 更** (medium)
更高效, 更全面, 更深入 with no baseline, so the reader asks "than what?".
- Before: 新版日历带来更清晰的视图和更高效的安排方式：同一天的会议现在排在一列。
- After: 新版日历把同一天的会议排在一列。
- Legitimate when: the baseline is stated or obvious (比去年更快, 新版更省电). If 更 is the only sign of an improvement the author claims, keep the claim.

**V8. Synonym rotation** (medium)
One thing called 软件, 平台, 解决方案 in turn, often more abstract each time (修鞋, 这门手艺, 这项技能). Chinese repeats the noun or drops it.
- Before: 这款软件可以离线使用。该平台支持手写。该解决方案暂时没有电脑版。
- After: 这款软件可以离线使用，支持手写，暂时没有电脑版。
- Legitimate when: the names denote different things (parent and subsidiary, product and module).

**V9. Borrowed physical and technical metaphors** (strong for 稳稳接住, otherwise medium)
接住情绪, 击穿认知, 穿透周期, 像手术刀一样精准, 量子纠缠, 降维打击: a physical or technical image forced onto a plain idea.
- Before: 她的点评像手术刀一样精准，剖开了剧本的底层代码：第二幕缺少冲突。
- After: 她的点评很准：第二幕缺少冲突。
- Legitimate when: literal use, set collocations (打动人心, 抓住机会), or one developed metaphor that explains something.

**V10. Engineer or diagnostician pose** (strong in clusters)
兜住, 收口, 坐实, 根因, 落盘, 打掉问题, 揪出来, 掰开揉碎, 补一刀: everyday work told as an incident report or an operation.
- Before: 我把问题揪出来了，根因坐实，再补一刀就能收口：门铃不响是因为电池没电，换两节五号电池就行。
- After: 原因找到了：门铃不响是因为电池没电，换两节五号电池就行。
- Legitimate when: real incident reports, and any use with a concrete technical object (日志落盘, 算法收敛, 网关接住了峰值请求).

**V11. Stock fiction gestures** (medium)
指尖泛白, 喉结滚动, 眼底闪过一丝, 嘴角勾起一抹弧度, 空气仿佛凝固 in scene after scene.
- Before: 她眼底闪过一丝不易察觉的失落，把车票放回了抽屉。
- After: 她隐隐有些失落，把车票放回了抽屉。
- Legitimate when: a genre writer's own choice, used once.

**V12. Lyrical words on abstractions** (weak-alone, strong in clusters)
安放, 褶皱, 微光, 抵达, 滚烫, 丰盈 dressing up memory, time or growth. Say it plainly instead of picking other lyrical words.
- Before: 旧照片安放着时光的褶皱，也让滚烫的记忆抵达今天。相册里有外婆三十岁时的照片。
- After: 旧照片让人想起过去的事，相册里有外婆三十岁时的照片。
- Legitimate when: a physical object (把花瓶安放在窗边), poetry, fiction, lyrics, a lyrical essay the author wants.

**V14. Piled-up metaphor fields** (medium)
Racing, war, building, sailing and engines in one passage: 赛道, 护城河, 地基, 蓝海, 引擎.
- Before: 海外市场是一片蓝海，我们要换上新引擎，抢先冲过起跑线。今年先去越南和泰国。
- After: 海外市场的竞争还不激烈，我们要尽早进入，今年先去越南和泰国。
- Legitimate when: literal use, a settled term of the trade (护城河 in investing), or a single image. If the meaning of an image is unclear, keep it and ask.

**V15. Avoiding 是 and 有** (medium)
作为, 充当, 扮演着…角色, 拥有, 具备…属性, 呈现出 where a plain verb would do.
- Before: 这间仓库充当图书馆的临时书库，拥有三个房间，具备恒温能力。
- After: 这间仓库是图书馆的临时书库，有三个房间，可以恒温。
- Legitimate when: 作为 names a capacity (作为监护人，他要签字); 可视为 and 相当于 are weaker than 是; 可以提供 is not 已经提供.

**V16. Intensifiers and prescribed reactions** (medium)
影响深远, 举足轻重, 令人瞩目, 前所未有 instead of the fact; 发人深省, 不禁让人感叹 telling the reader what to feel.
- Before: 这次涨价幅度令人瞩目，不禁让人深思。月票从90元涨到150元。
- After: 这次涨价幅度很大，月票从90元涨到150元。
- Legitimate when: the comparison is supported, 显著 is statistical, or the author argues the judgement (家用足够，餐馆用就小了). Lower the volume, keep the judgement.

### Syntax and calques

**S1. Dummy verb plus verbal noun** (medium)
进行, 作出, 予以, 开展, 加以 with a verb used as a noun. Keep completion, count and scope when unpacking.
- Before: 工程师已对三台水泵进行了全面检查。
- After: 工程师已经全面检查了三台水泵。
- Legitimate when: official, legal and scientific wording; 进行 as the real predicate (比赛正在进行); no plain verb exists.

**S2. Overloaded modifier before the noun** (strong)
An English relative clause turned into a long 的 phrase, so the reader waits for the head noun.
- Before: 这是一个可以帮助第一次租房的年轻人核对合同中容易忽略的条款的清单。
- After: 这份清单给第一次租房的年轻人用，可以帮他们核对合同里容易忽略的条款。
- Legitimate when: legal definitions, technical terms. Do not widen the set when splitting: 给没带伞的人发雨衣 does not say that nobody had an umbrella.

**S3. 的 chains** (medium)
Three or more 的 in one noun phrase. Drop those between close modifiers, or restructure.
- Before: 本店的会员的积分的有效期的说明已经更新。
- After: 本店会员积分有效期的说明已经更新。
- Legitimate when: dropping it changes possession or direction. 妈妈给的钱 and 给妈妈的钱 are opposites.

**S4. 被 as the default passive** (medium)
Chinese often needs no marker (信寄出去了), and 被 leans towards something unwelcome.
- Before: 报名表被放在前台，可以被任何人领取。
- After: 报名表放在前台，谁都可以领。
- Legitimate when: harm or loss, focus on the affected party, scientific style. Never invent an agent. 被认为, 被视为 attribute an opinion: do not turn them into fact.

**S5. 使/让您能够** (strong)
"Enables you to" as a frame around a verb.
- Before: 这个功能使您能够在手机上查看水表读数。
- After: 用这个功能，可以在手机上查看水表读数。
- Legitimate when: real causation (大雨使河水上涨). Keep 可以 or 能: ability is not completion.

**S6. 通过…，使… with no subject** (medium)
A textbook grammar fault: 通过 takes away the subject and 使 is left without one.
- Before: 通过这次培训，使新员工了解了退货流程。
- After: 这次培训让新员工了解了退货流程。
- Legitimate when: a subject stands between the two (通过培训，公司使新员工…). With 让 it is tolerated when the subject carries over from the previous sentence.

**S7. Frames that delay the point** (medium)
在…的过程中, 在…的背景下, 对于…而言, 从…的角度来看.
- Before: 在搬家的过程中，对于易碎物品而言，建议单独装箱。
- After: 搬家时，易碎物品建议单独装箱。
- Legitimate when: the frame limits scope (对糖尿病患者而言) or carries a condition.

**S8. "It" words and restated subjects** (medium)
它, 其, 该 repeated, or 我们 opening every sentence. Chinese carries a topic across clauses.
- Before: 这台烤箱很小。它可以放在窗台上。它的门是向下开的。
- After: 这台烤箱很小，可以放在窗台上，门向下开。
- Legitimate when: omission would be ambiguous; 其 and 该 in legal and formal text. If a pronoun has two readings, leave it.

**S9. Superfluous 一个 and 一种** (medium)
The English article translated: 是一个非常…的…, 有着一种…的感觉.
- Before: 对新手来说，这是一个非常实用的技巧。
- After: 这个技巧对新手很实用。
- Legitimate when: counting, introducing something new to the reader (门口来了一个人), or a natural 一种 (一种鸟).

**S10. English clause order** (medium)
当…时 at the head of every condition, and 如果, 除非 or 因为 trailing after the main clause. Neutral Chinese puts time, condition and cause first.
- Before: 当您收到包裹时，请先检查封条。请不要签收，如果封条已经破损。
- After: 收到包裹后，请先检查封条；如果封条已经破损，请不要签收。
- Legitimate when: a marked moment, an afterthought in speech, stress on the reason (之所以…，是因为…).

**S13. Literal idioms** (strong)
在一天结束时 for "ultimately", 游戏规则改变者, 导航复杂性.
- Before: 在一天结束时，顾客在乎的是面包新不新鲜。
- After: 顾客在乎的还是面包新不新鲜。
- Legitimate when: literal time (一天结束时清点库存). Do not swap in another cliché (归根结底, 颠覆性).

**S14. 和 joining clauses, 顿号 before 和** (medium)
和 joins nouns; clauses take a comma, 并, 也 or nothing. A 顿号 before 和 is the English serial comma.
- Before: 请带上身份证、照片、和申请表，和提前十分钟到场。
- After: 请带上身份证、照片和申请表，并提前十分钟到场。
- Legitimate when: ，以及 before the last of several long items is standard; 和 may join two verbs with one object (讨论和决定).

**S15. Decrease given as a multiple** (strong)
"Three times less" rendered as 降低了3倍. Decreases take a fraction or percentage. The intended figure is the author's to confirm: flag it, never convert silently.
- Before: 新灯泡的耗电量降低了3倍。
- After: 新灯泡的耗电量降低了三分之二。 (only once the author confirms "a third of the old figure")
- Related: 增加了2倍 is three times the old figure, 增加到2倍 is twice. Do not swap them.

**S16. Abstract actor** (medium)
数据告诉我们, 市场给出了答案: things act and nobody is responsible.
- Before: 数据告诉我们，周末的客流下降了。店长在周报里写了这一点。
- After: 店长在周报里写到，数据显示周末客流下降了。
- Legitimate when: 研究表明, 数据显示, 报告指出, system actions. If the actor is unknown, keep it unknown.

**S17. Connective chain and throat-clearing** (medium)
此外, 同时, 因此, 值得注意的是 opening sentence after sentence.
- Before: 书店周一休息。此外，周二下午也不营业。因此，建议周三以后来。
- After: 书店周一休息，周二下午也不营业，建议周三以后来。
- Legitimate when: the relation is real and would be lost. Good manuals and reports are dense in connectives, so do not set a limit.

**S18. Empty …地 adverbs and 着** (medium)
积极地, 有效地, 深入地, 持续地 before every verb; 发挥着, 改变着 for a simple statement; 们 on any plural.
- Before: 志愿者们积极地、有效地整理着旧照片，目前已经整理了四百张。
- After: 志愿者在整理旧照片，目前已经整理了四百张。
- Legitimate when: the adverb gives real manner, degree or duration (轻轻地, 一直); 们 for a definite group. The fault is the empty adverb, not a correctly written 地.

**S19. Result packed into a noun** (medium)
实现了…的提升, 完成了对…的梳理, 起到了…的作用, and 性 / 化 nouns stacked up. S1 replaces a dummy verb; here the whole clause needs turning round.
- Before: 食堂完成了对菜单的调整，实现了排队时间的明显缩短，从15分钟降到6分钟。
- After: 食堂调整了菜单，排队时间明显缩短，从15分钟降到6分钟。
- Legitimate when: fixed terms (兼容性, 初始化, 增量编译), official wording. A goal stays a goal: 以提升效率为目标 is not 提升了效率.

**S20. Long frames for short words** (medium)
由于…的原因, 在目前这个阶段, 具备…的能力, 这是一个不争的事实, 通过…来实现.
- Before: 由于道路施工的原因，在目前这个阶段，32路公交车不具备进站的条件。
- After: 因为道路施工，32路公交车目前不能进站。
- Legitimate when: contracts and rules. Keep the time limit (目前), the condition (在…情况下 becomes 如果) and the purpose inside the frame.

**S21. Every relation spelled out in pairs** (weak-alone)
因为…所以…, 虽然…但是…, 如果…那么… in sentence after sentence of a story or opinion piece. Order often does the job, or one word of the pair.
- Before: 因为明天有雨，所以我们把野餐改到了周日，因此也多出一天准备食物。
- After: 明天有雨，我们把野餐改到了周日，也多出一天准备食物。
- Legitimate when: manuals, rules, incident timelines and arguments, where 如果…否则 carries the logic. If the cut makes the relation guesswork, put the word back.

### Rhythm and structure

**R1. Fake contrast** (strong)
不是X，而是Y / 不仅仅是X，更是Y / 不是X。是Y。 where nobody claimed X.
- Before: 这不仅仅是一把伞，更是一种生活态度。伞骨用的是玻璃纤维，重210克。
- After: 这把伞的伞骨用的是玻璃纤维，重210克。
- Same move in other clothes: 你以为A，其实B; 与其说A，不如说B; 没有A，没有B，只有C; 不是A，不是B，而是C. Turning it round into 是Y，不是X changes nothing.
- Before: 它不是书店，不是咖啡馆，而是一处安静的角落。店里卖旧书，也卖咖啡。
- After: 店里很安静，卖旧书，也卖咖啡。
- Legitimate when: it corrects a real misconception, excludes a cause (故障不在电源，在接头) or limits an inference. One 不是…而是… is ordinary Chinese; act when it repeats or is empty.

**R2. Staged reveal** (medium)
真相是：, 更绝的是：, 真正的问题是, 表面上…背后…, 本质上, 归根结底 before an ordinary statement.
- Before: 很多人以为咖啡变酸是豆子的问题。真相是：水温太低。
- After: 很多人以为咖啡变酸是豆子的问题，其实是水温太低。
- Before: 搬家只用了一上午。更绝的是：没花一分钱。
- After: 搬家只用了一上午，没花一分钱。
- Legitimate when: a real two-level analysis, or suspense the author wants. Here the common belief is content, so it stays.

**R3. Aphorism as closer** (strong)
A short maxim ending each paragraph; X是Y的底色/语言/货币.
- Before: 他每天给客户回电话。沟通，是信任的底色。
- After: 他每天给客户回电话。
- Legitimate when: the line is the author's thesis, a quotation or a single deliberate ending.

**R4. Forced triads** (medium)
Three near-synonyms or three identical clauses, the last one grander.
- Before: 晨跑让人更清醒、更精神、更有活力。我跑了两个月，上午确实不犯困了。
- After: 晨跑让人更精神。我跑了两个月，上午确实不犯困了。
- Legitimate when: three distinct facts, steps or legal elements; speeches. Never add or drop a real item to change the count.

**R5. Era opener** (strong)
随着…的发展, 在当今社会, 在…时代 leading into any topic.
- Before: 随着生活水平的不断提高，越来越多的人开始养猫。本文介绍怎样选猫粮。
- After: 养猫的人越来越多，本文介绍怎样选猫粮。
- Legitimate when: a real covariation (随着气温下降，电池续航会缩短) or the trend is the subject.

**R6. Announcing the content** (strong)
本文将从三个方面, 让我们深入探讨, 话不多说, 一句话总结, 划重点.
- Before: 接下来，让我们一起深入了解押金怎么退。退房当天，押金原路退回。
- After: 退房当天，押金原路退回。
- Legitimate when: a long document needs a road map, or the sentence limits scope (本节只讲本地安装).

**R7. Uplifting or recap ending** (strong)
综上所述, 总之, 未来可期, 让我们拭目以待, 机遇与挑战并存; also the pep talk (与其抗拒，不如拥抱变化; 只有不断学习，才能立于不败之地) and a lesson nobody drew (这件事告诉我们…).
- Before: 二期工程预计九月动工。总之，挑战与机遇并存，我们有理由相信，小区的明天会更好。
- After: 二期工程预计九月动工。
- Legitimate when: it adds a decision, a limit or a sincere wish; papers and legal reasoning. Never invent a next step to fill the gap.

**R8. 首先/其次/最后 mould** (medium)
Any topic cut into three equal parts, each built as claim, gloss, uplift.
- Before: 首先，店面小。其次，租金低。最后，老板一个人就忙得过来。
- After: 店面小，租金低，老板一个人就忙得过来。
- Legitimate when: real order or ranking, instructions, exam essays, set report templates.

**R9. Question answered at once** (medium)
为什么？因为…; 那么…呢？答案很简单 as a hinge between paragraphs.
- Before: 为什么选择周四发货？因为周四快递站最空。
- After: 我们选在周四发货，因为那天快递站最空。
- Legitimate when: FAQ, teaching, interviews, real doubt, complaint or comic timing (你说气不气？).

**R10. Machine-gun fragments** (medium)
Runs of three-to-six-character sentences, or one sentence per paragraph, for drama.
- Before: 灯灭了。全灭了。整栋楼。没有一点光。
- After: 整栋楼的灯全灭了，没有一点光。
- Legitimate when: poetry, dialogue, action, a mobile layout the client wants, emphasis in a personal voice (我试了，真试了).

**R11. Whole-audience opener and false range** (medium)
无论你是新手还是专家; 从X到Y with no shared scale.
- Before: 无论您是刚入门的新手，还是经验丰富的专业人士，都能在这里找到想要的毛线。店里有六十种颜色。
- After: 店里的毛线有六十种颜色。
- Legitimate when: a real range (从周一到周五) or a real either-way condition (无论是否会员，都要预约).

**R12. Hedge pile** (medium)
可能, 或许, 在一定程度上 layered on one claim.
- Before: 这或许在一定程度上可能会影响睡眠。
- After: 这可能会影响睡眠。
- Legitimate when: the hedges mark different limits (condition, sample, probability). Always keep one of the same strength.

**R13. Defence nobody asked for** (medium)
别误会, 我并不是说…, 当然，这绝不意味着…, 叠个甲 against an objection no reader raised.
- Before: 别误会，我并不是说电子书一无是处，查资料时它确实更快。这批旧教材没有电子版，只能借纸质的。
- After: 查资料时，电子书确实更快。这批旧教材没有电子版，只能借纸质的。
- Legitimate when: it stops a wrong inference (投诉少了，但不能说问题少了，客服电话停过三天). Strip only the shell: a named case, cost or limit inside it is content.

**R14. Warm-up that repeats the heading or the question** (medium)
The first sentence says the heading again, or a reply first retells what the other person has just written.
- Before: `## 退票规则` 退票规则十分重要，需要认真了解。开演前两小时停止退票。
- After: `## 退票规则` 开演前两小时停止退票。
- Legitimate when: the first sentence defines or limits (退票次数按自然日计算); a standalone document needs the background.

**R15. One mould for every paragraph** (medium)
Each paragraph runs claim, example, significance; the whole text runs summary, points, the same summary; every sentence opens with the same subject.
- Before: 新公园种了两百棵树，这为居民带来了福祉。公园还修了两公里步道，这同样为居民带来了福祉。
- After: 新公园为居民种了两百棵树，还修了两公里步道。
- Legitimate when: comparison by fixed criteria, clauses, set templates, a deliberate refrain. Regroup by content; do not vary lengths for their own sake.

**R16. Clipped benefit tags** (medium)
毫不费力, 省心省力, 告别烦恼, 不留死角 hung on the end of a sentence like ad copy.
- Before: 新锅盖可以竖着放，省心省力，毫不费力，告别烦恼。
- After: 新锅盖可以竖着放，用着省心。
- Legitimate when: slogans. 无需安装, 不留胶痕 are product claims: keep them.

### Register and voice

**T1. Chatbot residue** (strong)
当然可以！以下是…, 希望对您有所帮助, 截至我的知识更新. Once is enough in a finished document.
- Before: 当然！以下是为您整理的停水通知：周五9点至12点停水。希望对您有所帮助！
- After: 停水通知：周五9点至12点停水。
- Eager offers (要不要我…, 你一回复我就…) lose the sales tone, but a real commitment keeps its actor, condition and strength: 批准后，我可以周二交草案 is not 我周二交草案.
- Legitimate when: letters, customer service, transcripts. A data cut-off (截至6月底) is information.

**T2. Flattery and scripted empathy** (strong)
这个问题问得非常好, 你的感受完全正常, 这不是你的错, addressed to nobody in particular.
- Before: 你能意识到这一点，已经做得很好了。报税6月30日截止。
- After: 报税6月30日截止。
- Legitimate when: real condolence, thanks or feedback on something the person did.

**T3. Performed candour** (weak-alone)
说实话, 说白了, 坦白讲, 讲真 before a neutral fact. Never insert it to sound human.
- Before: 说实话，图书馆周末九点开门。
- After: 图书馆周末九点开门。
- Also 我必须诚实地说 and 缺点也说一句，免得你们说我收了钱: cut the pose, keep the drawback it introduces.
- Legitimate when: a reluctant admission, or the author's real verbal habit.

**T4. Vague authority** (medium)
专家指出, 研究表明 or 业内人士认为 with no source. Keep the attribution and put the query to the author outside the text.
- Before: 有研究表明，午睡有助于提高下午的工作效率，这充分证明了午睡的重要性。
- After: 有研究表明，午睡有助于提高下午的工作效率。
- A percentage credited to 研究 or 数据 with no name stays attributed and goes into your questions. So does 全球首个 or 史上第一: it is a claim, not decoration.
- Legitimate when: the source is named nearby, or news style protects it. Never invent one or turn the claim into plain fact.

**T5. Insider pose** (medium)
没人告诉你, 90%的人都不知道, 大多数人都搞错了, 建议收藏.
- Before: 90%的人都不知道！鸡蛋其实应该尖头朝下放。
- After: 鸡蛋应该尖头朝下放。
- Legitimate when: Xiaohongshu, Douyin or Weibo copy that wants the platform voice; a sourced figure.

**T6. 您/你 drift** (medium)
English "you" gives no signal, so the two alternate.
- Before: 您可以在设置里改昵称，你的好友会马上看到。
- After: 你可以在设置里改昵称，好友会马上看到。
- Legitimate when: the speaker or addressee changes. Follow the brand; if unknown, keep the majority form.

**T7. Talking about the previous draft** (medium)
A page that says 本页已重新整理, 现已优化, 不再 to readers who never saw the old version.
- Before: 本页已重新整理，内容更加清晰。门诊时间为8点至17点。
- After: 门诊时间为8点至17点。
- Legitimate when: changelogs, migration guides, replies to reviewers, a change the reader must act on.

**T8. Pasted platform slang** (medium)
姐妹们, 谁懂啊, 绝绝子, 封神, 保姆级, 干货满满, 狠狠… stacked to sound young, sometimes next to 诚然 and 综上所述. Settle on one register.
- Before: 姐妹们谁懂啊！这款保姆级拖把真的狠狠爱了！拖头可以拆下来机洗。
- After: 我很喜欢这款拖把，拖头可以拆下来机洗。
- Legitimate when: the client wants the platform voice, or it is the author's own. One such word is ordinary.

**T9. Engagement hooks** (medium)
你猜怎么着, 未来的你会感谢现在的自己, a shock number or a stack of titles (名校背景、连续创业者) in front of a small point.
- Before: 只用30天，阅读量暴涨10倍！你猜他怎么做到的？他每天固定在晚上八点更新。
- After: 他每天固定在晚上八点更新，30天里阅读量涨了10倍。
- Legitimate when: social copy, a real invitation to reply, credentials that bear on the claim. The number stays as claimed; ask for its source.

**T10. Verdicts on the reader** (strong)
你已经超越了大多数人, 你不是懒，你只是太累了, 你已经走在正确的路上: a certificate or a diagnosis the writer cannot give.
- Before: 能问出这个问题，说明你已经超越了大多数人。你不是懒，你只是太累了。申请表在二楼领。
- After: 申请表在二楼领。
- Legitimate when: the speaker knows the person, a character says it, or the praise is about one piece of work (第二段的例子选得好).

**T11. A gap filled with a guess** (medium)
No information turns into a character trait or a story: 可能为人低调, 想必经历了不少困难.
- Before: 公开资料没有他的出生年份，他想必为人低调。他1998年开了第一家店。
- After: 公开资料没有他的出生年份。他1998年开了第一家店。
- Legitimate when: the author marks a guess and gives grounds; it stays a guess. 没找到资料 does not mean the thing does not exist.

### Formatting

**F1. Bold label lists** (strong)
Every bullet is **标签：** plus one vague sentence.
- Before: `- **便捷性：** 可以在线预约。` `- **灵活性：** 可以改期一次。`
- After: 可以在线预约，也可以改期一次。
- Legitimate when: parameters, steps, independent items for scanning. Lose no item when merging.

**F2. Bold and emoji as decoration** (medium)
- Before: 🎯 **重点**：**周六**之前把**钥匙**还给前台。
- After: 周六之前把钥匙还给前台。
- Legitimate when: warnings, UI labels, status legends, social posts.

**F3. Dash as universal glue** (medium)
—— for every aside, cause and punchline. The mark is native; the density is not. Rebuild the clause instead of swapping the mark.
- Before: 他终于开口了——只说了一个字——好。
- After: 他终于开口了，只说了一个字：好。
- Legitimate when: an explanation, an interruption in speech, a change of topic, the author's habit.

**F4. Quotation marks as a highlighter** (medium)
Ordinary words in “ ” to look clever.
- Before: 这趟车帮老人解决了“最后一段路”的“小烦恼”。
- After: 这趟车帮老人解决了最后一段路的小烦恼。
- Legitimate when: real quotation, irony, a term on first use, a word under discussion.

**F5. Needless English** (medium)
An ordinary word glossed in English, or English left where Chinese is ordinary.
- Before: 请在 deadline 之前提交反馈（feedback）。
- After: 请在截止日期之前提交反馈。
- Legitimate when: a term new to the reader at first mention, product and protocol names, settled abbreviations (API, PR), office speech in dialogue.

**F6. Headline mould** (medium)
"X：Y" on every heading, 终极指南, 全解析, 从入门到精通; or a row of abstractions (效率、体验与成长) that does not say what the section covers.
- Before: 阳台种菜全解析：解锁都市田园的终极指南
- After: 阳台种菜指南
- Legitimate when: a column format or a chosen SEO title. Do not change headings that serve as anchors without permission.

**F7. Everything becomes a list** (medium)
A short answer or a connected story cut into numbered points or a table (现状, 行动, 结果).
- Before: `1. 现状：水管漏水` `2. 行动：周二换了接头` `3. 结果：不漏了`
- After: 水管漏水，周二换了接头，现在不漏了。
- Legitimate when: steps, parameters, duties, data to compare. Moving a table into prose must not lose a cell.

## Word and phrase list

Tier 1: usually worth fixing outside its home genre. Tier 2: only in clusters.

| Word or phrase | Plainer | Tier |
| --- | --- | --- |
| 赋能 | 帮、支持 (say how) | 1 |
| 抓手、着力点 | 办法、从…入手 | 1 |
| 底层逻辑 | 原理、原因 | 1 |
| 打通心智、占领心智 | 让人记住 | 1 |
| 价值沉淀、方法论沉淀 | 经验、总结 | 1 |
| 在当今社会、在当今快节奏的世界中 | cut | 1 |
| 随着科技的发展、随着时代的进步 | cut | 1 |
| 具有里程碑意义、划时代的意义 | cut, or say what changed | 1 |
| 开启新篇章、谱写新篇章、迈向新台阶 | cut | 1 |
| 奠定坚实基础、注入新活力、赋予新内涵 | cut, or name the effect | 1 |
| 未来可期、拭目以待、机遇与挑战并存 | cut, or name the difficulty | 1 |
| 让我们深入探讨、让我们一起来看看 | cut | 1 |
| 希望对您有所帮助、以下是为您整理的 | cut | 1 |
| 稳稳接住、稳稳托住 | 理解、回应 | 1 |
| 使您能够、帮助您轻松 | 可以、能 | 1 |
| 彰显、诠释 | 说明、表现, or cut the clause | 2 |
| 助力 | 帮、支持 | 2 |
| 打造、构建 | 做、建、开发 | 2 |
| 深耕、聚焦、布局 | 长期做、专注、进入 | 2 |
| 闭环、链路、颗粒度、矩阵、生态 | name the steps, the detail, the products | 2 |
| 全方位、多维度、多层次 | cut or list | 2 |
| 一站式、无缝、丝滑 | say what is combined | 2 |
| 至关重要、不可或缺 | 重要、离不开, or give the reason | 2 |
| 发挥着重要作用、具有重要意义 | say what it does | 2 |
| 释放潜力、提升体验、优化流程 | name the change | 2 |
| 值得注意的是、需要指出的是 | cut | 2 |
| 众所周知、不言而喻、毋庸置疑 | cut | 2 |
| 综上所述、总而言之、总的来说 | cut | 2 |
| 此外、与此同时、不仅如此 | 也、还, or nothing | 2 |
| 本质上、归根结底、说到底 | cut | 2 |
| 旨在、致力于 | 为了、想、在做 | 2 |
| 进行、开展、予以、加以 | the verb itself | 2 |
| 在一定程度上、从某种意义上说 | keep one hedge | 2 |
| 拉满、封神、炸裂、天花板 | plain praise, or cut | 2 |
| 百年未有之大变局、站在新的历史节点上 | cut | 1 |
| 姐妹们、谁懂啊、绝绝子、保姆级、干货满满 | cut, or 很好、详细 | 1 |
| 未来已来、拥抱变化、乘风破浪 | cut | 1 |
| 拉通、对齐、触达 | 统一、商量好、联系到 | 2 |
| 痛点、卡点 | 问题、卡住的地方 | 2 |
| 沉淀 | 积累、记录下来 | 2 |
| 洞察 | 发现、看出 (keep as a product name) | 2 |
| 赛道、风口、蓝海 | 行业、机会 | 2 |
| 降本增效 | 省钱、提高效率 | 2 |
| 顶层设计、方法论 | 整体规划、做法 | 2 |
| 协同、联动 | 一起做、配合 (keep for named mechanisms) | 2 |
| 兜底、收口、根因、坐实、揪出来 | 处理好、收尾、原因、确认、找到 (keep in incident reports) | 2 |
| 深远影响、举足轻重、令人瞩目、前所未有 | 影响很大, or the comparison itself | 2 |
| 广受关注、引发热议、一致好评 | say who said what | 2 |
| 蓬勃发展、日新月异、与日俱增 | 发展很快、越来越多 | 2 |
| 守正创新、砥砺前行、踔厉奋发 | cut | 2 |
| 高质量发展、可持续发展、良性循环 | name the change (keep as policy terms) | 2 |
| 积极地、有效地、深入地、充分地 | cut | 2 |
| 换句话说、也就是说、由此可见 | cut if nothing new follows | 2 |
| 不得不说、诚然、更重要的是 | cut; keep a real concession or ranking | 2 |
| 梳理、拆解、盘点 | 整理、分析、列举 | 2 |
| 量身定制、满足多样化需求 | say what can be changed | 2 |

## Typography and orthography

Items marked (GB) follow the national standards named at the top. The rest is common editorial practice. A client's style guide wins over both.

- **Width:** full-width ，。；：？！（） in Chinese text; half-width in code, URLs, versions, decimals and whole English sentences.
- **Quotation marks:** “ ” outside, ‘ ’ inside. Straight quotes are usually a keyboard or export default: normalise them if the publication uses curly ones. Some Mainland sites choose 「」; keep it if consistent.
- **End mark and closing quote** (GB): a full quotation keeps its 。 inside and takes none after (他说：“周三交。”). A quoted fragment has no 。 inside; the sentence's own mark follows the quote (他说自己“还没想好”。). ？ and ！ belonging to the quotation stay inside. A comma inside is right when the speech is interrupted (“快来，”她说，“车要开了。”).
- **顿号** (GB): separates short parallel words; none before 等, and normally none between adjacent items in “ ” or 《》 (《边城》《围城》). Long items take commas, with ，以及 before the last and ，等等 at the end.
- **Titles** (GB): 《》 for books, articles, films, songs, newspapers, TV programmes; 〈〉 inside 《》. Not for brands, courses, awards, organisations, meetings or events. Chinese has no italic tradition for titles or emphasis.
- **Dash** (GB): —— takes two characters, no spaces. A single — joins places and periods (北京—上海). Number ranges take ～ or —.
- **Ellipsis** (GB): ……, not "..." or 。。。; not together with 等.
- **Colon** (GB): avoid a colon inside the scope of another colon in one sentence, and use none where there is no pause. 原因是： before a list or a quotation is fine; before a short clause drop the colon (原因是下雨).
- **Ordinals** (GB): 一、 but 第一， and 首先，; 1. with a dot, not 1、; nothing after （一） or （1）. Levels run 一、（一）1.（1）. 1、 is widespread in informal text: fix it only in formal or published work.
- **Headings** (GB): normally no end mark; ？ ！ …… are allowed. Captions take no 。.
- **Spacing:** none between Chinese characters or around full-width marks. A space between Chinese and Latin letters or digits (用 iPhone 拍) is a house choice: keep whichever dominates.
- **Latin words in Chinese text:** official capitalisation (GitHub, iPhone), no spaces around the slash between parallel terms, full-width （） for a gloss inside a Chinese sentence.
- **Numbers** (GB): Arabic for measurements, statistics and codes; characters for fixed words and for approximations made of two adjacent numbers or 几 (三五天, not 3、5天; 十几个). Elsewhere both are allowed: treat like items alike. Large figures combine digits with 万 or 亿: 350万, not 3.5百万. 4千 is wrong; 4000 or 四千. A comma every three digits is allowed.
- **Ranges** (GB): repeat 万, 亿 and %: 13万～17万元, 15%～30%. Other units may be given once (100～150千克).
- **Approximation:** one marker: 约50人 or 50人左右, not 约50人左右.
- **Dates and times** (GB): 2026年3月5日 or 2026-03-05; no two-digit years. 下午4点40分 or 16:40.
- **截至 / 截止:** 截至6月 or 截止到6月 with a time after it; 报名6月1日截止. Avoid 截止目前.
- **Percent:** from 10% to 12% is 2个百分点, not 2%.
- **Hyphen, minus, range mark and dash** are different signs; do not swap them while tidying punctuation.
- **Currency:** 200元 or ¥200, not both.
- **Foreign names** (GB): · between the parts (简·奥斯汀). Use the established Mainland translation.
- **Frequent slips:** 的/地/得, 做/作, 账户 (not 帐户), 部分 (not 部份), 登录网站 (not 登陆). Correct them only when one reading is possible. Leave 其它 alone.

## Frozen words

Compare these before and after an edit. If one disappears, the claim has probably changed.

- **Negation:** 不能, 不会, 不得, 不是, 不要, 不可, 不必, 不再, 不需要, 不支持, 不包括, 不含, 没有, 无法, 无需, 并非, 并未, 尚未, 从未, 未经, 禁止, 严禁.
- **Certainty and plans:** 可能, 或许, 也许, 大概, 大约, 左右, 预计, 计划, 有望, 争取, 似乎, 据说, 据称, 通常, 往往, 估计, 未必, 尽量. Also check by eye: 约, 拟, 将, 已, 了.
- **Limits and conditions:** 至少, 最多, 至多, 不超过, 不少于, 不低于, 超过, 不到, 不满, 未满, 仅限, 仅供, 只有, 只能, 只限, 除非, 除外, 以内, 截至, 必须, 应当. Also check by eye: 才, 就, 都, 仅, 等, 起, 以上, 以下.

Removing an empty 不是X，而是Y lowers the count of 不是; that is expected. The scripts do not compare numbers written in characters (三成, 两百): check those yourself.

## Register notes

- **你 / 您:** consumer apps and social media mostly use 你; banks, medical services, government and customer service use 您. Careful writing avoids 您们; use 各位.
- **Written and spoken pairs:** 与/和, 若/如果, 即/就是, 将/会. Keep one level. Making everything colloquial is as wrong as making everything formal.
- **Official documents and contracts:** keep 予以, 应当, 不得, 特此通知 and repeated full names. 应当 and 可以 are different obligations.
- **Academic:** keep 显著 when it is statistical, subjectless method sentences, hedges and the placement of citations.
- **Papers, continued:** 首次 and 证明 are research claims: query them, do not soften them silently. 未观察到提升 is not 证明无效. Passive and subjectless method sentences are normal. The abstract and the figure captions need their own limits, even if the text repeats them. In replies to reviewers keep 已修改, 拟修改 and 未采纳 apart.
- **Grant applications:** 拟检验, 计划, 预期 and 已完成 are different states. Ambition with a stated question and method is not a cliché; report a missing link outside the text.
- **Marketing:** keep offer, price, deadline, eligibility and every promise. A supplier's figure stays the supplier's (供应商称).
- **README, release notes, API pages:** say what it is and does, then stop. Keep versions, parameters, 必填/可选, status codes, issue numbers and the order of steps; one field has one name throughout. A list of changes stays a list. Thanks and declarations (感谢一路相伴, 共同见证) can go.
- **FAQ and instructions:** answer first, but never move a warning or precondition behind the action it protects. 部分用户 is not 所有用户, 可能 is not 会.
- **Status reports:** keep dates, owners, risks and what is still open. If the figure is missing, say so to the user; do not write 效果明显 in its place.
- **Interviews and case studies:** direct quotes stay as they are. Never add pauses or slang to make a speaker sound real.
- **Essays and forum posts:** mixed or unresolved feelings stay unresolved. Slow passages, asides and grumbling are content.
- **Dialogue and personal voice:** keep 啊, 呗, 嘛, repetition, self-correction, sarcasm and dialect (咋, 忒, 巴适).
- **Taiwan vocabulary in Simplified characters** (软体, 网路, 程式, 萤幕 for 软件, 网络, 程序, 屏幕) usually comes from automatic conversion. Ask about the audience, then localise if it is the Mainland.
- **Singapore and Malaysia** also write Simplified Chinese (巴刹, 德士, 组屋). That is a regional standard, not an error.
- **Leave as they are:** slang the author uses knowingly, trade terms (翻台率, 动销), coined names, older or classical phrasing.

## Do not over-correct

- **Subjectless sentences are native.** Do not add 我们 or 系统 to make a sentence "active".
- **Do not chop at every comma.** One Chinese sentence may hold several clauses where English needs full stops.
- **Do not ban** 不是…而是…, 此外, 因此, 被, —— or four-character phrases. Each is normal; only empty or crowded use is a fault.
- **Do not drop 之一 and keep 最:** 最受欢迎的面馆之一 is a weaker claim than 最受欢迎的面馆.
- **Do not turn plain written Chinese into chat** by adding 其实, 说白了, 吧 or 啦.
- **Do not strip 等:** 茶、咖啡等 is an open list, 茶和咖啡 a closed one.
- **Do not cut a repeated word by rotating synonyms.** 重要, 关键, 核心 in turn is worse than 重要 three times.
- **Do not swap one frame for another:** 乍看 for 表面上, 究其根本 for 归根结底.
- **Do not make the abstract concrete.** 提升效率 is not 节省时间; 有挑战 is not 技术难题. An abstract sentence may stay abstract.
- **Check word boundaries and what each modifier governs** when splitting a sentence, then see that 都, 只 and 分别 still cover the same people or things.
- **Leave ambiguous pronouns and actors alone.** If the text does not say who did it, neither do you.
- **Watch small shifts in meaning:**

| Original | Bad edit | What was lost |
| --- | --- | --- |
| 可以周二交 | 周二会交 | ability became a promise |
| 不能排除漏水 | 可能是漏水 | an open option became a lean |
| 不只因为价格 | 不是因为价格 | a partial cause became an excluded one |
| 试过这两把钥匙 | 各试了一次 | a count was invented |
| 颜色不对 | 颜色太深 | a direction was invented |
| 建立制度 | 完善制度 | implies that one already existed |
| 鼓声响起的同时，幕布拉开 | 鼓声响过，幕布拉开 | simultaneous became sequential |
| 给没带伞的学员发雨衣 | 学员没带伞，给他们发雨衣 | some became all |
| 停电不能归因于天气 | 停电与天气无关 | an excluded explanation became a claim of no link |
| 抬手作势要敲门 | 敲了门 | a gesture became an action |
| 只发给会员的亲友 | 只发给会员亲友 | may now read as members and friends |
| 走到车站要八分钟 | 八分钟就能上车 | the end point moved |
| 未发现问题 | 没有问题 | a limit of the check disappeared |
