# Turkish (tr)

Norms checked against the official TDK spelling guide. Scan rules tested on about 72,000 words of human-written text.

## What is specific to this language

- In machine text the words are Turkish and the skeleton is English. Word swaps do not fix it; clause order and suffixes do.
- Modifiers belong **before** the noun (`-An`, `-DIk`, `-AcAk`). Machine text adds a second sentence ("Bu sistem...") instead.
- Two verbs joined by `ve` often hide a missing converb (`-Ip`, `-IncA`, `-ArAk`, `-ken`, `-DIkçA`).
- Emphasis sits right before the verb. Models use bold, `tam da` or "asıl önemli olan şey" instead.
- `-mAktAdIr` and `-DIr` are register markers, not a neutral present tense.
- Person and possession are already in the suffix, so `siz`, `bizim`, `kendi` are contrastive.
- Negation, ability and hedging also live in suffixes (`-mA`, `-Abil`, `-mIş`), where they are easy to lose. The scripts count whole words only: compare verb endings by eye.
- `-mIş` marks what the writer did not witness. It is meaning, not style: never add or remove it silently. In formal prose `-mIştIr` is a plain perfect and may become `-DI`.
- Suffixes on foreign words, abbreviations and numerals follow **pronunciation**: `cache'i`, `TDK'nin`, `2023'te`.
- i/ı and I/İ are different letters. Generic upper- and lowercasing corrupts words (`DENEYIM` for `DENEYİM`).

Suffix notation: capitals stand for the harmony set (`A` = a/e, `I` = ı/i/u/ü, `D` = d/t).

## Patterns: vocabulary

### V1. Importance without content  — strength: strong
`Önemli rol oynamak`, `kritik öneme sahip olmak`, `vazgeçilmez bir parçası`. Says that something matters, never how. Name the effect if the text gives it.
Before: Düzenli bakım, makinenin ömrü açısından kritik bir öneme sahiptir.
After: Makinenin ömrü büyük ölçüde düzenli bakıma bağlı.
Legitimate when: one measured use in academic or official prose, with the reason next to it; a past event with a named actor (`ilk golde önemli rol oynadı`).

### V2. Inflated adjectives  — strength: medium
`Eşsiz, benzersiz, kusursuz, yenilikçi, kapsamlı, son derece, devrim niteliğinde` pile up before nouns and could describe any product.
Before: Yenilikçi tasarımıyla eşsiz bir konfor sunan bu koltuk son derece dayanıklıdır.
After: Bu koltuk rahat ve çok dayanıklı.
Legitimate when: a single intensifier carries a real degree, or it is a registered slogan.

### V3. Stock metaphors  — strength: medium
`Yolculuk, kapı aralamak, yeni ufuklar, köprü kurmak, bir üst seviyeye taşımak`. Corporate imagery that hides the claim. The marketing set phrases are strong even once.
Before: Bu eğitim, kariyer yolculuğunuzda yeni ufuklara kapı aralıyor.
After: Bu eğitim, kariyerinizde yeni alanların yolunu açıyor.
Legitimate when: literary text, or an image the author built and uses once.
Also, a vague simile with `âdeta` or `sanki` where a detail should be. Before: Kış bahçesi âdeta bir huzur vahası. After: Kış bahçesi çok sakin.
Also, a sweeping range with no scale between its ends. Before: Ahşap oyuncaktan bakır tepsiye uzanan geniş bir yelpazede ürün satıyoruz. After: Ahşap oyuncak ve bakır tepsi gibi ürünler satıyoruz. A real scale stays (`5'ten 40'a kadar kişi`).

### V4. “In today's world” opener  — strength: strong
`Günümüzün hızla değişen dünyasında`, `dijitalleşen çağımızda`. Scenery before the subject.
Before: Dijitalleşmenin hız kazandığı günümüz dünyasında küçük esnafın da internet sitesine ihtiyacı var.
After: Küçük esnafın da internet sitesine ihtiyacı var.
Legitimate when: plain `günümüzde` contrasts the present with a past period in the text.
Also, *whether you're a beginner or a pro* and `Hayal edin:`. Before: İster yeni başlayan ister deneyimli olun, çileğin düşmanı salyangozdur. After: Çileğin düşmanı salyangozdur.

### V5. Word-for-word English idioms  — strength: strong
`Aynı sayfada olmak, masaya değer getirmek, derinlemesine dalmak, oyun değiştirici`, and `günün sonunda` for “ultimately”. Readers hear the English or office slang.
Before: Günün sonunda hepimiz aynı sayfadayız.
After: Sonuçta hepimiz aynı fikirdeyiz.
Legitimate when: deliberate office slang or irony; `günün sonunda` as the literal end of a day.

### V6. Bureaucratic pointers  — strength: medium
`Bu bağlamda, bu doğrultuda, söz konusu, ilgili, mevcut, -mIş olup`. They imitate a link between sentences without adding one.
Before: Söz konusu fatura 12 Mart'ta kesilmiş olup bu bağlamda ödeme beklenmektedir.
After: Fatura 12 Mart'ta kesildi, ödeme bekleniyor.
Legitimate when: legal, official or academic text where `söz konusu` points to a named document.

### V7. All-purpose verbs  — strength: medium
`Sağlamak, sunmak, gerçekleştirmek, olanak tanımak` replace the real verb.
Before: Uygulama, randevularınızı yönetmenize olanak tanır ve hatırlatma gönderimi sağlar.
After: Uygulamayla randevularınızı yönetirsiniz, hatırlatmaları da uygulama gönderir.
Legitimate when: fixed pairs such as `hizmet sunmak`, `fayda sağlamak`, `katkı sağlamak`.

### V8. “Proof of” and “reflection of”  — strength: medium
`X'in en büyük kanıtıdır, göstergesidir, nişanesidir, bağlılığımızın yansımasıdır` (*a testament to*). An ordinary fact is made to stand for something larger.
Before: Kapıda her sabah oluşan kuyruk, ekmeğimizin lezzetinin en büyük kanıtıdır.
After: Ekmeğimiz sevildiği için kapıda her sabah kuyruk oluyor.
Legitimate when: the evidence itself is the subject (`parmak izi, orada bulunduğunun kanıtıdır`).

### V9. Empty emphasis  — strength: weak-alone
`Tam anlamıyla, gerçek anlamda, gerçekten de, kesinlikle, esasen, bir bakıma, âdeta`. Turkish stresses by position; these copy *truly, essentially, literally*. Delete the word and reread.
Before: Yeni fırın gerçek anlamda sessiz, gerçekten de geceleri bile kesinlikle duyulmuyor.
After: Yeni fırın sessiz, geceleri bile duyulmuyor.
Legitimate when: the word marks a contrast or a degree (`kesinlikle yasaktır`), or belongs to the author's speech.

