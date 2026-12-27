# Thai (th)

Norms checked against Royal Society of Thailand guidance. Scan rules tested on about 650,000 characters of human-written text: news, blogs, technology writing and encyclopedia articles.

## What is specific to this language

- Thai needs no subject, tense, plural or article. English forces all four, so translated Thai fills up with `คุณ`, `มัน`, `ได้`, `จะ`, `ของคุณ` that carry nothing.
- Verbs get wrapped: `ทำการตรวจสอบ`, `มีการปรับปรุง`, `ให้การสนับสนุน` instead of the bare verb.
- `การ` and `ความ` turn verbs and adjectives into nouns. One is normal; a stack of them mirrors English "-tion" and "-ness".
- `ถูก` as an all-purpose passive. By tradition it marks something unwelcome (`ถูกปรับ`, `ถูกโกง`).
- `อย่าง` + adjective for every English "-ly", `โดยการ` for "by -ing", `หนึ่งใน…ที่…ที่สุด` for "one of the most".
- A pause or a sentence break is a space. Semicolons and dramatic dashes come from English.
- Politeness lives in particles (`ครับ`, `ค่ะ`, `นะ`). Generated text either adds one to every sentence or mixes the speaker's gender.
- Advertising Thai and generated Thai share a vocabulary (`ยกระดับ`, `ตอบโจทย์`, `ครบวงจร`). People write these words too: count clusters, not single words.
- Technical text swings between coined Thai terms nobody says and everyday words left in English.

## Patterns

Ids are stable names, not an order. "Also" lines are variants of the same habit that need their own repair.

### A. Empty framing

### th-01. ไม่ใช่แค่ X แต่คือ Y – strength: strong
Also `ไม่เพียงแต่…แต่ยัง…` when repeated. The frame denies something nobody claimed so that Y looks bigger. Say Y.
Before: แอปจดโน้ตนี้ไม่ใช่แค่สมุดจด แต่คือผู้ช่วยส่วนตัวที่เข้าใจคุณ ค้นโน้ตเก่าด้วยเสียงได้
After: แอปจดโน้ตนี้ค้นโน้ตเก่าด้วยเสียงได้
Legitimate when: it corrects a real misunderstanding (`ปัญหาอยู่ที่สายชาร์จ ไม่ใช่แบตเตอรี่`), or both halves are facts. One `ไม่เพียงแต่` in formal prose is ordinary Thai.
Also a run of denials before the point (`ไม่ใช่เพราะ… ไม่ใช่เพราะ… แต่เพราะ…`). Before: ลูกค้าหายไปไม่ใช่เพราะราคา ไม่ใช่เพราะรสชาติ แต่เพราะที่จอดรถ
After: ลูกค้าหายไปเพราะที่จอดรถ ไม่ใช่เพราะราคาหรือรสชาติ

### th-02. "In the fast-changing age" opener – strength: strong
`ในยุคดิจิทัลที่เปลี่ยนแปลงอย่างรวดเร็ว`, `ในโลกปัจจุบันที่…`, `ปฏิเสธไม่ได้ว่า`. It delays the subject and adds neither a date nor a fact.
Before: ในยุคที่เทคโนโลยีพัฒนาอย่างรวดเร็ว ร้านอาหารเล็ก ๆ ก็เริ่มรับออเดอร์ผ่านไลน์
After: ร้านอาหารเล็ก ๆ ก็เริ่มรับออเดอร์ผ่านไลน์แล้ว
Legitimate when: the period matters and is named (`ช่วงโควิด`, `ตั้งแต่ปี 2563`).
Also the reader who could be anyone: `ไม่ว่าคุณจะเป็นมือใหม่หรือมืออาชีพ`. Before: ไม่ว่าคุณจะเป็นมือใหม่หรือมืออาชีพ การลับมีดก็ต้องเริ่มจากแช่หินในน้ำสิบนาที
After: ก่อนลับมีดต้องแช่หินในน้ำสิบนาที
Keep it when both groups are really covered and the text says something different to each.

### th-03. Announcing instead of saying – strength: strong
`มาเจาะลึกกันเลย`, `ในบทความนี้เราจะพาคุณไป…`, `สิ่งสำคัญที่ต้องรู้คือ`, `ควรทราบว่า`.
Before: ในบทความนี้เราจะพาคุณไปเจาะลึกเรื่องต่อประกันรถ สิ่งสำคัญที่ต้องรู้คือต้องต่อก่อนหมดอายุ
After: ประกันรถต้องต่อก่อนหมดอายุ
Legitimate when: a spoken script or video intro, once; a long guide that needs to say what it covers.
Also "it depends on many factors" before the answer (`มีหลายปัจจัยที่ต้องพิจารณา`, `ไม่มีคำตอบตายตัว`). Before: การเลือกปุ๋ยมีหลายปัจจัยที่ต้องพิจารณา ดินเหนียวให้ใช้ปุ๋ยหมัก
After: ดินเหนียวให้ใช้ปุ๋ยหมัก

### th-04. Stock ending – strength: strong
`ท้ายที่สุดนี้`, `กล่าวโดยสรุป`, `อนาคต…อยู่ในมือคุณ`, `มาร่วมก้าวไปด้วยกัน` with nothing new after it.
Before: ฝากเงินได้ที่ทุกสาขา กล่าวโดยสรุป การออมเป็นสิ่งสำคัญ เริ่มต้นวันนี้เพื่ออนาคตที่ดีกว่า
After: ฝากเงินได้ที่ทุกสาขา
Legitimate when: `สรุป` introduces a decision, a result or a real recap of a long text.
Also a well-wishing forecast (`อนาคตที่สดใสรออยู่`, `ก้าวต่อไปที่น่าจับตามอง`). Before: ทีมจะทดสอบต่อวันศุกร์ เชื่อได้เลยว่าอนาคตที่สดใสรออยู่ข้างหน้า
After: ทีมจะทดสอบต่อวันศุกร์
Real plans and dated predictions stay.

