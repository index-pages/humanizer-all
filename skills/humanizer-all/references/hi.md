# Hindi (hi)

Norms checked against the Central Hindi Directorate's 2024 standard. Scan rules tested on about 400,000 words of human-written blogs, news and reference text.

## What is specific to this language

- Two registers sit side by side: Sanskritised (`तथा`, `एवं`, `उपयोगकर्ता`, `प्रदान करना`) and everyday (`और`, `इस्तेमाल`, `देना`). Generated text defaults to the first for every reader. This is the largest single tell.
- Translated copy keeps English scaffolding: `एक` for "a", `आप` and `अपना` for every "you/your", `यह` for the dummy "it".
- Light verbs swell: `प्रदान करना`, `सुनिश्चित करना`, `सक्षम बनाना` where `देना`, `पक्का करना`, `सकना` would do.
- `के द्वारा` copies English "by". Hindi names the actor with `ने` or leaves it out.
- Strings of `के … के … की` come from English noun stacks.
- Hindi puts the verb last, so many sentences end in `है`. That is grammar, not a tell.
- Hinglish is a real register. `मीटिंग`, `अपडेट`, `फ़ोन` are Hindi words now; coinages in their place sound more artificial, not less.
- The particles `ही`, `भी`, `तो`, `न` carry the human voice. Keep every one the author wrote.

## Patterns

Ids are stable names, not an order. "Also" lines are variants that need their own repair.

**Tests for a doubtful sentence**
- *Delete it.* If the reader loses nothing, leave it out.
- *Move it.* If it would fit another company, town or product unchanged, it says nothing about this one. Use a fact the text already has, or cut.
- *Say it aloud.* If the author would put it more plainly to a colleague in Hindi, write that.

### A. Framing and inflation

### hi-01. न केवल X, बल्कि Y भी – strength: medium, strong when repeated
Good Hindi once; as the default sentence shape it is the English "not only".
Before: यह ऐप न केवल खर्च दर्ज करता है, बल्कि महीने की रिपोर्ट भी बनाता है।
After: यह ऐप खर्च दर्ज करता है और महीने की रिपोर्ट भी बनाता है।
Legitimate when: Y is a real surprise after X; in speeches and essays, once.

### hi-02. यह सिर्फ़ X नहीं, Y है – strength: strong
The slogan form. It denies something nobody said.
Before: यह सिर्फ़ एक दुकान नहीं, एक एहसास है। यहाँ हाथ से बनी मिठाई मिलती है।
After: इस दुकान पर हाथ से बनी मिठाई मिलती है।
Legitimate when: correcting a belief the reader holds.
Also, a countdown of denials. Before: वजह दाम नहीं था। वजह मेन्यू भी नहीं था। वजह शोर था।
After: वजह शोर था, दाम या मेन्यू नहीं।

### hi-03. आज के डिजिटल युग में – strength: strong
Also `आज की तेज़ रफ़्तार दुनिया में`, `बदलते दौर में`. School-essay opening.
Before: आज के डिजिटल युग में छोटे दुकानदार भी यूपीआई से पैसे लेते हैं।
After: छोटे दुकानदार भी अब यूपीआई से पैसे लेते हैं।
Legitimate when: a real then/now comparison follows.
Also, a trend as a run-up. Before: जैसे-जैसे तकनीक विकसित हो रही है, घर से काम करने का महत्व बढ़ता जा रहा है। कमरा ऐसा चुनें जिसका दरवाज़ा बंद होता हो।
After: घर से काम करने के लिए ऐसा कमरा चुनें जिसका दरवाज़ा बंद होता हो।

### hi-04. यह ध्यान देने योग्य है कि – strength: strong
Also `यह ध्यान रखना महत्वपूर्ण है कि`, `यह समझना महत्वपूर्ण है कि`, `यह कहना गलत नहीं होगा कि`. It announces a point and postpones it.
Before: यह ध्यान देने योग्य है कि फ़ॉर्म की आखिरी तारीख 10 जनवरी है।
After: फ़ॉर्म की आखिरी तारीख 10 जनवरी है।
Legitimate when: `गौरतलब है कि` in news introduces background; it is a native journalistic formula, leave it unless it repeats.

### hi-05. महत्वपूर्ण भूमिका निभाता है – strength: medium
"Plays an important role". Name the action.
Before: नींद याददाश्त में महत्वपूर्ण भूमिका निभाती है: कम सोने पर बातें याद नहीं रहतीं।
After: कम सोने पर बातें याद नहीं रहतीं।
Legitimate when: people in an event (`किसानों ने आंदोलन में अहम भूमिका निभाई`). If the text does not say what the thing does, keep the claim plainly (`याददाश्त के लिए नींद ज़रूरी है`) instead of guessing.

### hi-06. चाहे आप X हों या Y / कल्पना कीजिए / आइए जानें – strength: medium
Staged openers from ad copy.
Before: चाहे आप छात्र हों या पेशेवर, आइए जानें कि पासपोर्ट कैसे बनता है।
After: पासपोर्ट कैसे बनता है:
Legitimate when: `आइए` once in a spoken script or video; when the two kinds of reader get different advice.
Also, the imagined scene. Before: कल्पना कीजिए एक ऐसी सुबह की जब बिल अपने आप भर जाएँ। ऐप हर महीने की 5 तारीख को बिल भरता है।
After: ऐप हर महीने की 5 तारीख को अपने आप बिल भरता है। (A concrete scene the text goes on to use can stay.)