### V10. Corporate abstraction  — strength: medium
`Bütüncül yaklaşım, sinerji, ekosistem, uçtan uca çözüm, değer yaratmak, süreç optimizasyonu, proaktif`. The sentence sounds managed and names no action.
Before: Bütüncül bir yaklaşımla kargo süreçlerinde optimizasyon sağladık, paketleme artık bir gün sürüyor.
After: Kargo sürecini düzenledik, paketleme artık bir gün sürüyor.
Legitimate when: it is a term of the field (`katma değer vergisi`, a biologist's `ekosistem`). If there is no action underneath, ask the author.

### V11. Rotating names for one thing  — strength: medium
`Uygulama`, then `platform`, then `çözüm`. The reader counts three things. Turkish drops a known subject, so the second name is often not needed at all.
Before: Uygulama geceleri yedek alır. Platform sabah rapor gönderir. Çözüm hata bulursa sizi uyarır.
After: Uygulama geceleri yedek alır, sabah rapor gönderir, hata bulursa sizi uyarır.
Legitimate when: the names mean different things (`Türkiye`, `Ankara` for the government). In technical text check before merging.

### V12. Brochure verbs for “there is”  — strength: medium
`Ev sahipliği yapmak, kalbinde yer almak, göze çarpmak, öne çıkmak`. Travel and property copy that avoids `var`.
Before: İlçe, on iki tarihî değirmene ev sahipliği yapıyor.
After: İlçede on iki tarihî değirmen var.
Legitimate when: a place really hosts an event (`olimpiyatlara ev sahipliği yaptı`).

### V14. Hedge on top of a hedge  — strength: medium
`Potansiyel olarak artırabilir`, `-Abilme ihtimali bulunmaktadır`, `söylenebilir ki`. One suffix is enough. Leave one hedge of the same strength, never none.
Before: Nem, potansiyel olarak boyanın kabarmasına yol açabilme ihtimali taşımaktadır.
After: Nem, boyanın kabarmasına yol açabilir.
Legitimate when: each hedge covers a different part of the claim; medical, legal and scientific caution stays.

### V16. Insider framing  — strength: strong
`Kimsenin size söylemediği`, `çoğu kişinin gözden kaçırdığı`. Claims secret knowledge before something well known.
Before: Çoğu kişinin gözden kaçırdığı nokta şu: Ekşi maya soğuk mutfakta yavaş kabarır.
After: Ekşi maya soğuk mutfakta yavaş kabarır.
Legitimate when: the text shows that others did miss it.

### V17. Verb that does not go with its noun  — strength: medium
Each word is right and nobody says them together: a pairing carried over from English, or a dictionary sense that does not fit (`müşteriyi kapatmak` for closing a sale). Ask what somebody who does this work would say.
Before: Hamuru yirmi dakika oturttuk, sonra çayı pişirdik.
After: Hamuru yirmi dakika dinlendirdik, sonra çayı demledik.
Legitimate when: the pairing is only fresh, or it is a set term (`dava açmak, hesap kesmek`). Fix the wrong pairing and leave the rest of the sentence.

## Patterns: syntax and calques

### S1. Description after the noun, relative `ki`  — strength: strong
The description trails in a `ki` clause or in a second sentence that repeats the noun. Turkish puts it in front with a participle.
Before: Bir depo kiraladık ki bu depo limana on dakika uzaklıkta.
After: Limana on dakika uzaklıkta bir depo kiraladık.
Legitimate when: `öyle ... ki`, `demek ki`, `belli ki`, `ne var ki`, spoken `diyorum ki`; or the second sentence adds a separate fact.

### S2. `ve` between verbs  — strength: medium
English *and* chains. A converb is usually shorter and more native.
Before: Kargoyu teslim aldık ve kontrol ettik ve rafa yerleştirdik.
After: Kargoyu teslim alıp kontrol ettik, sonra rafa yerleştirdik.
Legitimate when: the actions are parallel, the subjects differ, or the scope of a negative would blur (`okuyup onaylamadı`: did they read it?).

### S3. `-mAktAdIr` as the default present  — strength: medium
Official present tense in blog, shop or product copy. Strong there if it ends most sentences.
Before: Mağazamız hafta içi 09.00'da açılmakta, cumartesi günleri de hizmet vermektedir.
After: Mağazamız hafta içi 09.00'da açılıyor, cumartesi günleri de hizmet veriyor.
Legitimate when: academic, legal, official prose: published academic Turkish uses it in most paragraphs. Break up long runs only, and do not raise the share when you edit such a text. `Görülmektedir` and `düşünülmektedir` also carry distance, so keep the hedge (`görülüyor`, `düşünülüyor`).

### S4. `-DIr` on every nominal sentence  — strength: medium
Treated as “is”, it turns casual text into a textbook. In joined predicates the suffix goes on the last one only.
Before: Köy küçüktür. Yolu bozuktur. Manzarası güzeldir.
After: Köy küçük, yolu bozuk, manzarası güzel.
Legitimate when: definitions, specifications, contracts, academic claims, and guesses (`şimdi evdedir`).

### S5. Nominalisation chain  — strength: medium
The action becomes a noun, then an empty verb carries the tense: `yapılmasının sağlanması gerekmektedir`.
Before: Başvuruların değerlendirilmesinin tamamlanmasının ardından sonuçların duyurulması gerçekleştirilecektir.
After: Başvuruların değerlendirilmesi tamamlandıktan sonra sonuçlar duyurulacak.
Legitimate when: statute or contract wording where the noun is a defined term; `-mAsInI sağlamak` when somebody really makes another person act (`çocuğun uyumasını sağladı`).
Also, a purpose stated as a noun. Before: Bu hattın temel amacı bekleme süresinin kısaltılmasıdır. After: Bu hattın amacı beklemeyi kısaltmak.
Also, `-mAsI gerekmektedir` where `-mAlI` is enough. Before: Formun cuma gününe kadar teslim edilmesi gerekmektedir. After: Form cuma gününe kadar teslim edilmeli.

### S6. `sahip olmak` for “have”  — strength: medium
Turkish uses `var`, `-lI` or a genitive.
Before: Otelimiz 40 odaya ve geniş bir bahçeye sahiptir.
After: Otelimizin 40 odası ve geniş bir bahçesi var.
Legitimate when: ownership, rights, shares (`hisselerin yarısına sahip`), abstract qualities in formal prose.

### S7. Passive with your own team as agent  — strength: medium
`Ekibimiz tarafından`, `tarafımızca` when the writer is the doer.
Before: Siparişiniz ekibimiz tarafından hazırlanmıştır.
After: Siparişinizi ekibimiz hazırladı.
Legitimate when: the object is the topic (`Köprü, Mimar Sinan tarafından yapıldı`), methods sections, official notices. If the doer is unknown, keep the passive: never invent an agent.
Also, instructions in the passive. Before: Filtre çıkarılmalı ve ılık suyla yıkanmalıdır. After: Filtreyi çıkarıp ılık suyla yıkayın.

### S8. `bir şekilde` adverbs  — strength: medium
A copy of *-ly*. Turkish adjectives work as adverbs on their own.
Before: Formu eksiksiz bir şekilde doldurun.
After: Formu eksiksiz doldurun.
Legitimate when: it means “somehow” (`bir şekilde hallettik`), or the bare adjective would attach to the wrong word.
Also, `olarak` in every phrase. Before: Ekip olarak stokları düzenli olarak kontrol ediyoruz. After: Stokları düzenli kontrol ediyoruz. Keep it for a real role (`hakem olarak`).

### S9. Doubled pronouns  — strength: medium
The suffix already says who. An explicit `siz`, `bizim`, `kendi` means “and not somebody else”.
Before: Siz hesabınıza giriş yaptığınızda sizin faturalarınız görünür.
After: Hesabınıza giriş yaptığınızda faturalarınız görünür.
Legitimate when: real contrast, or a dropped subject that could not be recovered.
Also the reverse, a dropped subject that could be either person. Before: Müdür ustayı aradı, cuma günü izinliymiş. After: Müdür ustayı aradı, usta cuma günü izinliymiş. If the text does not settle who is meant, ask.

### S11. Cleft with `şey`  — strength: medium
*What did it was...* Turkish moves the stressed item to the slot before the verb.
Before: Müşteriyi geri getiren şey hızlı cevaptı.
After: Müşteriyi hızlı cevap geri getirdi.
Legitimate when: the contrast is real, or the tone is conversational (`en sevdiğim şey`).

### S12. Bare noun stacks  — strength: medium
English piles nouns without marking how they relate. Beyond three bare nouns, add genitives or a participle.
Before: müşteri şikâyet takip sistemi kurulum kılavuzu
After: müşteri şikâyetlerini izleyen sistemin kurulum kılavuzu
Legitimate when: names of institutions, settled terms (`gelir vergisi beyannamesi`), table headers.

### S13. Case and postposition from English  — strength: medium
`Üzerinden`, `noktasında`, `adına` as universal links, or a locative where the verb wants another case (`WhatsApp'tan gönder`, not `WhatsApp'ta gönder`).
Before: Size telefon üzerinden ulaşacağız, fiyat noktasında yardımcı olacağız.
After: Size telefonla ulaşacağız, fiyat konusunda yardımcı olacağız.
Legitimate when: it names a real route or surface (`API üzerinden`, `masanın üzerinde`).

### S14. `Bu durum` / `Bu da` chains  — strength: weak-alone
Each sentence points back at the whole previous one (*which means*).
Before: Stok azaldı. Bu durum teslimatı geciktirdi. Bu da şikâyetleri artırdı.
After: Stok azalınca teslimat gecikti, gecikme de şikâyetleri artırdı.
Legitimate when: once in a paragraph. Merge only relations the source states.

### S15. Plural after a number or quantifier  — strength: strong
A grammar error copied from English agreement.
Before: Kampanyaya 250 müşteriler katıldı, birçok ürünler tükendi.
After: Kampanyaya 250 müşteri katıldı, birçok ürün tükendi.
Legitimate when: fixed names (`Yedi Cüceler`, `Beşevler`).

### S16. “X is a solution that...” definition  — strength: medium
`X, ... sağlayan kapsamlı bir çözümdür`. The real verb is buried in a participle and the head noun is empty.
Before: Defterim, esnafın veresiye takibini kolaylaştıran kapsamlı bir çözümdür.
After: Defterim, esnafın veresiye takibini kolaylaştırır.
Legitimate when: the head noun classifies the thing (`Redis bir veri tabanıdır`), usually once at first mention.

### S17. `-Abilirsiniz` on every line  — strength: medium
Copies *you can*. In instructions and buttons Turkish prefers the imperative.
Before: Buradan sepetinizi görüntüleyebilir, ürün ekleyebilir ve siparişinizi tamamlayabilirsiniz.
After: Sepetinizi buradan görüntüleyin, ürün ekleyin, siparişinizi tamamlayın.
Legitimate when: a real option, permission or hedge. `Artırabilir` must never become `artırır`.

### S19. Finite question inside a sentence  — strength: medium
*See who opened it* with the English clause left whole. Turkish turns the embedded question into a noun clause with `-DIğI` or `-AcAğI`.
Before: Kim ödedi, kim ödemedi tek ekranda görün.
After: Kimin ödediğini, kimin ödemediğini tek ekranda görün.
Legitimate when: a direct question, relaxed speech, or a deliberately colloquial slogan.

### S20. Main verb first, content after `ki`  — strength: medium
`Görüyoruz ki`, `göstermektedir ki`, `düşünüyorum ki`: *it shows that...* in the English order.
Before: Anketler gösteriyor ki müşteriler akşam teslimatını tercih ediyor.
After: Anketler, müşterilerin akşam teslimatını tercih ettiğini gösteriyor.
Legitimate when: speech, or one deliberate pause in an argument; `diyor ki` before a quotation.

### S21. Interpretive tail  — strength: strong
`... önemini bir kez daha ortaya koymaktadır`, `... gözler önüne seriyor`, `-ArAk bağlılığını gösterdi`. The fact is finished and a verdict is glued on, like the English *highlighting...* clause.
Before: Belediye mayısta on sokağı yeniledi, bu da güvenli ulaşıma verdiği önemi gözler önüne seriyor.
After: Belediye mayısta on sokağı yeniledi.
Legitimate when: the tail holds a fact or a measured result. Then keep the fact.
Also, the closing line of an abstract (`literatüre önemli katkı sunmaktadır`, `gelecek çalışmalara ışık tutacaktır`). Before: Anket 212 öğretmenle yapılmıştır. Bulgular gelecek çalışmalar için sağlam bir temel oluşturmaktadır. After: Anket 212 öğretmenle yapılmıştır. If the text names the contribution, state that instead.

### S22. Stress in the wrong slot  — strength: medium
The adverb or the limiter stands where English puts it. In Turkish the word before the verb carries the stress, and `yalnızca` limits what follows it.
Before: Hızlıca bu arızayı giderdik.
After: Bu arızayı hızlıca giderdik.
Legitimate when: the author wants that stress. Read what the source stresses before moving anything: `raporu dün Ayşe yazdı` and `raporu Ayşe dün yazdı` answer different questions. A bare object stays next to its verb (`müşteriye teklif gönderdik`).

### S23. `Bir` as an English article  — strength: weak-alone
An article on every adjective, and inside set phrases that need none (`büyük önem taşımak, artış göstermek`).
Before: Yeni bir ekiple hızlı bir çalışma yaptık ve satışlar büyük bir artış gösterdi.
After: Yeni bir ekiple hızlı çalıştık, satışlar büyük artış gösterdi.
Legitimate when: one particular thing or event is meant (`derin bir iz bıraktı`). One `bir` is never a finding.

### S24. `-yor` for how a thing works  — strength: weak-alone
English simple present becomes `-yor` everywhere, and a description sounds like live commentary. Properties and rules usually take the aorist.
Before: Kombi su basıncı düşünce kendini kapatıyor, ekranda E4 kodunu gösterir.
After: Kombi su basıncı düşünce kendini kapatır, ekranda E4 kodunu gösterir.
Legitimate when: something is going on now, or a warm blog voice prefers `-yor`. The fault is mixing the two for one kind of fact.

## Patterns: rhythm and structure

### R1. “Sadece X değil, aynı zamanda Y”  — strength: strong
Also `olmakla kalmaz`, `X'in ötesinde`, and the split form (`Mesele fiyat değil. Mesele güven.`). It rejects something nobody claimed.
Before: Bu kurs size sadece dikiş öğretmekle kalmaz, aynı zamanda kendi markanızı kurmayı da gösterir.
After: Bu kursta hem dikişi hem de kendi markanızı kurmayı öğrenirsiniz.
Legitimate when: it corrects a belief the reader really holds.
Also, a countdown of denials. Before: Sorun kablo değildi. Priz de değildi. Sigorta atmıştı. After: Sorun kabloda ya da prizde değildi, sigorta atmıştı.

### R2. Self-answered question  — strength: medium
`Peki neden?`, `Sonuç mu?` followed at once by the answer.
Before: Peki bu neden önemli? Çünkü geç ödenen faturaya faiz işliyor.
After: Bu önemli, çünkü geç ödenen faturaya faiz işliyor.
Legitimate when: FAQ headings, or one question the reader would actually ask. Chatty blogs use it by habit.

### R3. Moral or summary closer  — strength: strong
`İşte doğru yatırımın gücü budur`, `Sonuç olarak`. Repeats the paragraph with more weight.
Before: Yeni fırınla günlük üretim 300 ekmekten 450'ye çıktı. İşte doğru yatırımın gücü tam olarak budur.
After: Yeni fırınla günlük üretim 300 ekmekten 450'ye çıktı.
Legitimate when: the conclusion of a long report or paper; a last line with a new fact or a next step.

### R4. Flat rhythm: same length, same start, same ending  — strength: weak-alone
Every sentence opens with the same subject and ends in the same suffix. Merge, drop the subject, let one stay short.
Before: Kafemiz 2019 yılında Kadıköy'de açılmıştır. Kafemiz kahvesini her gün kendisi kavurmaktadır. Kafemiz hafta sonları kahvaltı servisi sunmaktadır.
After: Kafemiz 2019'da Kadıköy'de açıldı. Kahvesini her gün kendisi kavuruyor, hafta sonları kahvaltı da veriyor.
Legitimate when: procedures, contracts, reference entries.
Also, a set of headings or list items that all end in `-Irız`. One is a voice, five in a row are a template: `Bisiklet onarımı`, `Yedek parça bizden` next to `Kapınıza getiririz`.

### R5. Forced triad  — strength: medium
A third item added for cadence, usually a synonym.
Before: Kurulumu hızlı, kolay ve zahmetsiz.
After: Kurulumu hızlı ve kolay.
Legitimate when: there are three distinct facts. Do not delete information to break a triad.

### R6. Connector at every turn  — strength: medium
`Ayrıca, bunun yanı sıra, öte yandan, dolayısıyla` open sentence after sentence. Often `da/de` is enough.
Before: Mağazada otopark bulunuyor. Bunun yanı sıra çocuk alanı var. Ayrıca girişte rampa da mevcut.
After: Mağazada otopark ve çocuk alanı, girişte de rampa var.
Legitimate when: the connector marks a real turn. Rotating synonyms for `ama` is the same tell.

### R7. Arguing with nobody  — strength: strong
`Yanlış anlaşılmasın`, `kimileri ... diyebilir`. Defends against an objection the text never met.
Before: Kimileri bunun fazla basit olduğunu düşünebilir. Ama listeyi akşamdan hazırlamak sabah telaşını azaltıyor.
After: Listeyi akşamdan hazırlamak sabah telaşını azaltıyor.
Legitimate when: a named opponent, an academic counter-argument, or a stance the author holds (keep it in one plain sentence).

### R8. Announcing colon or phrase  — strength: medium
`Gerçek şudur:`, `Belirtmek gerekir ki`. A drum roll before an ordinary sentence. Drop the announcement and state the point.
Before: Değişmeyen tek gerçek şudur: Kira her yıl artıyor.
After: Kira her yıl artıyor.
Legitimate when: a colon before a list, a quotation or an explanation.
Also, a count announced instead of the items. Before: Soba seçerken dikkat edilmesi gereken birkaç önemli nokta vardır. Başlıcaları baca çapı ve oda büyüklüğüdür. After: Soba seçerken en çok baca çapına ve oda büyüklüğüne dikkat edin.

### R9. Ready-made aphorism  — strength: strong
`X, Y'nin dilidir`, `işin özünde`. Sounds deep, commits to nothing.
Before: Güven, iyi ticaretin sessiz ortağıdır.
After: İyi ticaret güven ister.
Legitimate when: the author's own line in an essay, once; a real proverb.

### R10. Unsourced authority  — strength: medium
`Uzmanlar hemfikir`, `araştırmalar açıkça gösteriyor`. Tone it down but keep the attribution: deleting it turns the claim into the author's own. Tell the user the source is missing.
Before: Yapılan pek çok araştırma, düzenli yürüyüşün uykuyu iyileştirdiğini açıkça ortaya koymaktadır.
After: Pek çok araştırmaya göre düzenli yürüyüş uykuyu iyileştiriyor.
Legitimate when: a citation follows.

### R12. Slogan fragments  — strength: medium
Verbless pieces in a row, copied from English ad copy.
Before: Daha az evrak. Daha az kuyruk. Daha çok zaman.
After: Evrak ve kuyruk azalıyor, size daha çok zaman kalıyor.
Legitimate when: a brand voice uses them on purpose, or dialogue. `Olmadı.` and `Bitti.` are complete sentences, not fragments.
Also, a tail cut off from its verb. Before: Depoyu Gebze'ye taşıdık. Daha az kira ödemek için. After: Daha az kira ödemek için depoyu Gebze'ye taşıdık.

### R13. Stated moral  — strength: medium
`Buradan çıkarılacak ders`, `bu deneyim bana ... öğretti`. The story is told and then explained.
Before: Son vapuru kaçırıp eve yürüdüm. Bu olay bana tarifeye bakmanın önemini hatırlattı.
After: Son vapuru kaçırıp eve yürüdüm.
Legitimate when: advice, teaching, reports, where the conclusion is what the reader came for.

### R14. Problems balanced by a bright future  — strength: medium
`Tüm bu zorluklara rağmen`, `gelecekte daha da önem kazanacaktır`, `umut verici bir gelecek`. Vague trouble against vague success.
Before: Çarşı otopark sıkıntısı çekiyor. Tüm bu zorluklara rağmen gelecekte daha da büyük önem kazanacaktır.
After: Çarşı otopark sıkıntısı çekiyor.
Legitimate when: both sides are concrete, or the forecast gives a date and a basis. Keep every real limitation.

### R15. Telling the reader how to react  — strength: medium
`Bunu bir kez daha okuyun`, `üzerinde düşünmeye değer`, `bu ayrım önemli`. The text grades itself instead of giving the reason.
Before: Pompanın biri gece, öteki gündüz çalışıyor. Bu ayrım çok önemli.
After: Pompanın biri gece, öteki gündüz çalışıyor.
Legitimate when: the consequence follows. Then lead with the consequence.

### R16. Same idea again  — strength: medium
A paragraph restates one point in new words, or a heading and the line below it say the same thing with the words reordered (easy in Turkish). A larger form: sealed blocks of equal size that could change places unnoticed.
Before: Yedek almak önemlidir. Dosya kaybı can sıkıcıdır. Kopyası olmayan veri risk altındadır.
After: Yedeği olmayan dosyayı kaybedebilirsiniz.
Legitimate when: teaching texts, reference pages, a summary for readers who skip. If links between blocks are missing, report it: do not invent them.

## Patterns: register and voice

### G1. Assistant residue  — strength: strong
`Elbette!`, `Harika bir soru`, `İşte metniniz:`, `Umarım yardımcı olur`, knowledge-cutoff notes.
Before: Elbette! İşte ürün açıklamanız: Bu ceket pamukludur.
After: Bu ceket pamuklu.
Legitimate when: a real chat or support reply opens with a natural `Tabii`.
Also, praise for the question or a recap of it. Before: Çok yerinde bir soru! 2.000 TL üzeri siparişlerde kargo ücretsizdir. After: 2.000 TL üzeri siparişlerde kargo ücretsizdir. In a complaint reply one specific acknowledgement stays.

### G2. `sen` / `siz` drift  — strength: strong
English *you* does not decide it, so machine text mixes them. Check verb endings and possessives, not only pronouns. Keep the form that dominates.
Before: Hesabını oluştur, ardından ödeme bilgilerinizi girin.
After: Hesabınızı oluşturun, ardından ödeme bilgilerinizi girin.
Legitimate when: quoted speech, or `siz` addressed to several people in a `sen` text.

### G4. Translated UI and marketing formulas  — strength: medium
`X ile tanışın`, `Başlamaya hazır mısınız?`, `Mutlu cumalar`, `hiç olmadığı kadar kolay`.
Before: Yeni uygulamamızla tanışın! Başlamaya hazır mısınız?
After: Yeni uygulamamız yayında. Hemen deneyin.
Legitimate when: a registered slogan, or a fixed button label the text refers to.
Also, a benefit with the cost denied. Before: Fırın, kaliteden ödün vermeden iki kat fazla ekmek pişiriyor. After: Fırın iki kat fazla ekmek pişiriyor, ekmeğin kalitesi de aynı. It is a claim: keep it or ask how, never drop it.
Also, the version number after its noun. Before: Sürüm 3.2 ile gelen arama. After: 3.2 sürümüyle gelen arama. Product names keep their order (`Windows 11`).
Also, an entrance before the news. Before: Yeni şubemizi duyurmaktan büyük heyecan duyuyoruz! Şube 4 Mart'ta açılıyor. After: Yeni şubemiz 4 Mart'ta açılıyor.

### G5. Translated courtesy  — strength: strong
`Umarım bu e-posta sizi iyi bulur`, `çekinmeden iletişime geçin`, `yardımcı olmaktan mutluluk duyarız`.
Before: Umarım bu e-posta sizi iyi bulur. Sorularınız için bizimle iletişime geçmekten çekinmeyin.
After: Merhaba, sorunuz olursa bize yazabilirsiniz.
Legitimate when: native formulas such as `Saygılarımla`, `İyi çalışmalar`, `Kolay gelsin` always stay.

### G6. Text about the text  — strength: strong
`Bu yazıda ... ele alacağız`, `Gelin birlikte bakalım`. Start with the content.
Before: Bu yazıda balkonda domates yetiştirmeyi ele alacağız. Domates bol güneş ister.
After: Balkonda domates yetiştirmek için bol güneş gerekir.
Legitimate when: abstracts, long reports, changelogs, a note that changes how to read the data.
Also, a text about its own layout or making. Before: Aşağıdaki tabloda üç bisikletin fiyatı karşılaştırılmaktadır. After: Üç bisikletin fiyatı: ... Keep a note the reader needs (`işaretli fiyatlar doğrulanamadı`).

### G7. Forced translation of working terms  — strength: medium
Coined equivalents that practitioners never say. The reverse holds too: use the Turkish word people do say (`geliştirici`, `doğrulama`).
Before: Değişiklik için depoya bir çekme isteği açın.
After: Değişiklik için repoya bir pull request açın.
Legitimate when: the house glossary, a public-sector style or the source uses the Turkish term. For pairs such as `cache` / `önbellek`, pick one per text.
Also, a file name or an identifier made to act as an object or an owner. Before: Hatayı gidermek için `sepet.js:41`'i düzelttik. After: Hatayı `sepet.js:41`'de düzelttik.

### G8. The model's own knowledge gap  — strength: strong
`Bilgi kesim tarihim itibarıyla`, `erişebildiğim kaynaklarda`, `kamuya açık ayrıntılı bilgi bulunmamakla birlikte`, usually followed by a guess.
Before: Kamuya açık kaynaklarda ayrıntılı bilgi bulunmamakla birlikte, atölye muhtemelen 1990'larda kurulmuştur.
After: Atölye muhtemelen 1990'larda kuruldu. (Tell the user that the date is a guess with no source.)
Legitimate when: a researcher or a reporter states a real limit of the evidence.

### G9. Announced frankness  — strength: weak-alone
`Dürüst olmak gerekirse`, `açık konuşalım`, `itiraf edeyim`, `işin aslı şu`. If nothing is lost without it, it was a pose.
Before: Açık konuşalım: İlk parti mumlar yavaş satıldı.
After: İlk parti mumlar yavaş satıldı.
Legitimate when: a real disclosure follows (`itiraf edeyim, dükkân ablamın`), or the author talks like this.

### G11. Answer buried under the background  — strength: medium
A reply retells what the other side already knows and decides in the last line.
Before: Bildiğiniz gibi elektrik kontrolünü bekliyorduk. Kontrol pazartesi yapıldı, tesisat onaylandı. Dolayısıyla cuma günü taşınabilirsiniz.
After: Cuma günü taşınabilirsiniz. Elektrik kontrolü pazartesi yapıldı, tesisat onaylandı.
Legitimate when: the text stands alone, the reader is new to it, or bad news needs a sentence first. If you cannot see the conversation, change the order and delete nothing.

### G12. System language shown to a customer  — strength: medium
`İşleminiz başarıyla gerçekleştirilmiştir`, `kayıt oluşturuldu`, `silme işlemini gerçekleştirin`. Name the reader's object and the result.
Before: Adres güncelleme işleminiz başarıyla gerçekleştirilmiştir.
After: Adresiniz güncellendi.
Legitimate when: developer documentation, banking and official notices where `işlem` is the term.
Also, a label whose reference is missing: on a button `sonra, önce, orada` have no sentence before them. Before: Sonra izle. After: Daha sonra izle.

### G14. Invitation that fits any post  — strength: medium
`Siz ne düşünüyorsunuz? Yorumlarda buluşalım!`, a pile of hashtags.
Before: Paketleme süresini dokuz dakikaya böyle indirdik. Siz ne düşünüyorsunuz? Yorumlarda buluşalım!
After: Paketleme süresini dokuz dakikaya böyle indirdik.
Legitimate when: the writer wants an answer to one specific question, or always closes this way.

### G16. Jump in register  — strength: medium
One passage speaks in another voice, usually where generated text was pasted into someone's own.
Before: Kapı yine takıldı, kusura bakmayın. Söz konusu mekanizmanın haftalık periyotlarla yağlanması gerekmektedir.
After: Kapı yine takıldı, kusura bakmayın. Her hafta yağlamak gerekiyor.
Legitimate when: quotations, standard clauses, several authors, a personal foreword before formal chapters (edit each part in its own register). Bring the odd passage to the author's voice, not the reverse.

### G17. Leftovers from another template  — strength: strong (report, don't repair)
A fluent line that belongs to a different business (`randevu alın` on a flower shop page), an unfilled `[Ad Soyad]`, sample reviews under a real platform's name, a source missing from its own list.
Before: Buket için hemen randevu alın.
After: Unchanged, with a question to the user: should this say `sipariş verin`?
Legitimate when: the user confirms it. Never fill the slot yourself.
Also, a suffix on an empty slot: harmony depends on the name that is missing. If the template has to stay, move the slot to where it takes no suffix. Before: [Şube adı]'nda ücretsiz park yeri var. After: Ücretsiz park yeri olan şubemiz: [Şube adı].

## Patterns: formatting

### F1. Dash inside a sentence  — strength: strong
In Turkish the long dash opens a line of dialogue. Use a comma, brackets, a colon or a new sentence.
Before: Toplantıda tek konu vardı — bütçe.
After: Toplantıda tek konu vardı: bütçe.
Legitimate when: dialogue at line start, or an author's sample that uses it consistently. Do not turn every dash into a colon.

### F2. Bold-label bullets  — strength: medium
`**Hız:** ...` lists in place of two sentences.
Before: - **Teslimat:** Kargo iki günde gelir. / - **İade:** İade ücretsizdir.
After: Kargo iki günde gelir, iade ücretsiz.
Legitimate when: scannable content (specs, prices, steps, glossary). Never melt a long real list into one sentence held together by semicolons.
Also, a short e-mail built like a report. Before: **Gündem:** Bütçe / **Gün:** Salı / - Toplantı salı günü yapılacaktır. After: Salı günü bütçeyi konuşmak için toplanıyoruz.

### F3. Template headings and Title Case  — strength: medium
`X: Bilmeniz Gereken Her Şey`, `X: Kapsamlı Bir Rehber`, a capital on every word of a web heading.
Before: Evde Ekmek Yapımı: Bilmeniz Gereken Her Şey
After: Evde ekmek yapımı
Legitimate when: house style, titles of works, a search phrase the user marked (`X nedir?`). A new heading must not claim more than the body.

### F5. Exclamation marks and emoji  — strength: medium
Decoration on every line instead of news.
Before: Yeni şubemiz açıldı! 🎉 Hepinizi bekliyoruz! 🚀
After: Yeni şubemiz açıldı, hepinizi bekliyoruz!
Legitimate when: the brand's or person's own social media voice.

### F6. First sentence repeats the heading  — strength: medium
`Yedekleme` as a heading, then a sentence that says backup is important. The same goes for a small label that repeats the menu item above it.
Before: `Teslimat` / Teslimat, alışverişin en önemli adımıdır. Siparişler iki günde ulaşır.
After: `Teslimat` / Siparişler iki günde ulaşır.
Legitimate when: the sentence defines the term or gives the scope or result of the section.

### F7. Bold scattered through prose  — strength: medium
Phrases bolded in mid-sentence with no rule the reader can see. Among current model habits in Turkish this is one of the most frequent.
Before: Belediye **her haneye** bir kova ve pazartesileri **ücretsiz toplama** sağlıyor.
After: Belediye her haneye bir kova veriyor, pazartesileri de ücretsiz toplama yapıyor.
Legitimate when: interface labels, defined terms, the one warning that prevents a loss, a page's main call to action.

## Word and phrase list

Tier 1 = almost always a tell. Tier 2 = act on clusters only; educated writers use all of these. Phrases already quoted in a pattern above are not repeated.

| Word or phrase | Replacement | Tier |
|---|---|---|
| kritik/hayati öneme sahip olmak | name the effect; `çok önemli` | 1 |
| önemli/kilit/kritik rol oynamak | `etkiler`, `belirler` | 1 |
| vazgeçilmez/ayrılmaz bir parçası | `gerekli`, or cut | 1 |
| günümüzün hızla değişen dünyasında, dijitalleşen çağımızda | cut | 1 |
| yadsınamaz bir gerçek | `açık`, `ortada`, or cut | 1 |
| bir üst seviyeye taşımak, yeni bir boyut kazandırmak | name the improvement | 1 |
| potansiyelini açığa/ortaya çıkarmak | name the result | 1 |
| ihtiyaçlarınıza özel olarak tasarlanmış | `ihtiyacınıza uygun` | 1 |
| sorunsuz/kusursuz bir deneyim | say what works, or cut | 1 |
| belirtmek/vurgulamak gerekir ki, unutulmamalıdır ki | cut the run-up, keep the point | 2 |
| gözler önüne sermek | `göstermek` | 2 |
| önem arz etmek | `önemli` | 2 |
| bu bağlamda, bu doğrultuda, bu çerçevede | cut | 2 |
| söz konusu, bahsi geçen | `bu`, or the noun | 2 |
| bununla birlikte, öte yandan, bunun yanı sıra | `ama`, `da/de`, or cut | 2 |
| sonuç olarak, özetle, son tahlilde | cut | 2 |
| son derece, oldukça | cut, unless it carries a degree | 2 |
| eşsiz, benzersiz, muazzam, inanılmaz | concrete quality, or cut | 2 |
| kapsamlı, bütüncül, çok boyutlu | say what is covered | 2 |
| yenilikçi, devrim niteliğinde, çığır açan | say what is new | 2 |
| geniş bir yelpaze | `çeşitli`, `birçok` | 2 |
| dönüm noktası, kilometre taşı | keep if literal; else name the change | 2 |
| yolculuk (dönüşüm, müşteri ...) | `süreç`, or name it | 2 |
| âdeta, tam da, tam anlamıyla, gerçek anlamda | cut, or `gibi` | 2 |
| titizlikle, özenle | cut unless shown | 2 |
| gerçekleştirmek | `yapmak`, or the direct verb | 2 |
| sağlamak, sunmak, olanak tanımak | the direct verb, `vermek` | 2 |
| için tasarlanmıştır | `uygun`, or the plain verb | 2 |
| -e sahip olmak; yer almaktadır, bulunmaktadır | `var`, `-lI` | 2 |
| ... bir şekilde/biçimde | bare adjective, `-cA` | 2 |
| noktasında, adına (= for) | `konusunda`, `için` | 2 |
| tarafından | active, if the agent is stated | 2 |
| değer katmak, fark yaratmak | name the benefit | 2 |
| dikkat çekici bir şekilde, önemle belirtmek gerekir | cut | 1 |
| bir adım öne çıkmak, çıtayı yükseltmek | what is better, if the text says | 1 |
| deneyimin/konforun tadını çıkarın | cut, or the plain imperative | 1 |
| göz önünde bulundurulduğunda, dikkate alındığında | `-A göre`, `-IncA`, or cut | 2 |
| aksiyon almak; kazan-kazan; büyük resim | name the action; `iki tarafın da yararına`; `bütünü` | 2 |
| bütüncül, sinerji, ekosistem, paradigma | the plan, the people, the tools meant | 2 |
| zengin bir doku/mozaik, harman | name the parts | 2 |
| giderek önem kazanmak, her geçen gün artmak | the figure or period in the text, or `artıyor` | 2 |
| esasen, nihayetinde, bir bakıma | cut | 2 |
| temelde, özünde, asıl mesele | cut unless a rival issue is named | 2 |
| mükemmel, paha biçilmez, ideal çözüm | the quality in the text, or cut | 2 |
| göz ardı edilemez, inkâr edilemez | `açık`, or cut | 2 |
| mevcut, ilgili (before a noun) | cut, `bu`, or the noun alone | 2 |

## Frozen words

If one of these disappears or appears, check that the claim kept its strength.

- **Negation:** değil, yok, asla, hiç, hiçbir, olmayan, olmadan, olmaz; the verb suffixes `-mA-`, `-mAz`, `-mAdAn`, and `-sIz`.
- **Hedges:** belki, muhtemelen, genellikle, genelde, çoğunlukla, çoğu, bazı, yaklaşık, tahminen, kısmen, sanırım, galiba, olabilir, olası, büyük olasılıkla, çoğu zaman, görece, başlıca, yaygın, tipik, mümkün, görünüyor, iddiaya göre; the suffixes `-Abilir`, `-mIş`; attributions with `X'e göre`.
- **Limits and conditions:** en az, en fazla, en çok, en geç, en erken, ilk kez, sadece, yalnızca, hariç, dışında, sürece, şartıyla, koşuluyla, aksi takdirde, başına; the suffixes `-sA`, `-mAdIkçA`.

`Ancak` can mean “but” or “only”: in `ancak yarın gelir` it is a limit.

Small words fall out first when a sentence is tightened: `yaygın çözüm` is not `çözüm`, and `başlıca nedenler` is not a full list. A heading may not claim more than the body does.

## Typography and orthography

TDK (Türk Dil Kurumu) is the reference. Points marked **style** are common practice, not TDK rules: never report them as errors. For a doubtful word, check the TDK online dictionary, because spellings change between editions.

- **Quotation marks (TDK):** `“ ”`, inner quotes `‘ ’`. The final punctuation of a quoted sentence stays inside. A suffix after the closing quote takes **no** apostrophe: “Huzur”u okudum. Straight quotes are fine in plain text (style).
- **Dashes (TDK):** the long dash is for dialogue at line start. Asides take commas, or short hyphens attached to the aside: `Küçük bir ekip -üç kişi- kaldı`.
- **Ranges (TDK):** short hyphen, no spaces: `2024-2026`, `09.30-10.30`, `Ankara-İstanbul`. An en dash is a typesetting choice, not an error.
- **Comma (TDK):** none before or after `ve, veya, yahut`; none around repeated conjunctions (`hem ... hem`, `ne ... ne`); none after a conditional `-sA`, after the conjunction `da/de`, or after a single converb. A comma between listed converbs is right. One does follow `evet, hayır, peki, tamam`, and `bu, şu, o` used as a subject: `Bu, ilk kez oluyor.`
- **Comma before `ama/fakat`:** style. Often unnecessary in a short sentence, fine in a long one.
- **Colon (TDK):** a full sentence after it starts with a capital; listed words do not.
- **Semicolon (TDK):** separates groups that contain commas, and sentences whose parts contain commas. Only a string of semicolons between short clauses is a tell.
- **Numbers (TDK):** decimal comma, dot for thousands: `3,5`; `1.250.000`. If `1,200` is ambiguous, leave it and ask.
- **Percent (TDK):** the sign comes first, no space: `%25`, `%12,5`. In prose `yüzde 25` is also right. Never both.
- **Currency:** `250 TL` or `250 lira` in running text. The central bank places `₺` to the left with no space (`₺250`) and recommends the sign for tables and price tags; many shops write `250 ₺`. Follow the source and stay consistent. Currency names are lowercase (TDK): `dolar`, `avro`, `Türk lirası`.
- **Dates and times.** `29 Ekim 2025` or `29.10.2025`, day first, no comma. TDK writes time as `14.30`. `14:30` is everywhere in digital text: change it only in formal text and keep one form.
- **Slash and tilde (style).** Write `kullanıcı veya üye`, not `kullanıcı/üye/müşteri`, and `yaklaşık %40`, not `~%40`. Both signs are fine in forms and tables.
- **Ordinals (TDK):** `5.` or `5'inci`, never `5.'inci`.
- **Months and days (TDK):** capital only with a specific date: `3 Kasım'da`, `3 Kasım Pazartesi`, but `kasım ayında`, `pazartesi günleri`. Language names are always capitalised: `Türkçe`. `Doğu, Batı` are capitalised as cultures, not as directions; `il, ilçe` are lowercase (`İzmir ili`).
- **Titles:** in titles of works every word is capitalised except `ve, ile, ya, veya, yahut, ki, da/de, mı/mi` (TDK): `Suç ve Ceza`. Sentence case suits web headings (style).
- **Apostrophe, yes (TDK):** case, possessive and copula endings on personal and place names (`Ankara'da`), abbreviations (`TBMM'nin`), numerals (`1985'te`), specific dates (`17 Aralık'a kadar`).
- **Apostrophe, no (TDK):** derivational and plural suffixes on names (`İstanbullu`, `Türkçenin`, `Ahmetler`); suffixes on names of institutions and companies (`Ankara Üniversitesine`, but `AÜ'ye`). `Avrupa Birliği'ne` is a listed exception. Many newspapers and brands put an apostrophe on institution names too: follow house style.
- **Suffix harmony by sound:** `cache'i` (keş), `Google'da` (gugıl), `GitHub'da` (githab), `2023'te` (üç), `%40'ı` (kırk), `09.00'da` (dokuz), `1500'den` (yüz), `2000'li` (bin), `9'uncu` (dokuz). English terms: `Slack'te, Docker'da, JSON'ı, queue'yu, React'i, Chrome'u, WhatsApp'tan`. For words with two pronunciations (`SQL`, `API`) keep one choice.
- **`da/de` (TDK):** the conjunction is separate, never `ta/te`, no apostrophe: `Ali de geldi`. The locative is attached: `evde`, `Ali'de kaldı`.
- **`ki` (TDK):** the conjunction is separate (`demek ki`), except in `belki, çünkü, hâlbuki, mademki, meğerki, oysaki, sanki`. The suffix is attached: `yarınki`, `masadaki`.
- **Question particle (TDK):** separate, and it takes the personal ending: `gelecek misiniz?`
- **Together or apart:** `birçok, birkaç, hiçbir, herhangi bir, pek çok, bir şey, her şey, ya da, art arda, yanı sıra, fark etmek, terk etmek, yan yana, iç içe, her gün, her zaman, şu an, iş birliği, ön yargı, ön söz, veri tabanı`. `İşbirliği` and `veritabanı` are common in good prose and in official names: change them only if the text follows TDK. Verbs that lose or double a sound are one word: `kaydetmek, keşfetmek, reddetmek`.
- **Changed in 2023 (TDK):** `ünvan` (was `unvan`), `yeşil biber` (was `yeşilbiber`), `yakantop` (was `yakan top`). Many careful writers and legal texts keep the older forms: do not report either as an error, keep one per text.
- **Circumflex (TDK):** where it separates words (`hâlâ/hala`, `hâl/hal`, `âdet/adet`, `resmî/resmi`), after thin g and k (`kâğıt, dükkân, hikâye, mekân, imkân, zekâ, kâr`), and in dictionary spellings such as `dâhil`. Many good writers drop part of this. Follow the source; restore it where the bare form reads as another word (`hala`, `kar`).
- **i/ı, I/İ:** uppercase `i` is `İ`, lowercase `I` is `ı`. Check headings and buttons in capitals: `İLETİŞİM`, not `ILETIŞIM`. The script lowercases text the Turkish way, so it shows such errors as `ıletışım`, and it cannot see capitals used wrongly in a heading (`Ve`, `İle`): check those by eye.
- **ASCII Turkish** (`icin`, `degil`) is a keyboard habit. Restore the letters in edited prose, leave quoted chats alone.

## Register notes

- **Address.** `siz`: business, banking, health, public sector, most e-commerce. `sen`: young apps, games, social media, some brands. Never switch it on your own. The impersonal passive in rules (`sigara içilmez`) is a third, valid choice.
- **Names.** `Merhaba Ayşe Hanım` or `Sayın Ayşe Yılmaz`. `Hanım/Bey` follow the first name, not the surname. `Sevgili` for a stranger reads like a copy of *Dear*. If the gender is unknown, use `Sayın` + full name: do not guess `Bey/Hanım`.
- **`biz` / `ben` / passive.** Keep the source's choice. Do not add `biz` to a text without a stated speaker.

| Register | `-mAktAdIr` | `-DIr` | Inversion, particles | Structure |
|---|---|---|---|---|
| Legal, official | keep | keep | none | do not touch |
| Academic | keep, break long runs | keep | none | keep paragraphs |
| Technical, manuals | aorist (`ısıtır`) or `-yor`; one per kind of fact | definitions only | rare | keep lists and steps |
| News, analysis | rare, replace | claims only | sparse | keep attributions (`-DIğInI söyledi`) |
| Corporate, product | mostly replace | mostly drop | none, unless brand voice | keep scannable lists |
| Blog, essay, social | replace | drop | keep the author's, add none | free |
| Fiction | author's choice | author's choice | author's choice | do not touch |

- **Reading an author's sample.** Clause linking, the share of `-DI`, `-mIş` and `-yor`, particles and inversion belong to the writer and carry over to a new subject. Scenery, warmth and `sen` may belong to the sample's topic: check before you copy them.
- **When unsure, stay more formal.** A slightly stiff blog is a smaller failure than a chatty contract.
- **Variants.** This file covers the Turkish of Turkey. Do not normalise Cypriot Turkish dialogue. Azerbaijani is a separate language: do not edit it with these rules.

## Do not over-correct

- **Sentences opening with `Ama`, `Ancak`, `Çünkü`, `Ve`** are ordinary Turkish. Leave them.
- **Inversion (`devrik cümle`)** is native in speech, essays and fiction. Keep the author's; never add it to sound natural.
- **Semicolons, `öte yandan`, `söz konusu`, `-mAktAdIr`** are normal in academic and official prose. Only the pile-up is a finding.
- **Established loanwords** (`performans`, `strateji`, `e-posta`) are Turkish words in use, and so is older vocabulary (`mesele`, `lakin`, `zira`). No purism in either direction.
- **`bir`, `eğer`, `aslında`** are not errors. Cut one only when the sentence is better without it.
- **No invented links.** “Fiyatı güncelledik. Satışlar düştü.” states no cause: do not join the two with `-DIğI için`, `-IncA` or `çünkü`.
- **Converbs need one subject.** `Veriyi çekip sistem çöktü` says that the system fetched the data.
- **No over-embedding.** Moving every clause before the noun gives an unreadable chain. Stop at two nested clauses and start a new sentence.
- **No borrowed experience.** A new `-DIk` or `bizde` makes the writer a witness: `Turu ikinci güne koymak akıllıca` is advice, `Turu ikinci güne koyduk` is a claim nobody made.
- **No fake warmth.** Do not add `işte`, `hani`, `yani` or `aslında`, a sentence-final `ama`, or a self-correction (`daha doğrusu`) the author did not make. Delete each particle you added: if nothing is lost, it goes.
- **No new shell for an old formula.** `Sadece X değil` must not come back as `X'ten çok Y` or `X ile değil, Y ile`, nor a cut cliché as `aslında`, `doğrudan` or `ciddi ölçüde` in every sentence.
- **Connectives are not synonyms.** `Oysa` contradicts an expectation, `nitekim` confirms one, `ise` compares. Swapping them for variety changes the meaning, and a parade of `ancak, oysa, ne var ki` is as mechanical as three `ama`.
- **Leave long paragraphs in academic and official text.** Splitting them into short blocks makes the page look like a web post.
- **Keep the person.** Odd exact details, mixed feelings, asides, dated jokes, and the full force of a complaint are the author's.