### th-05. "Which reflects…" tail – strength: strong
`ซึ่งสะท้อนให้เห็นถึง…`, `ซึ่งแสดงให้เห็นถึงความมุ่งมั่น…`, `อันเป็นการตอกย้ำ…` hung on a finished fact.
Before: เทศบาลเปิดห้องสมุดถึงสี่ทุ่ม ซึ่งสะท้อนให้เห็นถึงความมุ่งมั่นในการส่งเสริมการเรียนรู้
After: เทศบาลเปิดห้องสมุดถึงสี่ทุ่ม
Legitimate when: the tail is a finding (`ยอดขายลดสามเดือนติด ซึ่งสะท้อนว่าลูกค้าเก่าไม่กลับมา`).
Also an ordinary event promoted to a milestone (`นับเป็นก้าวสำคัญ`, `จุดเปลี่ยนครั้งสำคัญ`, `หน้าประวัติศาสตร์ใหม่`). Before: ห้องสมุดเปิดวันอาทิตย์ตั้งแต่เดือนมีนาคม นับเป็นก้าวสำคัญของการเรียนรู้ในชุมชน
After: ห้องสมุดเปิดวันอาทิตย์ตั้งแต่เดือนมีนาคม
Keep it when the text shows what changed because of the event.

### th-06. Unnamed authority – strength: medium
`ผู้เชี่ยวชาญกล่าวว่า`, `จากการศึกษาพบว่า`, `งานวิจัยหลายชิ้นชี้ว่า` with no source.
Before: ผู้เชี่ยวชาญต่างให้การยอมรับว่าการนอนก่อนห้าทุ่มดีต่อสุขภาพ
After: ผู้เชี่ยวชาญบอกว่าการนอนก่อนห้าทุ่มดีต่อสุขภาพ
Tell the user, outside the text, that no source is given.
Legitimate when: the source is named nearby. Never supply one, and never turn the attributed opinion into a fact.
Also an unnamed crowd or award: `ได้รับการยอมรับอย่างกว้างขวาง`, `เป็นที่ยอมรับในระดับสากล`. Ask by whom; if nobody knows, that is the author's decision to cut.
Also a source that is named but missing from the text's own reference list. Leave it unchanged and report it.

### th-24. Maxim that sounds deep – strength: medium
`ความไว้ใจคือภาษาของทีม`, `การเดินทางสำคัญกว่าจุดหมาย`. An abstract noun is defined by another abstract noun. Find the claim underneath and say that.
Before: ความสะอาดคือภาษาแห่งความใส่ใจ ร้านนี้ล้างเครื่องชงทุกคืน
After: ร้านนี้ล้างเครื่องชงทุกคืน
Legitimate when: a proverb, a quotation, or an image the writer goes on to develop. Temple, family and essay writing uses sayings sincerely.

### th-25. Quotable closer or stated moral – strength: strong
A paragraph ends by repeating its point as a slogan, or a story is told and then its lesson explained (`เรื่องนี้สอนให้รู้ว่า`, `เพราะเรื่องเล็ก ๆ สร้างความเปลี่ยนแปลงที่ยิ่งใหญ่`).
Before: ย้ายถังขยะมาไว้ใกล้ประตูแล้วขยะบนพื้นลดลงครึ่งหนึ่ง เพราะบางครั้งเรื่องเล็ก ๆ ก็สร้างความเปลี่ยนแปลงที่ยิ่งใหญ่
After: ย้ายถังขยะมาไว้ใกล้ประตูแล้วขยะบนพื้นลดลงครึ่งหนึ่ง
Legitimate when: the last line adds a fact or advice, in fables and sermons, or in a columnist's habitual ending.

### th-26. Question or scene used as a bridge – strength: medium
`แล้วเรื่องนี้หมายความว่าอย่างไร?`, `ลองจินตนาการว่า…`, `เคยสงสัยไหมว่า…`, `ผลลัพธ์น่ะหรือ?`. The next sentence answers at once, so start there.
Before: แล้วเรื่องนี้หมายความว่าอย่างไรสำหรับผู้เช่า? ค่าเช่าจะครบกำหนดทุกวันที่ 5
After: สำหรับผู้เช่า ค่าเช่าจะครบกำหนดทุกวันที่ 5
Legitimate when: talks, teaching, FAQs, or a question the piece works to answer. Leave an open question open.

### th-27. Arguing with nobody – strength: medium
`อย่าเข้าใจผิด`, `หลายคนอาจคิดว่า…`, `บางคนอาจแย้งว่า…` answer an objection no reader has made.
Before: อย่าเพิ่งเข้าใจผิด เราไม่ได้บอกว่าหม้อเก่าไม่ดี แต่หม้อใบใหม่ใช้ไฟน้อยกว่า
After: หม้อใบใหม่ใช้ไฟน้อยกว่า
Legitimate when: the misunderstanding is common and matters (`หลายคนคิดว่ายานี้กินก่อนนอนได้ แต่ต้องกินหลังอาหาร`), or someone in the text raised it. Real limits and conditions are not objections: keep them.

### th-28. Importance stamped on – strength: medium
`สิ่งที่ไม่ควรมองข้ามคือ`, `ถือเป็นเรื่องสำคัญอย่างยิ่ง`, `นี่คือจุดที่น่าสนใจ`. The text grades its point instead of showing why it matters.
Before: อีกสิ่งหนึ่งที่ไม่ควรมองข้ามคือ ปั๊มตัวที่สองทำงานเฉพาะตอนกลางวัน
After: ปั๊มตัวที่สองทำงานเฉพาะตอนกลางวัน
Legitimate when: the reason follows (`สำคัญ เพราะค่าไฟกลางคืนถูกกว่า`), or it is a safety warning.

### th-29. Praise with nothing behind it – strength: medium
`ระดับโลก`, `สวรรค์ของคนรัก…`, `ไร้ขีดจำกัด`, `คุณค่ามหาศาล`. Keep the opinion at its plain strength and drop the scenery. Do not put an invented figure in its place.
Before: คาเฟ่แห่งนี้เปรียบเสมือนสวรรค์ของคนรักแมว ตกแต่งสวยระดับโลก มีแมวสิบสองตัว
After: คาเฟ่นี้ตกแต่งสวย มีแมวสิบสองตัว
Legitimate when: the rank is real (`แชมป์ระดับโลก`), or it is the writer's own review voice (`ชอบร้านนี้มาก`).