### hi-07. Stock ending – strength: strong
`निष्कर्षतः`, `अंत में, यह कहा जा सकता है कि`, `संक्षेप में` before a repetition of the opening.
Before: योग सुबह खाली पेट करें। निष्कर्षतः, यह कहा जा सकता है कि योग हमारे जीवन के लिए अत्यंत महत्वपूर्ण है।
After: योग सुबह खाली पेट करें।
Legitimate when: `कुल मिलाकर` introduces a verdict or a total; academic conclusions.

### hi-08. विशेषज्ञों का मानना है – strength: medium
Before: विशेषज्ञों का यह दृढ़ता से मानना है कि यह तरीका सबसे कारगर है।
After: विशेषज्ञ इस तरीके को सबसे कारगर मानते हैं।
Tell the user, outside the text, that no source is given.
Legitimate when: the source is named nearby. Never supply a name, never turn the opinion into a fact.
Also `अध्ययनों से पता चलता है`, `कई शोध बताते हैं` with no study named. Leave the claim as attributed, or cut it, and ask which study. Dropping only the attribution makes the claim the author's own.

### hi-25. Inflated significance – strength: strong
`मील का पत्थर`, `एक नए युग की शुरुआत`, `… का जीता-जागता प्रमाण है`, `समृद्ध विरासत`. An ordinary fact is promoted to history.
Before: मार्च में पुस्तकालय का समय बढ़ाना शहर के लिए मील का पत्थर साबित हुआ। अब वह रात 9 बजे तक खुला रहता है।
After: मार्च से पुस्तकालय रात 9 बजे तक खुला रहता है।
Legitimate when: the text or a named source argues why the event mattered; obituaries and anniversaries.

### hi-26. Brochure adjectives – strength: medium
`मनमोहक`, `बेजोड़`, `विश्वस्तरीय`, `अविस्मरणीय`, `अद्वितीय`. They would fit any place or product.
Before: झील के मनमोहक किनारे पर बने हमारे विश्वस्तरीय होटल में 12 कमरे हैं।
After: झील के किनारे बने हमारे होटल में 12 कमरे हैं।
Legitimate when: a traveller's or critic's own reaction; `शानदार` and `बढ़िया` in ordinary speech.

### hi-27. Intensifier on every claim – strength: weak-alone
`अत्यंत`, `अत्यधिक`, `वास्तव में`, `सही मायने में`, and above all `महत्वपूर्ण` as the all-purpose adjective.
Before: सही समय पर सिंचाई अत्यंत महत्वपूर्ण है और मिट्टी की जाँच भी अत्यधिक महत्वपूर्ण है।
After: सही समय पर सिंचाई और मिट्टी की जाँच, दोनों बहुत ज़रूरी हैं।
Legitimate when: `वास्तव में` contrasts with a wrong impression. `बेहद` and `बहुत` are everyday words: leave them unless they crowd.

### hi-28. Vague upside – strength: medium
`भविष्य उज्ज्वल है`, `अपार संभावनाएँ`, `नई संभावनाओं के द्वार`, `नए आयाम`.
Before: दोनों अस्पतालों का साथ आना नई संभावनाओं के द्वार खोलता है। जून से उनकी लैब एक होगी।
After: जून से दोनों अस्पतालों की लैब एक होगी।
Legitimate when: a forecast names its basis; blessings and good wishes.

### hi-29. चुनौतियों के बावजूद – strength: medium
Unnamed trouble balanced by unnamed success, often as a closing section.
Before: चुनौतियों के बावजूद मंडी निरंतर आगे बढ़ रही है। पार्किंग की कमी अब भी है।
After: मंडी बढ़ रही है, पर पार्किंग की कमी अब भी है।
Legitimate when: the difficulties are named and weighed. Keep every real limitation.

### hi-30. गुणवत्ता से समझौता किए बिना – strength: medium
The benefit comes with its cost denied. It is still a claim, so state it plainly.
Before: नई भट्ठी गुणवत्ता से समझौता किए बिना दोगुनी रोटियाँ सेंकती है।
After: नई भट्ठी दोगुनी रोटियाँ सेंकती है और रोटियाँ पहले जितनी ही अच्छी बनती हैं।
Legitimate when: the text says how it is done; contracts.

### hi-31. Secret knowledge and announced frankness – strength: medium
`यह बात आपको कोई नहीं बताता`, `यह जानकर आपको हैरानी होगी कि`, `सच कहूँ तो`, `कड़वी सच्चाई यह है कि`.
Before: सच कहूँ तो, यह जानकर आपको हैरानी होगी कि ठंडी रसोई में आटा देर से फूलता है।
After: ठंडी रसोई में आटा देर से फूलता है।
Legitimate when: a real admission follows, or the writer talks this way throughout. A columnist's single `यह जानकर ताज्जुब होगा` is a native turn.

### hi-32. इस लेख में हम जानेंगे – strength: medium
The text describes itself: `आइए विस्तार से समझते हैं`, `अब हम बात करेंगे`.
Before: इस लेख में हम जानेंगे कि केतली कैसे साफ़ करें। पहले उसमें आधी ऊँचाई तक सिरका भरें।
After: केतली साफ़ करने के लिए पहले उसमें आधी ऊँचाई तक सिरका भरें।
Legitimate when: a long paper, a lecture or a video needs a map.

### hi-33. Importance stamped on – strength: medium
`और यही बात मायने रखती है`, `यह अंतर बहुत महत्वपूर्ण है`, `इसे हल्के में न लें`. The text grades its own point.
Before: एक पंप रात भर चलता है और दूसरा सिर्फ़ दिन में, और यही अंतर मायने रखता है।
After: एक पंप रात भर चलता है और दूसरा सिर्फ़ दिन में।
Legitimate when: the consequence follows. Then lead with the consequence. A safety warning stays.

### hi-34. Sayings that sound deep – strength: medium
`X ही सफलता की कुंजी है`, `X की पहली सीढ़ी है`, `X केवल शब्द नहीं, भावना है`.
Before: अनुशासन ही सफलता की कुंजी है। टीम रोज़ सुबह 6 बजे अभ्यास करती है।
After: टीम रोज़ सुबह 6 बजे अभ्यास करती है।
Legitimate when: a real proverb (`बूँद-बूँद से घड़ा भरता है`), a quotation, or an image the author develops.

### hi-35. Product brought on stage – strength: medium
`पेश है …`, `मिलिए … से`, `हमें यह बताते हुए बेहद खुशी हो रही है कि`.
Before: हमें यह घोषणा करते हुए गर्व हो रहा है कि ऐप में डार्क मोड आ गया है! इसे सेटिंग में चालू करें।
After: ऐप में डार्क मोड आ गया है। इसे सेटिंग में चालू करें।
Legitimate when: personal news, invitations, a host introducing a guest or a performance.

### hi-36. कई कारकों पर निर्भर करता है – strength: weak-alone
The sentence postpones the answer: `कई पहलुओं पर ध्यान देना ज़रूरी है`.
Before: सही ताला चुनना कई कारकों पर निर्भर करता है। इनमें वज़न और रेटिंग मुख्य हैं।
After: ताला चुनते समय मुख्य रूप से वज़न और रेटिंग देखें।
Legitimate when: the number helps (`तीन शर्तें पूरी होनी चाहिए`).

### hi-37. Objection nobody raised – strength: medium
`कुछ लोग कह सकते हैं कि`, `आप सोच रहे होंगे कि`.
Before: आप सोच रहे होंगे कि रसीद डाक से क्यों नहीं आती। रसीद ईमेल से भेजी जाती है।
After: रसीद ईमेल से भेजी जाती है।
Legitimate when: essays and debates with a real opponent, FAQs. An option that was weighed and rejected may be a decision record: ask before cutting it.

### B. Calques and grammar

### hi-09. एक as "a/an" – strength: strong in runs
Hindi has no article; `एक` means "one" or "a certain".
Before: दिल्ली एक बड़ा शहर है और यहाँ की मेट्रो एक सुविधाजनक साधन है।
After: दिल्ली बड़ा शहर है और यहाँ की मेट्रो सुविधाजनक साधन है।
Legitimate when: counting; introducing someone (`एक राजा था`); "a certain". One `एक` before a predicate noun is common and correct: act on a run of them.

### hi-10. Every आप and अपना spelled out – strength: strong
The verb ending already shows the person.
Before: आप अपने फ़ोन में अपनी सेटिंग खोलें और आप अपना पासवर्ड बदलें।
After: फ़ोन की सेटिंग खोलें और पासवर्ड बदलें।
Legitimate when: contrast, or real doubt about the owner.

### hi-11. प्रदान करना / सक्षम बनाना / सुनिश्चित करना – strength: strong
"Provide", "enable", "ensure".
Before: यह ऐप आपको घर बैठे बिल का भुगतान करने में सक्षम बनाता है।
After: इस ऐप से घर बैठे बिल भर सकते हैं।
Legitimate when: official text and ceremony (`पुरस्कार प्रदान किया`); `सुनिश्चित करें` in a safety instruction.

### hi-12. के द्वारा passive – strength: medium
Before: यह रिपोर्ट हमारी टीम के द्वारा तैयार की गई है।
After: यह रिपोर्ट हमारी टीम ने तैयार की है।
Legitimate when: headlines, credits, notices (`सरकार द्वारा जारी`), and `जाना`-passives with no actor, which are ordinary Hindi.

### hi-13. के रूप में कार्य करता है – strength: medium
"Serves as".
Before: यह पुल दोनों गाँवों के बीच मुख्य संपर्क के रूप में कार्य करता है।
After: दोनों गाँवों के बीच मुख्य संपर्क यही पुल है।
Legitimate when: a person really works in a role (`सचिव के रूप में काम किया`).

### hi-14. सबसे … में से एक – strength: medium
"One of the most".
Before: जयपुर भारत के सबसे खूबसूरत शहरों में से एक है, जहाँ का हवा महल 1799 में बना।
After: जयपुर खूबसूरत शहर है। यहाँ का हवा महल 1799 में बना।
Legitimate when: a ranking or count backs it.

### hi-15. Genitive pile-up – strength: medium
Before: कंपनी के कर्मचारियों के प्रशिक्षण के कार्यक्रम के लाभों की जानकारी यहाँ है।
After: कंपनी के प्रशिक्षण कार्यक्रम से कर्मचारियों को क्या लाभ होता है, यह जानकारी यहाँ है।
Legitimate when: legal titles and names of posts. Two genitives in a row are normal.