### th-30. Benefit with the cost denied – strength: medium
`โดยไม่ลดทอนคุณภาพ`, `โดยไม่ต้องแลกกับความปลอดภัย`. It sounds like a guarantee and gives nothing to check, but it is still a claim: keep it, say it plainly, and ask how it is achieved.
Before: เตาใหม่อบขนมได้มากขึ้นสองเท่าโดยไม่ลดทอนคุณภาพ
After: เตาใหม่อบขนมได้มากขึ้นสองเท่า และคุณภาพยังเท่าเดิม
Legitimate when: the means are given (`ไม่ต้องหยุดระบบ เพราะคัดลอกทีละชุด`), or the wording is contractual.

### th-31. "Despite the challenges" – strength: medium
`แม้จะเผชิญกับความท้าทายมากมาย แต่…ก็ยังคงเติบโต`. Vague trouble is balanced by vague success. Name the trouble the text names.
Before: ตลาดยังคนแน่นแม้จะเผชิญกับความท้าทายในด้านที่จอดรถซึ่งมีไม่เพียงพอ
After: ตลาดยังคนแน่น แม้ที่จอดรถไม่พอ
Legitimate when: both sides are concrete. Keep every real limitation.

### th-32. Product brought on stage – strength: medium
`เราตื่นเต้นที่จะประกาศ` is "we're excited to announce"; `พบกับ…ที่จะเปลี่ยนชีวิตคุณ` is "meet…". Say what is new.
Before: เราตื่นเต้นเป็นอย่างยิ่งที่จะประกาศบทใหม่ของแอป พบกับโหมดกลางคืนในหน้าตั้งค่า
After: แอปมีโหมดกลางคืนแล้ว เปิดได้ในหน้าตั้งค่า
Legitimate when: event posters and shop posts (`พบกันวันเสาร์นี้`), introducing a person, one warm line in a personal announcement.

### th-33. Unnamed relation – strength: medium
`มีความเชื่อมโยงกับ`, `มีส่วนเกี่ยวข้องกับ` where the text itself says what the role was.
Before: คุณนภามีความเชื่อมโยงใกล้ชิดกับโรงละคร โดยเป็นผู้จัดการตั้งแต่ปี 2541 ถึง 2549
After: คุณนภาเป็นผู้จัดการโรงละครตั้งแต่ปี 2541 ถึง 2549
Legitimate when: the source says no more (never guess the role), or it is a legal or statistical term (`มีความสัมพันธ์กับความเสี่ยงที่สูงขึ้น`).

### th-34. Secret knowledge and performed candour – strength: medium
`ความจริงที่ไม่มีใครบอกคุณ`, `เคล็ดลับที่หลายคนไม่รู้`, `ขอพูดตรง ๆ แบบไม่อ้อมค้อม` before an ordinary fact.
Before: ความจริงที่ไม่มีใครบอกคุณคือ แป้งขึ้นช้าถ้าครัวเย็น
After: แป้งขึ้นช้าถ้าครัวเย็น
Legitimate when: a real admission follows (`บอกตรง ๆ ว่าร้านนี้เป็นของพี่สาว`), or the author talks this way elsewhere.

### B. Translated grammar

### th-07. ทำการ / ดำเนินการ + verb – strength: strong
Wrapper verbs carry no meaning outside official text.
Before: เจ้าหน้าที่จะทำการตรวจสอบเอกสารและดำเนินการแจ้งผลทางอีเมล
After: เจ้าหน้าที่จะตรวจสอบเอกสารและแจ้งผลทางอีเมล
Legitimate when: `ทำการบ้าน`, `วันทำการ`, `ที่ทำการ`, `เปิดทำการ`; set phrases (`ทำการทดลอง`, `ทำการแข่งขัน`); official procedure (`อยู่ระหว่างดำเนินการ`). `มีการ` is fine when the actor is unknown (`มีการขึ้นราคาเมื่อเดือนก่อน`).
Also `ทำการ` or `ได้มีการ` round a borrowed verb. Before: ทีมได้ทำการ deploy ไปยัง staging เรียบร้อยแล้ว
After: ทีม deploy ขึ้น staging เรียบร้อยแล้ว
Also `เป็นการ` closing a sentence with a label. Before: ร้านแจกถุงผ้า ซึ่งถือเป็นการช่วยลดขยะพลาสติก
After: ร้านแจกถุงผ้าเพื่อช่วยลดขยะพลาสติก

### th-08. Neutral or good news with ถูก – strength: medium
Before: ร้านนี้ถูกก่อตั้งโดยสองพี่น้องในปี 2558 และถูกเลือกให้เป็นร้านดีเด่น
After: สองพี่น้องก่อตั้งร้านนี้ในปี 2558 และร้านได้รับเลือกให้เป็นร้านดีเด่น
Legitimate when: the event is unwelcome (`ถูกระงับบัญชี`); the actor is unknown and dropping `ถูก` would change who acts; technical "is called" (`ฟังก์ชันถูกเรียก`); `ถูก` meaning cheap or correct. Neutral `ถูก` is now common in news, so do not chase every one.
Three repairs, by what the source gives you:
- The actor is named: make it the subject, as above.
- It is an honour or a benefit: `ได้รับ`. Before: ครูสมศรีถูกเชิญไปบรรยาย
  After: ครูสมศรีได้รับเชิญไปบรรยาย
- A system does it routinely and nobody asks who: drop `ถูก`. Before: ใบเสร็จจะถูกส่งเข้าอีเมลทุกสิ้นเดือน
  After: ใบเสร็จจะส่งเข้าอีเมลทุกสิ้นเดือน
Do not drop it if the subject would then seem to act by itself (`พนักงานถูกเรียกพบ`).