### hi-16. जो कि / जो … दर्शाता है tail – strength: medium
An English "which…" clause hung on a finished sentence.
Before: बैंक ने नया ऐप निकाला है, जो कि ग्राहकों के प्रति उसकी प्रतिबद्धता को दर्शाता है।
After: बैंक ने नया ऐप निकाला है।
Legitimate when: the clause carries a fact; then use `जो` or a new sentence.

### hi-38. का चयन करें / का उपयोग करें – strength: medium
A noun plus `करना` where Hindi has a verb: `चुनना`, `देखना`, `जाँचना`, `बनाना`, `बताना`, `ख़रीदना`.
Before: भाषा का चयन करें, राशि का सत्यापन करें और फिर भुगतान करने के लिए बटन का उपयोग करें।
After: भाषा चुनें, राशि जाँचें और फिर बटन दबाकर भुगतान करें।
Legitimate when: the compound is the ordinary word (`काम करना`, `मदद करना`, `भुगतान करना`) or a product's fixed label. In a manual use the label the screen shows.

### hi-39. करने की अनुमति देता है / करने में मदद करता है – strength: medium
"Allows you to", "helps you to". The thing becomes a benefactor; Hindi says what one can do with it.
Before: यह फ़िल्टर आपको तस्वीरें तारीख के हिसाब से छाँटने की अनुमति देता है।
After: इस फ़िल्टर से तस्वीरें तारीख के हिसाब से छाँट सकते हैं।
Legitimate when: someone really gives permission or lends a hand. If the text says only that a thing helps, do not turn that into a promise that it works.

### hi-40. जो इसे … बनाता है – strength: medium
"Which makes it ideal".
Before: थैला सिर्फ़ 400 ग्राम का है, जो इसे यात्रा के लिए आदर्श बनाता है।
After: थैला सिर्फ़ 400 ग्राम का है, इसलिए यात्रा के लिए बहुत अच्छा है।
Legitimate when: a cause really changes something (`नमक इसे खारा बनाता है`), once.

### hi-41. जब बात … की आती है – strength: strong
"When it comes to". Name the subject and go on.
Before: जब बात सरदियों के कपड़ों की आती है, तो ऊन सूती कपड़े से गरम रहता है।
After: सरदियों में ऊन सूती कपड़े से गरम रहता है।
Legitimate when: `बात … की आई तो` in a story, about a moment when the topic came up.

### hi-42. की आवश्यकता होती है – strength: weak-alone
"Requires". Everyday Hindi has `चाहिए`, `पड़ना`, `लगना`.
Before: इस पौधे को रोज़ पानी की आवश्यकता होती है और गमला बदलने की आवश्यकता नहीं होती है।
After: इस पौधे को रोज़ पानी चाहिए और गमला बदलना नहीं पड़ता।
Legitimate when: official and technical requirements. `आवश्यकता नहीं` (no need) is not `नहीं करना चाहिए` (must not).

### hi-43. किया जा सकता है in every sentence – strength: weak-alone
"Can be done", with nobody to do it.
Before: फ़ॉर्म ऑनलाइन भरा जा सकता है। शुल्क नकद दिया जा सकता है। रसीद बाद में ली जा सकती है।
After: फ़ॉर्म ऑनलाइन भर सकते हैं। शुल्क नकद दे सकते हैं और रसीद बाद में ले सकते हैं।
Legitimate when: rules and general statements; the form is good Hindi in ones and twos. Keep the `सकना`: it is part of the claim.

### hi-44. रूप से adverbs – strength: medium when dense
`आसान रूप से`, `स्वचालित रूप से`, `प्रभावी रूप से` copy English "-ly".
Before: ऐप स्वचालित रूप से सिंक होता है और नियमित रूप से रिपोर्ट भेजता है।
After: ऐप अपने आप सिंक होता है और नियमित रिपोर्ट भेजता है।
Legitimate when: `मुख्य रूप से`, `विशेष रूप से`, and terms (`कानूनी रूप से मान्य`). Do not drop an adverb that limits the claim.

### hi-45. Long-winded links – strength: medium
`इस तथ्य के कारण कि`, `करने के उद्देश्य से`, `के मामले में`, `करने की प्रक्रिया में है`.
Before: इस तथ्य के कारण कि पंप खराब था, सोमवार को पानी नहीं आया।
After: पंप खराब था, इसलिए सोमवार को पानी नहीं आया।
Legitimate when: legal wording; `के मामले में` about a court case or a police case.

### hi-46. से लेकर … तक – strength: weak-alone
A range with no scale between the ends.
Before: मेले में मिट्टी के बरतनों से लेकर आधुनिक साइकिलों तक सब कुछ है।
After: मेले में मिट्टी के बरतन, आधुनिक साइकिलें और दूसरी चीज़ें हैं।
Legitimate when: there is a real scale or route (`सुबह से लेकर शाम तक`). People use it often: act on a second one in the same passage.

### hi-47. Stacked hedges – strength: medium
Before: संभवतः ऐसा हो सकता है कि शायद पानी छत से टपक रहा हो।
After: शायद पानी छत से टपक रहा है।
Legitimate when: each hedge qualifies a different thing. Leave one of the same strength: with none the guess becomes a fact.

### C. Register and voice

### hi-17. Sanskritised diction for a general reader – strength: strong
Before: उपयोगकर्ता अपनी समस्या के समाधान हेतु ग्राहक सेवा से संपर्क स्थापित कर सकते हैं।
After: कोई दिक्कत हो तो ग्राहक सेवा से संपर्क कर सकते हैं।
Legitimate when: government, legal, academic, devotional and literary text, and authors who write that way throughout.