### th-09. Nominalisation chain – strength: strong
`มีความจำเป็นที่จะต้อง`, `มีความสามารถในการ`, `ทำให้เกิดการเปลี่ยนแปลงในการ…`.
Before: พนักงานมีความจำเป็นที่จะต้องมีความเข้าใจในการใช้งานระบบ
After: พนักงานต้องเข้าใจวิธีใช้ระบบ
Legitimate when: fixed terms (`ความดันโลหิต`, `การคุ้มครองข้อมูลส่วนบุคคล`), legal and academic text; economic terms (`ความสามารถในการแข่งขัน`).
Also `ของ` between stacked nouns. Before: การปรับปรุงคุณภาพของการให้บริการของพนักงานของร้าน
After: การปรับปรุงคุณภาพบริการของพนักงานในร้าน

### th-10. Subjects and possessives Thai would drop – strength: strong
`คุณ`, `ของคุณ`, `เรา`, `มัน`, `สิ่งนี้` in every clause.
Before: คุณสามารถเปลี่ยนรหัสผ่านของคุณได้ในหน้าบัญชีของคุณ สิ่งนี้จะช่วยให้คุณปลอดภัยขึ้น
After: เปลี่ยนรหัสผ่านได้ในหน้าบัญชี จะช่วยให้ปลอดภัยขึ้น
Legitimate when: the actor changes, there is a contrast, or `มัน` is casual speech (`มันร้อนมาก`). Never "repair" a dropped subject by adding one.

### th-11. คุณสามารถ / ช่วยให้คุณสามารถ / อนุญาตให้คุณ – strength: strong
"You can", "lets you", "allows you to". Thai puts `ได้` after the verb phrase or just starts with the verb.
Before: ฟีเจอร์นี้อนุญาตให้คุณสามารถแชร์ไฟล์กับทีมของคุณ
After: ใช้ฟีเจอร์นี้แชร์ไฟล์กับทีมได้
Legitimate when: real permission (`ผู้ปกครองอนุญาตให้ไป`), or a right the reader holds (`คุณสามารถยกเลิกได้ทุกเมื่อ`).

### th-12. อย่าง + adjective on every verb – strength: medium
`อย่างมีประสิทธิภาพ`, `อย่างราบรื่น`, `อย่างต่อเนื่อง`, `อย่างแท้จริง` translate "-ly" and often say nothing.
Before: ทีมทำงานร่วมกันอย่างมีประสิทธิภาพและส่งมอบงานอย่างรวดเร็ว
After: ทีมทำงานร่วมกันได้ดีและส่งงานเร็ว
Legitimate when: the manner is the point (`อ่านออกเสียงอย่างช้า ๆ`).

### th-13. หนึ่งใน…ที่…ที่สุด – strength: medium
"One of the most…". Grammatical and common in news, but as praise it is a superlative without proof.
Before: เชียงใหม่คือหนึ่งในเมืองที่น่าหลงใหลที่สุดในประเทศไทย มีวัดเก่าหลายร้อยแห่ง
After: เชียงใหม่เป็นเมืองมีเสน่ห์ มีวัดเก่าหลายร้อยแห่ง
Legitimate when: a ranking exists, or membership in a group is the fact (`หนึ่งในสมาชิกผู้ก่อตั้ง`).

### th-14. Number placed before the noun – strength: weak-alone
`สามปัจจัย`, `ห้าขั้นตอน` works as a headline; running text takes noun + number + classifier.
Before: มีสามเหตุผลที่ลูกค้าเลิกใช้
After: ลูกค้าเลิกใช้ด้วยเหตุผลสามข้อ
Legitimate when: headlines, and nouns that are their own classifier (`สามวัน`, `สองปี`, `ห้าประเทศ`).

### th-15. โดยการ / สำหรับ carried over from "by" and "for" – strength: medium
Before: สำหรับการสมัคร คุณสามารถทำได้โดยการกรอกแบบฟอร์ม
After: สมัครได้โดยกรอกแบบฟอร์ม
Legitimate when: `สำหรับ` sets up a real topic contrast (`สำหรับสมาชิกเก่า ไม่ต้องสมัครใหม่`).

### th-35. "Is a thing that", "serves as", "is designed to" – strength: medium
`เป็นสิ่งที่สำคัญ`, `ทำหน้าที่เป็น`, `ถูกออกแบบมาเพื่อ` where Thai uses an adjective, `เป็น` or the verb itself.
Before: การล้างมือเป็นสิ่งที่สำคัญ อ่างนี้ถูกออกแบบมาเพื่อให้เด็กใช้ และทำหน้าที่เป็นที่ล้างผลไม้ด้วย
After: การล้างมือสำคัญ อ่างนี้ทำไว้ให้เด็กใช้ และใช้ล้างผลไม้ด้วย
Legitimate when: something really stands in for another (`โต๊ะเก่าทำหน้าที่เป็นเคาน์เตอร์ชั่วคราว`), or the design intent is the fact. `ถือเป็น` and `นับเป็น` are ordinary written Thai.

### th-36. Manual-speak – strength: medium
Phrases copied from English documentation. Each has its own repair:

| Calque | English behind it | Thai |
|---|---|---|
| ตรวจสอบให้แน่ใจว่าคุณได้… | make sure you have… | เช็กว่า…แล้ว |
| ในกรณีที่คุณต้องการที่จะ… | in case you want to… | ถ้าจะ… |
| โฟลเดอร์ที่ซึ่งไฟล์ถูกเก็บไว้ | the folder where… | โฟลเดอร์ที่เก็บไฟล์ |
| คืนค่ากลับมาซึ่งรายการ… | returns a list… | คืนรายการ… |
| ข้อผิดพลาดจะถูกโยน | an error is thrown | จะได้ error |
| สามารถที่จะ… | is able to… | …ได้ |

Before: ตรวจสอบให้แน่ใจว่าคุณได้เสียบสายแล้ว ในกรณีที่คุณต้องการที่จะพิมพ์สองหน้า ให้กดปุ่มซ้าย
After: เช็กว่าเสียบสายแล้ว ถ้าจะพิมพ์สองหน้า ให้กดปุ่มซ้าย
A check stays a check: "make sure Node is installed" does not become "install Node".
Legitimate when: a warning about money or safety (`ตรวจสอบให้แน่ใจว่าเลขบัญชีถูกต้องก่อนโอน`); `ในกรณีที่` in a formal notice; `ที่ซึ่ง` in literary prose.