### hi-18. Decorative Hinglish – strength: medium
English nouns and adjectives where everyday Hindi has a word, inside otherwise formal text.
Before: यह योजना किसानों के लिए बहुत बेनिफ़िशियल है और उनकी लाइफ़ को इम्प्रूव करेगी।
After: यह योजना किसानों के लिए बहुत फ़ायदेमंद है और उनकी ज़िंदगी बेहतर करेगी।
Legitimate when: casual posts, tech and office talk. Never translate `मीटिंग`, `ऑनलाइन`, `रिचार्ज`.

### hi-19. Drift between तू, तुम and आप – strength: strong
`करो` goes with तुम, `करें` and `कीजिए` with आप. Mixing levels in one text comes from English "you".
Before: पहले फ़ॉर्म भरें, फिर फ़ोटो लगाओ और जमा कर दीजिए।
After: पहले फ़ॉर्म भरें, फिर फ़ोटो लगाएँ और जमा कर दें।
Legitimate when: dialogue. `करें` beside `कीजिए` is only a matter of style.

### hi-20. कृपया on every instruction – strength: medium
`करें` is polite already.
Before: कृपया अपना नंबर डालें। कृपया ओटीपी दर्ज करें। कृपया प्रतीक्षा करें।
After: अपना नंबर डालें, ओटीपी दर्ज करें और इंतज़ार करें।
Legitimate when: a real request, public notices.

### hi-48. Jump in register – strength: medium
One passage suddenly speaks another Hindi, usually where generated text was pasted into someone's own. It runs both ways: officialese in a chatty post, slang in a formal letter.
Before: गेट फिर अटक गया यार। उक्त उपकरण हेतु साप्ताहिक स्नेहन की आवश्यकता है।
After: गेट फिर अटक गया यार। इसमें हर हफ़्ते तेल डालना पड़ेगा।
Legitimate when: quotations, official clauses, comic effect. Bring the odd passage towards the author, not the reverse.

### hi-49. One thing, three names – strength: medium
`ऐप`, `मंच`, `समाधान`, `उपकरण` for the same thing. Hindi accepts the same noun again and again, or leaves it out.
Before: ऐप रात में सिंक होता है। यह मंच फिर रिपोर्ट भेजता है। यदि समाधान विफल हो, तो सूचना मिलती है।
After: ऐप रात में सिंक होता है और फिर रिपोर्ट भेजता है। ऐप में गड़बड़ हो, तो सूचना मिलती है।
Legitimate when: the names mean different things. In technical text, check before merging.

### hi-50. Figures piled up – strength: medium
A metaphor in every sentence, or two in one: `सागर`, `उड़ान`, `दीपक`, `पंख`, `नींव`. Flowery filler reads as a school speech.
Before: शिक्षा वह दीपक है जो सपनों को पंख देता है। स्कूल में 40 बच्चे पढ़ते हैं।
After: स्कूल में 40 बच्चे पढ़ते हैं।
Legitimate when: poetry, tributes, devotional and stage speech, an image the author returns to.

### hi-51. Bolted-on personality – strength: strong
`अरे भाई`, `यार`, `मज़ेदार बात पता है?` in a text that is otherwise neutral, often added by an editor. Invented experience is the worst form.
Before: अरे यार, यह एपीआई JSON लौटाता है। कमाल है न?
After: यह एपीआई JSON लौटाता है।
Legitimate when: it is the author's own voice, visible elsewhere in the text.

### D. Rhythm, residue, formatting

### hi-21. Connector at every start – strength: medium
`इसके अलावा`, `साथ ही`, `इसके अतिरिक्त`, `इस प्रकार`.
Before: कमरा बड़ा है। इसके अलावा, इसमें बालकनी है। साथ ही, किराया कम है।
After: कमरा बड़ा है, बालकनी है और किराया भी कम है।
Legitimate when: it marks a real addition or sequence, not each sentence.

### hi-22. Synonym triads – strength: weak-alone
Before: हमारी सेवा तेज़, त्वरित और शीघ्र है।
After: हमारी सेवा तेज़ है।
Legitimate when: three different facts; native pairs such as `रीति-रिवाज`, `साफ़-सुथरा`, `धीरे-धीरे` are not padding.
Also, three items in sentence after sentence because three sounds complete. Test each for its own meaning and merge those that overlap; never cut a real third item. Before: कोर्स व्यावहारिक, उपयोगी और काम आने वाला है।
After: कोर्स व्यावहारिक है और काम आता है।

### hi-23. Chatbot residue – strength: strong
`ज़रूर!`, `बहुत अच्छा सवाल है!`, `आशा है कि यह जानकारी उपयोगी होगी`, `बेझिझक पूछें`, `यहाँ … पर एक लेख प्रस्तुत है`, unfilled slots such as `[आपका नाम]`, raw `**` in a message that does not render it.
Before: ज़रूर! ट्रेन सुबह 6:10 पर छूटती है। आशा है कि यह जानकारी आपके लिए उपयोगी होगी।
After: ट्रेन सुबह 6:10 पर छूटती है।
Legitimate when: live support chat. `धन्यवाद`, `सादर` and a greeting in a real letter are manners, not residue.

### hi-24. Label bullets – strength: medium
Before: **किफ़ायती:** दाम कम है। **टिकाऊ:** पाँच साल चलता है।
After: दाम कम है और पाँच साल चलता है।
Legitimate when: specifications and reference pages. Bullets that all end in `है` are fine.