### th-37. Stacked relative clauses – strength: medium
`ที่…ซึ่ง…อันเป็น…` follow one another as English "which… that…". Cut the chain where a new statement begins.
Before: ร้านที่อยู่ริมคลองซึ่งเปิดมาตั้งแต่ปี 2530 ที่ขายขนมไทยซึ่งทำสดทุกเช้าจะปิดเดือนหน้า
After: ร้านขนมไทยริมคลองจะปิดเดือนหน้า ร้านนี้เปิดมาตั้งแต่ปี 2530 และทำขนมสดทุกเช้า
Legitimate when: law and official documents, or a single clause that identifies which one is meant.

### C. Rhythm and structure

### th-16. Connector at every sentence start – strength: medium
`นอกจากนี้`, `ยิ่งไปกว่านั้น`, `อย่างไรก็ตาม`, `ดังนั้น`, `ในขณะเดียวกัน`.
Before: ห้องพักกว้าง นอกจากนี้ยังมีครัว ยิ่งไปกว่านั้น ยังอยู่ใกล้รถไฟฟ้า
After: ห้องพักกว้าง มีครัว และอยู่ใกล้รถไฟฟ้า
Legitimate when: it marks a real contrast, condition or sequence.
Also two connectors doing one job. Before: ห้องมีครัว ยิ่งไปกว่านั้น นอกจากนี้ยังมีระเบียงอีกด้วย
After: ห้องมีครัวและมีระเบียงด้วย
`ดังนั้น…จึง` is a normal pair and stays.

### th-17. Synonym triad – strength: medium
Three words that mean one thing.
Before: บริการของเรารวดเร็ว ว่องไว และทันใจ
After: บริการของเรารวดเร็ว
Legitimate when: three different facts. Native doublets (`สะดวกสบาย`, `ดูแลรักษา`) are normal word-building, not padding. Never cut a real third item.
Also a row of abstract virtues in front of the actual list. Before: รุ่นนี้มาพร้อมนวัตกรรม ความก้าวหน้า และความเป็นไปได้ใหม่ ๆ โดยเพิ่มโหมดกลางคืนและปุ่มย้อนกลับ
After: รุ่นนี้เพิ่มโหมดกลางคืนและปุ่มย้อนกลับ

### th-18. Dramatic fragments – strength: medium
Before: ไม่มีค่าธรรมเนียม ไม่มีขั้นต่ำ ไม่มีข้อผูกมัด แค่คุณกับเงินของคุณ
After: ไม่มีค่าธรรมเนียม ยอดขั้นต่ำ หรือข้อผูกมัด
Legitimate when: ad headlines, and short sentences that each add a fact.
Also the same event told three times in fragments. Before: กุญแจหาย หายไปเลย หาเท่าไรก็ไม่เจอ ต้องเรียกช่าง
After: กุญแจหาย หาไม่เจอ ต้องเรียกช่าง

### th-19. Stacked hedges – strength: medium
Keep one hedge, at the original level of certainty.
Before: วิธีนี้อาจจะน่าจะพอช่วยลดค่าไฟได้บ้าง
After: วิธีนี้น่าจะช่วยลดค่าไฟได้บ้าง
Legitimate when: casual speech, where softeners are politeness.

### th-38. Same subject, sentence after sentence – strength: weak-alone
Thai drops a repeated subject and chains the verbs.
Before: เธอตรวจหม้อน้ำ เธอตรวจท่อ จากนั้นเธอโทรหาช่าง
After: เธอตรวจหม้อน้ำกับท่อ แล้วโทรหาช่าง
Legitimate when: the repetition builds feeling (`ผมรอแล้ว ผมโทรแล้ว ผมก็ยังไม่รู้`), or steps are parallel. Keep the order of events.

### th-39. Treadmill and tidy blocks – strength: medium
One idea is restated in new words, or every paragraph runs claim, explanation, wrap-up at the same length. Ask what each sentence adds.
Before: การสำรองข้อมูลเป็นเรื่องสำคัญ ข้อมูลหายแล้วลำบาก ถ้าไม่มีสำเนา งานก็เสี่ยง การป้องกันไฟล์จึงจำเป็น
After: ถ้าไม่สำรองข้อมูลไว้ งานอาจหายได้
Legitimate when: teaching, spoken scripts, and summaries for readers who skip. Do not vary lengths for their own sake.

### th-40. ตั้งแต่…ไปจนถึง without a scale – strength: weak-alone
"From X to Y" joins two unrelated things to sound wide.
Before: พิพิธภัณฑ์มีทุกอย่างตั้งแต่หม้อดินโบราณไปจนถึงจักรยานสมัยใหม่
After: พิพิธภัณฑ์มีทั้งหม้อดินโบราณ จักรยานสมัยใหม่ และของอื่น ๆ
Legitimate when: there is a real scale or route (`ตั้งแต่ 5 ถึง 40 คน`, `ตั้งแต่เบาไปจนถึงรุนแรง`).

### th-41. Punctuation as drama – strength: medium
Long dashes as pauses, a full stop after every short clause, an exclamation mark on plain information, one-word questions. A space, `คือ`, `แต่` or `เพราะ` usually does the job.
Before: ผลออกมาแล้ว — ชัดเจน — เครื่องเสีย! ต้องเปลี่ยนใหม่!
After: ผลออกมาแล้วชัดเจนว่าเครื่องเสีย ต้องเปลี่ยนใหม่
Legitimate when: ranges (`14:20–14:47`), one deliberate break, an author who likes dashes, `!` in posts and chat.

### D. Register and residue

### th-20. Particle errors – strength: strong
A particle on every sentence of an article, `ครับ` and `ค่ะ` from the same narrator, or `นะค่ะ` (the correct form is `นะคะ`). `คะ` asks or softens, `ค่ะ` states.
Before: ร้านเปิดสิบโมงค่ะ ปิดสองทุ่มค่ะ มีที่จอดรถค่ะ แวะมาได้เลยนะค่ะ
After: ร้านเปิดสิบโมง ปิดสองทุ่ม มีที่จอดรถ แวะมาได้เลยนะคะ
Legitimate when: customer chat, where a particle per message is expected. Do not add particles to articles or strip them from mail.