### hi-52. Staged reveal – strength: strong
`नतीजा?`, `वजह?`, `सबसे अच्छी बात?`: a line that only announces the next one.
Before: लाइसेंस मुफ़्त है। दिक्कत? इसे हर साल खुद नया करना पड़ता है।
After: लाइसेंस मुफ़्त है, पर इसे हर साल खुद नया करना पड़ता है।
Legitimate when: speech, comedy, or a question the piece takes time to answer.

### hi-53. Question as a bridge – strength: medium
`तो इसका क्या मतलब है?`, `यह क्यों ज़रूरी है?`, answered in the next sentence.
Before: तो किराएदारों के लिए इसका क्या मतलब है? किराया अब 5 तारीख को देना होगा।
After: किराएदारों को किराया अब 5 तारीख को देना होगा।
Legitimate when: FAQs, interviews, teaching. `सवाल यह है कि …` in opinion pieces is native. Leave an open question open.

### hi-54. Quotable closer – strength: strong
A maxim that repeats the paragraph in grander terms. Delete it; a rewritten maxim is still a maxim.
Before: कूड़ेदान दरवाज़े के पास रखे तो कचरा आधा रह गया। छोटे कदम, बड़ा बदलाव।
After: कूड़ेदान दरवाज़े के पास रखे तो कचरा आधा रह गया।
Legitimate when: the line carries new information, or a columnist habitually ends this way.
Also, the stated moral. Before: आखिरी बस छूट गई और मैं पैदल घर आया। इससे हमें सीख मिलती है कि समय का ध्यान रखना चाहिए।
After: आखिरी बस छूट गई और मैं पैदल घर आया। (Children's stories and advice may keep theirs.)

### hi-55. Staccato drama – strength: strong
A run of fragments or denials: `न X, न Y। बस Z।`
Before: न कोई सूचना। न कोई ईमेल। बस एक बंद खाता।
After: बिना किसी सूचना या ईमेल के खाता बंद कर दिया गया।
Legitimate when: one fragment lands a point; chat, complaints, fiction. `न … न …` inside one sentence is ordinary grammar.

### hi-56. Treadmill – strength: medium
One idea restated in fresh words. Ask what each sentence adds.
Before: बैकअप ज़रूरी है। डेटा खोना दुखद होता है। कॉपी न हो तो आपका काम खतरे में है।
After: बैकअप न हो तो सारा काम खो सकता है।
Legitimate when: teaching and speeches repeat on purpose.

### hi-57. Interchangeable paragraphs – strength: medium
Meaning, benefits, drawbacks, conclusion, all of one length, as in a school essay (`परिचय`, `लाभ`, `हानि`, `उपसंहार`). If two body paragraphs can swap places unnoticed, there is a list here, not an argument.
Before: साइकिल चलाना सेहत के लिए अच्छा है। साइकिल सस्ती पड़ती है। साइकिल खड़ी करना आसान है।
After: साइकिल सस्ती पड़ती है और उसे खड़ी करना आसान है। सेहत के लिए भी अच्छी है।
Legitimate when: exam essays, reference pages, listings. If links between points are missing, report it; don't invent an `इसलिए`.

### hi-58. Engagement ending – strength: medium
`आपकी क्या राय है? कमेंट में ज़रूर बताएँ`, `पोस्ट को शेयर करना न भूलें`.
Before: इस तरह पैकिंग का समय 9 मिनट रह गया। आपको यह लेख कैसा लगा? कमेंट में ज़रूर बताएँ!
After: इस तरह पैकिंग का समय 9 मिनट रह गया।
Legitimate when: a call to action was requested, or the writer wants a specific answer. Then ask that question.

### hi-59. Knowledge-gap filler – strength: strong
`उपलब्ध जानकारी के अनुसार`, `मेरी जानकारी … तक की है`, or a guess covering a hole.
Before: हालाँकि विवरण सीमित हैं, माना जा सकता है कि वे कला-प्रेमी परिवार में पली-बढ़ीं। उन्होंने 2008 में स्टूडियो खोला।
After: उन्होंने 2008 में स्टूडियो खोला। (Tell the user that the guess about the family was cut.)
Legitimate when: a reporter or researcher states a real limit of the evidence.

### hi-60. Reference that does not hold up – strength: strong; report, don't repair
A study with no title, a source missing from the list, a quotation credited to a famous name with no origin.
Before: उपस्थिति 12% बढ़ी (शर्मा, 2021)। [सूची में शर्मा का नाम नहीं है।]
After: Unchanged, with a question to the user: which source is this?
Legitimate when: never your call. Don't delete or replace a reference on suspicion.

### hi-61. Answer buried under background – strength: medium
A reply praises or retells the question and decides in the last line.
Before: जैसा कि आप जानते हैं, हम जाँच का इंतज़ार कर रहे थे। जाँच सोमवार को हुई और वायरिंग ठीक निकली। इसलिए आप शुक्रवार को आ सकते हैं।
After: आप शुक्रवार को आ सकते हैं। सोमवार की जाँच में वायरिंग ठीक निकली।
Legitimate when: the reader is new to the matter, or bad news needs a sentence of context. Greetings and courtesy in a Hindi letter are not background.

### hi-62. Over-structured page – strength: medium
A heading for every two paragraphs, each with exactly three subheadings; bullets for connected reasoning; a title of the type `X: एक संपूर्ण गाइड`; emoji before headings; a first line that repeats its heading.
Before: "खुलने का समय", then: हमारे खुलने का समय इस प्रकार है। दुकान सुबह 9 बजे खुलती है।
After: "खुलने का समय", then: दुकान सुबह 9 बजे खुलती है।
Legitimate when: manuals, comparisons and pages people scan. Do not flatten a useful table.

### hi-63. Dash habit – strength: weak-alone
A dash in sentence after sentence where Hindi would use a comma, `यानी`, `क्योंकि` or a danda.
Before: कमरा – छोटा पर गरम – चार लोगों का है – परिवार के लिए अच्छा।
After: कमरा छोटा पर गरम है। इसमें चार लोग रह सकते हैं, इसलिए परिवार के लिए अच्छा है।
Legitimate when: a single aside, a list after a dash, dialogue, an author who likes dashes. Never aim for zero.

### hi-64. Bold scattered through prose – strength: weak-alone
Before: योजना में हर घर को **एक कूड़ेदान** और सोमवार को **मुफ़्त सेवा** मिलती है।
After: योजना में हर घर को एक कूड़ेदान और सोमवार को मुफ़्त सेवा मिलती है।
Legitimate when: defined terms, button names, warnings.

### hi-65. Comma after every opening connector – strength: weak-alone
`इसके अलावा,`, `हालाँकि,`, `इसलिए,`, `साथ ही,` follow the English comma. Hindi usually runs straight on.
Before: दुकान छोटी है। हालाँकि, सामान पूरा है। इसलिए, भीड़ रहती है।
After: दुकान छोटी है, हालाँकि सामान पूरा है। इसलिए भीड़ रहती है।
Legitimate when: a pause is wanted, or the house style puts it there. A comma after `हाँ`, `नहीं`, `जी` and a form of address is standard.

### hi-66. Routine caveat – strength: weak-alone
`परिणाम अलग-अलग हो सकते हैं`, `किसी विशेषज्ञ से सलाह ज़रूर लें`, attached where nothing needs it.
Before: मैंने शेड को नीला रंगा। परिणाम अलग-अलग हो सकते हैं।
After: मैंने शेड को नीला रंगा।
Legitimate when: health, safety, law or money, or it limits a claim. Then it is frozen. When unsure, keep it.

## Word and phrase list

Tier 1: usually cut or replace. Tier 2: act when several stand together or the register is wrong.

| Word or phrase | Replacement | Tier |
|---|---|---|
| क्षमता को अनलॉक करें | cut; say what it does | 1 |
| गेम-चेंजर | say what changed | 1 |
| निर्बाध अनुभव | बिना रुकावट, or cut | 1 |
| कार्रवाई योग्य अंतर्दृष्टि | काम की जानकारी | 1 |
| गहराई में उतरें / गोता लगाएँ | cut | 1 |
| एक नई ऊँचाई पर ले जाना | say the result | 1 |
| मील का पत्थर (figurative) | say what changed | 1 |
| अगले स्तर पर ले जाना | say the result | 1 |
| जब बात … की आती है | cut; name the subject | 1 |
| उँगलियों पर (आपकी) | फ़ोन पर, or say how | 1 |
| समझौता किए बिना | say what stays the same | 1 |
| अत्याधुनिक | नया, or the specification | 2 |
| क्रांतिकारी (figurative) | cut | 2 |
| निस्संदेह | cut | 2 |
| मज़बूत ("robust", of software) | भरोसेमंद, or the fact | 2 |
| विभिन्न / विविध | कई, अलग-अलग | 2 |
| महत्वपूर्ण | ज़रूरी, अहम, बड़ा | 2 |
| प्रदान करना | देना | 2 |
| उपयोग करना | इस्तेमाल करना | 2 |
| हेतु | के लिए | 2 |
| एवं / तथा | और | 2 |
| अतः / अतएव | इसलिए | 2 |
| के माध्यम से | से, के ज़रिए | 2 |
| के संदर्भ में | के बारे में | 2 |
| का चयन करना | चुनना | 2 |
| की आवश्यकता होना | चाहिए, पड़ना | 2 |
| सहायता प्रदान करना | मदद करना | 2 |
| प्रारंभ करना | शुरू करना | 2 |
| प्राप्त करना | पाना, लेना, मिलना | 2 |
| स्वचालित रूप से | अपने आप | 2 |
| प्रभावी रूप से | अच्छी तरह, or say how | 2 |
| अत्यंत / अत्यधिक | बहुत, or cut | 2 |
| वास्तव में / सही मायने में | cut unless there is a contrast | 2 |
| व्यापक / समग्र | पूरा, or list what is covered | 2 |
| परिदृश्य, पारिस्थितिकी तंत्र (figurative) | हालात, बाज़ार, क्षेत्र | 2 |
| सशक्त बनाना | say what people can now do | 2 |
| अभिनव / नवोन्मेषी | नया, or name the feature | 2 |
| मनमोहक / मंत्रमुग्ध कर देने वाला | give a detail, or cut | 2 |
| अद्वितीय / बेजोड़ | say what is unusual | 2 |
| यात्रा (of a career or project) | काम, सफ़र, or name it | 2 |
| तदनुसार / तत्पश्चात | इसी हिसाब से / इसके बाद | 2 |
| यदि | अगर | 2 |

Match inflected forms too. Literal and technical senses stay: a real `यात्रा`, the ecology term `पारिस्थितिकी तंत्र`, `मज़बूत पुल`. Left off on purpose: `बहुत`, `बेहद`, `काफ़ी`, `बात`, `चीज़`, `वाला`. Replacing plain words with stronger ones makes Hindi worse.

## Typography and orthography

- A sentence ends in a danda `।` (U+0964), no space before it. The official standard takes every English punctuation mark except the full stop. Some publications and much of the web do use the full stop: follow the text, fix a mix. An ASCII `|` typed for the danda is an error.
- `?` and `!` as in English. `॥` is for verse.
- The dash (निर्देशक चिह्न) and the hyphen (योजक चिह्न) are both standard Hindi marks. One dash is fine; one in every second sentence is the tell. The hyphen joins paired words: `माता-पिता`, `धीरे-धीरे`.
- Quotation marks “…”, with ‘…’ inside. Straight quotes are common online: require consistency only.
- Digits: 2026 is the norm, Devanagari २०२६ is also correct. One system per text.
- Indian grouping: `1,00,000` and `1,25,00,000`; `लाख` and `करोड़`, not `मिलियन`. `₹500` or `500 रुपये`, not both.
- Dates: `25 दिसंबर 2026`, no ordinal.
- Abbreviations keep a dot: `डॉ.`, `प्रो.`
- Nukta: the official standard drops it from borrowed words that are now Hindi (`कलम`, `दाग`), while many publishers keep `ज़` and `फ़`. Both are correct; keep the author's habit and do not mix `ज़रूरत` with `जरूरत`. The dot in `ड़` and `ढ़` is a different letter and always stays.
- Verb forms take the vowel: `गई`, `गए`, not `गयी`, `गये`. For adjectives (`नई/नयी`) usage varies: keep one form.
- A nasal before a consonant of its own group is written with the anusvara: `हिंदी`, `संबंध`. `हिन्दी` is an older, still common spelling: unify only inside one text and never in a name.
- Chandrabindu stays where the word has it: `हँसना`, `माँ`, `यहाँ`. After a vowel sign above the line a plain dot is written: `में`, `नहीं`.
- Postpositions stand apart from nouns (`राम ने`) and join pronouns (`उसने`, `मुझको`).
- Frequent slips: `कि` (that) for `की` (of), `मे` for `में`, `है` for `हैं`.
- Joiners U+200D and U+200C can be intentional in Devanagari. Do not strip them blindly.

## Register notes

- `आप` is the default for readers and customers, `तुम` for friends and youth brands, `तू` for intimacy, prayer or insult. Hold one, with matching verbs.
- Respect takes plural agreement: `प्रधानमंत्री आए हैं`, `मेरे पिताजी कहते हैं`. Never "correct" it to singular.
- First-person verbs show the speaker's gender (`करता हूँ` / `करती हूँ`). Keep the author's; ask if the text mixes them.
- Words of Urdu origin (`ज़िंदगी`, `मुश्किल`) and of Sanskrit origin (`जीवन`, `कठिन`) are both Hindi. Do not purge either.
- Official letters, tenders and court papers keep `तथा`, `एवं`, `हेतु`, `द्वारा` and the passive. Inflation and unsourced authority are still fair game there.
- News copy: `गौरतलब है कि`, `उल्लेखनीय है कि`, `के मुताबिक`, `वहीं` are trade formulas. Leave them unless they crowd.
- App screens and manuals: short `करें` forms, one term per thing, and the label exactly as the screen shows it.
- Social posts and messages: short lines, Hinglish and an emoji belong there. Look for stock endings and hashtag piles instead.
- Features of Bhojpuri, Awadhi, Haryanvi or Mumbai speech and Hinglish in Roman script are deliberate. Do not convert script unless asked.

## Frozen words

Losing or adding one of these changes the claim. The first three groups are counted by `freeze.py`.

- Negation: `नहीं`, `बिना`, `बगैर`
- Hedges: `शायद`, `संभवतः`, `लगभग`, `करीब`, `तकरीबन`, `संभव है`, `अक्सर`, `आमतौर पर`, `आम तौर पर`, `प्रायः`, `कभी-कभी`
- Limits and conditions: `केवल`, `सिर्फ़`, `कम से कम`, `अधिक से अधिक`, `अधिकतम`, `न्यूनतम`, `बशर्ते`, `जब तक`, `को छोड़कर`
- By eye: `सकता / सकती / सकते` (can, may), `न`, `मत` (also "vote, opinion"), `तक` (up to), `अगर / यदि`, `से ज़्यादा / से अधिक / से कम`, `मात्र`, `ही`, `चाहिए` against `होगा`

Removing a "not only" frame (hi-01, hi-02) lowers the limit count; that warning is expected.

## Do not over-correct

1. Do not vary sentence endings in `है`: verb-final order is grammar.
2. Do not replace every formal word with a colloquial one. Match the reader and the genre.
3. Do not translate settled English loans, and do not add new ones to sound modern.
4. Do not remove `ही`, `भी`, `तो`, `न` as filler.
5. Do not delete the dash or the hyphen in paired words.
6. Do not strip every `एक`, `आप` or passive: single uses are normal Hindi.
7. Do not add or remove nukta across a text whose author is consistent.
8. Do not turn respectful plurals into singulars.
9. Do not break the text into a string of three-word sentences, or bring removed dashes back as semicolons.
10. Do not add `यार`, `भाई`, idioms or slang to make a neutral text sound spoken.