### th-21. Chatbot residue – strength: strong
`แน่นอนครับ!`, `เป็นคำถามที่ดีมาก`, `หวังว่าข้อมูลนี้จะเป็นประโยชน์`, `หากมีคำถามเพิ่มเติม…`.
Before: แน่นอนครับ! เส้นทางนี้ปิดซ่อมถึงวันศุกร์ หวังว่าข้อมูลนี้จะเป็นประโยชน์นะครับ
After: เส้นทางนี้ปิดซ่อมถึงวันศุกร์
Legitimate when: real customer service. `ขออภัยในความไม่สะดวก` in a notice is Thai courtesy, not residue.
Also praise for the person asking, or their question told back to them. Before: ขอบคุณสำหรับคำถามที่น่าสนใจเกี่ยวกับการคืนสินค้า ซึ่งเป็นเรื่องที่ลูกค้าหลายท่านกังวล คืนสินค้าได้ภายใน 7 วัน
After: คืนสินค้าได้ภายใน 7 วัน
In a reply to a complaint, one specific sentence of acknowledgement stays.

### th-22. Coined Thai for technical terms – strength: strong
If a Thai developer has to translate the term back to understand it, use the English one. For general readers explain it once.
Before: ส่งคำขอดึงเพื่อแก้จุดปลายทางของ API ในสภาพแวดล้อมการผลิต
After: เปิด PR แก้ endpoint ของ API บน production
Legitimate when: established Thai words stay (`ฐานข้อมูล`, `รหัสผ่าน`, `เซิร์ฟเวอร์`, `ไฟล์`, `ผู้ใช้`, `สำรองข้อมูล`); interface labels, legal terms and quotations are never touched. See the table of terms below.
Check the sense first: a shop's `สาขา` is not a Git branch, `ภาวะแข่งขัน` in a market is not a race condition, `ปรับใช้นโยบาย` is not a deploy. If the text does not show which is meant, keep its wording.
Also English grammar left on the loanword. Before: มี PRs หลายตัวที่ merged แล้วแต่ยังไม่ deployed
After: มี PR หลายตัวที่ merge แล้วแต่ยังไม่ deploy

### th-23. Bold labels, emoji headings, bullets for narrative – strength: medium
Before: ✨ **ทำเลดี:** ใกล้ตลาด ✨ **ราคาถูก:** เดือนละ 4,000 บาท
After: ห้องอยู่ใกล้ตลาด ราคาถูก เดือนละ 4,000 บาท
Legitimate when: documentation, price lists, and shop posts on Facebook or LINE, where emoji are a real human habit.
Also bold scattered through prose. Before: ร้านรับ **บัตรเครดิต** และ **พร้อมเพย์** แต่ไม่รับ **เช็ค**
After: ร้านรับบัตรเครดิตและพร้อมเพย์ แต่ไม่รับเช็ค
Keep bold on a warning, a defined term or a button name. When a label goes, any condition in brackets after it stays.
Also raw Markdown (`**`, `##`) pasted into LINE, Facebook or mail that does not render it: remove the marks, keep the words.
Also narrative cut into bullets. Thai carries cause and sequence with `เพราะ`, `พอ`, `แล้ว`, `จึง`; put a link back only when the text itself states it.

### th-42. Talk of drafts, handover and knowledge limits – strength: strong
`นี่คือบทความฉบับปรับปรุง`, `ในฉบับปรับปรุงนี้`, `ตามข้อมูลล่าสุดที่ฉันมี`, an unfilled `[ชื่อลูกค้า]`. The reader never saw the draft or the chat.
Before: ตามข้อมูลที่มีอยู่ ณ ปัจจุบัน ในฉบับปรับปรุงใหม่นี้ กำหนดขนาดไฟล์สูงสุดที่ 10 MB
After: กำหนดขนาดไฟล์สูงสุดที่ 10 MB
Legitimate when: a changelog compares versions (`เพิ่มจาก 5 MB เป็น 10 MB`), a template, or a real limit of the sources. An unfilled slot is reported to the user, not guessed.

### th-43. Heading said again – strength: medium
The first sentence repeats the heading, or a short piece carries school headings (`บทนำ`, `บทสรุป`, `ภาพรวม`).
Before: under the heading "เวลาเปิดร้าน": เวลาเปิดร้านของเรามีรายละเอียดดังต่อไปนี้ เปิดเก้าโมงเช้า
After: under the same heading: เปิดเก้าโมงเช้า
Legitimate when: theses and reports with a fixed layout. Headings themselves are changed only if the user asks.

### th-44. Telling readers what they just said – strength: medium
Only for replies where the earlier message is available: the answer defines terms and retells the background, and the decision comes last.
Before: ตามที่คุยกันไว้ว่าต้องรอผลตรวจสายไฟ ช่างมาตรวจเมื่อวันจันทร์และผ่านแล้ว ดังนั้นย้ายเข้าวันศุกร์ได้ครับ
After: ย้ายเข้าวันศุกร์ได้ครับ ช่างตรวจสายไฟเมื่อวันจันทร์แล้วและผ่าน
Legitimate when: the text stands alone or the reader is new. Bad news in Thai is cushioned first: keep one sentence of context, but do not blur the news itself.

### th-45. Generic call for comments – strength: medium
`แล้วคุณล่ะ คิดเห็นอย่างไร คอมเมนต์บอกกันได้เลย` fits any post.
Before: เราลดเวลาแพ็กของเหลือเก้านาที แล้วคุณล่ะ คิดเห็นอย่างไร คอมเมนต์บอกกันได้เลย
After: เราลดเวลาแพ็กของเหลือเก้านาที
Legitimate when: the writer wants a specific answer, or a call to action was asked for. A shop page that always ends this way is keeping its voice.

### th-46. Two names for one thing – strength: medium
A term glossed in English every time, a common word glossed at all (`ข้อมูล (data)`), or Thai and English forms of one term taking turns (`แคช`, `cache`).
Before: ระบบล้างหน่วยความจำแคช (cache) ทุกคืน ถ้าแคช (cache) เต็มก่อน ให้ล้าง cache เอง
After: ระบบล้าง cache ทุกคืน ถ้า cache เต็มก่อน ให้ล้างเอง
Also one product renamed in every sentence. Before: แอปซิงก์ข้อมูลตอนกลางคืน แพลตฟอร์มจะส่งรายงานตอนเช้า หากโซลูชันขัดข้อง ระบบจะแจ้งทีม
After: แอปซิงก์ข้อมูลตอนกลางคืนและส่งรายงานตอนเช้า หากแอปขัดข้อง ระบบจะแจ้งทีม
Legitimate when: a new term is explained once for general readers (`การเข้ารหัสแบบสมมาตร (symmetric encryption)`). For developers write the term alone. Where both forms are normal, keep the one the author uses more.

### th-47. English for everyday words – strength: medium
Office code-switching pasted into prose for general readers. Technical nouns stay; plain verbs go back to Thai.
Before: ทีม discuss กันแล้ว decide ว่าจะ postpone งานไปวันจันทร์
After: ทีมคุยกันแล้วตัดสินใจเลื่อนงานไปวันจันทร์
Legitimate when: chat, a team's own notes, or a speaker who talks like this. Never respell an established Thai loanword in Latin letters (`เซิร์ฟเวอร์` stays).

### th-48. Jump in register – strength: medium
One passage changes voice: officialese inside a friendly post, or bolted-on slang and `555` in a formal one.
Before: ประตูรั้วฝืดอีกแล้วค่ะ ขอโทษนะคะ ทั้งนี้ กลไกดังกล่าวมีความจำเป็นต้องได้รับการหล่อลื่นเป็นประจำทุกสัปดาห์
After: ประตูรั้วฝืดอีกแล้วค่ะ ขอโทษนะคะ ต้องหยอดน้ำมันทุกสัปดาห์
Legitimate when: quotations, fixed notices, several credited authors. Bring the odd passage to the author's voice, not the reverse.

## Word and phrase list

Tier 1: usually cut or replace. Tier 2: act when several stand together.

| Word or phrase | Replacement | Tier |
|---|---|---|
| ปลดล็อกศักยภาพ | cut; say what it does | 1 |
| ภูมิทัศน์ของ (figurative "landscape") | วงการ, ตลาด | 1 |
| ไร้รอยต่อ | ใช้ต่อกันได้เลย, or cut | 1 |
| เปิดศักราชใหม่ | cut | 1 |
| ประสบการณ์ที่เหนือระดับ | name the feature | 1 |
| ไม่ว่าคุณจะเป็น…หรือ… | name the real reader | 1 |
| มีบทบาทสำคัญใน | say what it does | 2 |
| ยกระดับ | ปรับปรุง, ทำให้ดีขึ้น | 2 |
| พลิกโฉม | เปลี่ยน | 2 |
| เจาะลึก | อธิบาย, ดูละเอียด | 2 |
| หัวใจสำคัญ | สำคัญที่สุดคือ | 2 |
| ตอบโจทย์ | เหมาะกับ, ใช้ได้กับ | 2 |
| ครบวงจร / ครบครัน | list what is included | 2 |
| ขับเคลื่อน (figurative) | ผลักดัน, or the verb | 2 |
| ล้ำสมัย | say what is new | 2 |
| อย่างมีประสิทธิภาพ | cut or give the result | 2 |
| อย่างแท้จริง | cut | 2 |
| เป็นสิ่งที่สำคัญ | สำคัญ | 2 |
| ไร้ขีดจำกัด | give the real limit, or cut | 1 |
| สวรรค์ของ (figurative) | name what is there | 1 |
| คุณค่ามหาศาล / ศักยภาพมหาศาล | say what it is good for | 1 |
| วิสัยทัศน์อันยิ่งใหญ่ | say what is planned | 1 |
| กุญแจสำคัญ / กุญแจสู่ความสำเร็จ | สำคัญ, or say why | 2 |
| ระดับโลก (as praise) | cut, unless there is a ranking | 2 |
| ก้าวล้ำ | say what is new | 2 |
| เติมเต็ม (figurative) | the plain verb | 2 |
| ผสมผสาน…อย่างลงตัว | มีทั้ง…และ… | 2 |
| เพื่อให้มั่นใจว่า / เพื่อให้แน่ใจว่า | ให้…, จะได้… | 2 |
| อย่างราบรื่น / อย่างต่อเนื่อง | cut, unless the manner is the fact | 2 |
| มากยิ่งขึ้น | ขึ้น | 2 |
| เนื่องจากข้อเท็จจริงที่ว่า | เพราะ | 1 |
| เพื่อที่จะ | เพื่อ | 2 |
| ในส่วนของ | cut, or ส่วน | 2 |
| เป็นจำนวนมาก (after a noun) | มาก, หลาย | 2 |

Literal and technical uses are not on this list: `ยกระดับสิทธิ์` (privilege escalation), `ภูมิทัศน์` in landscaping, `ขับเคลื่อนล้อหลัง`, `ไร้รอยต่อ` for clothing or pipes.

## Technical terms

A sample of the judgement in th-22, not a full dictionary. For general readers use plain Thai or explain the term once.

| Coined or literal Thai | Developers write | Leave it when |
|---|---|---|
| คำขอดึง, คำขอผสาน | PR, pull request, merge request | – |
| ความขัดแย้งในการผสาน | merge conflict | – |
| จุดปลายทางของ API | endpoint | `จุดปลายทาง` is a place on a route |
| ภาวะแข่งขัน | race condition | the subject is a market |
| ปรับใช้ขึ้นระบบ | deploy | a policy or method is applied |
| สภาพแวดล้อมการผลิต / จำลอง | production / staging | it is a factory or a simulation |
| ตัวแปรสภาพแวดล้อม | environment variable, env var | the subject is ecology |
| การรั่วไหลของหน่วยความจำ | memory leak | – |
| การย้อนกลับรุ่น | rollback | – |
| ตัวปรับสมดุลโหลด | load balancer | – |
| ฟังก์ชันเรียกกลับ | callback | – |
| สาขา (Git) | branch | a shop or a field of study |
| แคช, ทดสอบ | cache, test | either form is normal: keep the author's |

## Typography and orthography

- Sentences are separated by a space. The Royal Society's punctuation rules do allow a full stop at the end of a sentence, but everyday prose leaves it out: follow the text, and act only when it mixes both. The dot stays in abbreviations (`น.`, `พ.ศ.`, `ดร.`).
- Space on both sides of a number or a Latin word inside Thai text, and before an opening quotation mark or bracket.
- Lists: items separated by spaces, with a space before `และ` when there are three or more (`ลาเต้ มัทฉะ และดริป`), none when there are two. Commas are acceptable when items contain spaces or Latin text.
- Quotation marks “…”, with ‘…’ inside. Straight quotes are common on the web: require consistency only.
- `ๆ` (mai yamok): the Royal Society norm is a space on both sides (`เด็ก ๆ เล่น`). Web usage often closes the front (`เด็กๆ`). Keep the author's style, one per text. It repeats the same word only: `คนคนนี้`, not `คน ๆ นี้`; `นานา`, not `นา ๆ`; `ผลละ 20 บาท`, not `ผล ๆ ละ`.
- `ฯลฯ` and `เป็นต้น` do the same job: use one. `อาทิ` and `เช่น` also: not `อาทิเช่น`. `ได้แก่` introduces a complete list, so no `ฯลฯ` after it. `เช่น…เป็นต้น` is discouraged in strict usage and accepted in many style manuals: leave it.
- Arabic digits in general text, Thai digits in official documents. Thousands comma, decimal point: `1,250.50 บาท`.
- `10%` or `ร้อยละ 10`, not both at once (`ร้อยละ 10%`).
- Dates: `25 ธันวาคม 2569`, Buddhist Era (CE + 543). Never convert eras silently; when both occur, label them `พ.ศ.` and `ค.ศ.`
- Common misspellings: `อนุญาติ` → `อนุญาต`, `สังเกตุ` → `สังเกต`, `นะค่ะ` → `นะคะ`.
- Numbers written out for reading aloud: a final 1 after a ten or a hundred is `เอ็ด` (`ยี่สิบเอ็ด`, `ร้อยเอ็ด`), not `ยี่สิบหนึ่ง`. `ร้อยเดียว` and `คนเดียว` mean "only": if `ห้าสิบเดียว` could mean either 51 or just 50, ask. Leave a script's spelled-out numbers in words.
- Code formatting is for code, commands, flags and file names, not for ordinary terms such as deploy or API. Write product names as their owners do (`GitHub`, `PostgreSQL`, `macOS`).
- Never insert spaces between words to "clean up": Thai does not separate words.

## Register notes

- First person (`ผม`, `ฉัน`, `ดิฉัน`, `เรา`, `หนู`) signals gender, age and distance. Keep the author's. If the text has none, leave it out.
- `ครับ` (male speaker), `ค่ะ/คะ` (female speaker): do not change or guess. `คับ`, `ค้าบ`, `จ้า`, `นะค้า` in chat are deliberate.
- Written-formal words (`เนื่องจาก`, `ดังกล่าว`, `จึง`) belong in reports; conversational text prefers `เพราะ`, `นี้`, `เลย`. Fix a mix inside one paragraph, not the level itself.
- Royal vocabulary (`ราชาศัพท์`) and monastic terms stay exactly as written.
- Dialect and internet spellings in quotes stay.
- Reports, news and notices keep neutral `การ`/`ความ` forms, `มีรายงานว่า` and polite apologies. Do not turn them into chat.
- Guides for the general public use words on the user's screen exactly as shown, and plain Thai for the rest (`ยืนยันตัวตนสองขั้นตอน`, not `2FA` with no explanation).
- Spoken scripts keep breath-length phrases and spellings chosen for the reader's mouth.

## Frozen words

Losing or adding one of these changes the claim. The first three groups are counted by `freeze.py`; the last must be compared by eye because the forms also occur inside other words.

- Negation: `ไม่`, `มิได้`, `ห้าม`, `ยังไม่`
- Hedges: `อาจจะ`, `น่าจะ`, `คาดว่า`, `ประมาณ`, `เท่าที่ทราบ`
- Limits and conditions: `ไม่เกิน`, `อย่างน้อย`, `เว้นแต่`, `ยกเว้น`, `เท่านั้น`
- By eye: `อาจ` (also in `อาจารย์`), `ต้อง` against `ควร`, `เฉพาะ`, `ภายใน`, `ถ้า`, `กำลัง`, `จะ`, `แล้ว` (status of an action), `มีแผนจะ` against `เสร็จแล้ว`, `เกิน` against `ตั้งแต่` (over 10, or 10 and over), `ก่อน` against `ภายใน`

Removing a "not only" frame (th-01) lowers the negation count; that warning is expected.

## Do not over-correct

1. Do not strip `แต่`, `ก็`, `เลย`, `พอ…ก็`, `นี่แหละ`: they are what makes Thai sound spoken by a person.
2. Do not delete every `ได้`, `จะ`, `การ`, `ความ`. Most are grammar; only stacks are a fault.
3. Do not turn `ถูก` into an active sentence when that means inventing an actor.
4. Do not add subjects or pronouns for "clarity" where context already gives them.
5. Do not add or remove politeness particles across a genre boundary (chat, mail, article).
6. Do not replace loanwords people use (`อัปเดต`, `ออเดอร์`, `ฟีเจอร์`) with coined Thai.
7. Do not add full stops, or commas between clauses.
8. Do not split a long sentence only for its length: Thai chains clauses with spaces.
9. Do not swap words that already work for "better" ones (`เพิ่มขึ้น` into `สูงขึ้น`), or stiffen a casual voice (`เจ๋งมาก` into `ยอดเยี่ยมมาก`).
10. Do not turn plain Thai into English because developers also say the English word.
11. Do not move the blame or the finding: `มีผู้ใช้รายงานว่าอาจเกิดจาก…` does not become a statement of the cause.
