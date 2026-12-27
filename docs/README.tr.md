# humanizer-all: 33 dilde yapay zekâ metinlerini insanlaştıran skill

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · **Türkçe** · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all`, Claude Code ve Agent Skills yükleyebilen bütün ajanlar için açık kaynaklı bir AI
humanizer, yani yapay zekâ metni insanlaştırma skill'idir. Yapay zekâ elinden çıkmış gibi duran
metinleri 33 dilde, o dili ana dili olarak konuşan özenli birinin yazacağı hâle getirir ve hiçbir
bilgiyi değiştirmez. Geliştiren: [Index Pages](https://index-pages.com).

Her dil için ayrı bir humanizer kurmanız gerekmez, tek skill hepsine yeter. Her dilin kendi kalıp,
yazım ve üslup dosyası var. Bu dosyalar İngilizceden çevrilmedi, doğrudan o dil için yazıldı. Her
dilin tarama kuralları da ayrı: toplamda 2.600'den fazla kural.

humanizer-all bir düzenleme aracıdır. Metni, okuyanlar için daha anlaşılır ve daha doğal kılar.
“Yapay zekâ yüzdesi” vermez, metni dedektörlerden geçirmek için de yapılmadı: metne asla yazım
hatası, gizli karakter ya da uydurma ayrıntı eklemez.

## İçindekiler

- [Örnek](#örnek)
- [humanizer-all ne yapar?](#humanizer-all-ne-yapar)
- [Kurulum](#kurulum)
- [Kullanım](#kullanım)
- [Bağımlılık yok](#bağımlılık-yok)
- [Diller](#diller)
- [Nasıl çalışır?](#nasıl-çalışır)
- [Sorular](#sorular)
- [Testler](#testler)
- [Lisans](#lisans)

## Örnek

Önce:

> Günümüzün hızla değişen dijital dünyasında işe alıştırma yalnızca bir süreç değil, aynı zamanda
> bir yolculuktur. Yeni kontrol listemiz, ekiplerin iş akışlarını kolaylaştırmasında,
> hızlandırmasında ve bir üst seviyeye taşımasında önemli bir rol oynamaktadır. Belirtmek gerekir ki
> bu liste, kurulum süresini yaklaşık %40 kısaltabilir.

Sonra:

> Yeni işe alıştırma kontrol listesi kurulum süresini yaklaşık %40 kısaltabilir.

Rakam ve önündeki “yaklaşık” yerinde duruyor, gerisi ambalajdı. Tarayıcı her cümleye neden
dokunulduğunu gösterir:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang tr taslak.md
humanizer-all scan tr: 5 places to look at, 5 rules hit of 99, ~41 words

[strong] tr-r01  'not only X but also Y'  x1
    R1. State both facts with 'hem ... hem' or keep the one that matters. Fine when it corrects a belief the reader really holds.
    line 1: yalnızca bir süreç değil, aynı zamanda

[strong] tr-v01  importance without content  x1
    V1. Say what the effect is, if the text gives it. One use with the reason beside it is normal in academic or official prose. A past event with a named actor (golde önemli rol oynadı) is not matched.
    line 1: önemli bir rol oynamaktadır

[strong] tr-v04  'in today's fast-changing world' opener  x1
    V4. Cut the scenery and start with the subject.
    line 1: günümüzün hızla değişen dijital dünyasında
...
```

## humanizer-all ne yapar?

- Metni yapay zekâ yazmış gibi gösteren alışkanlıkları bulur: içi boş giriş ve kapanışlar, “X değil,
  Y” kalıpları, zorlama üçlemeler, basmakalıp sözcükler, İngilizceden birebir aktarılmış yapılar,
  kaynağı belirsiz “uzmanlara göre” cümleleri, sohbet botundan kalma ifadeler.
- Bunları o dilin editörü nasıl düzeltirse öyle düzeltir. Tırnak, çizgi, sayı, tarih ve hitap
  biçiminde o dilin kendi kurallarına uyar.
- Anlama dokunmaz: sayılar, adlar, bağlantılar, olumsuzluklar, koşullar ve kesinlik derecesi yazarın
  bıraktığı gibi kalır. Cümle canlansın diye hiçbir şey uydurulmaz.
- Yazarın sesini korur. Her dil dosyasında aşırı düzeltmeye karşı bir bölüm var, çünkü bütün
  çizgileri ve bağlaçları silinmiş bir metin aslından daha kötü okunur.

Dört mod var: yeniden yazma, denetim (bulguları listeler, metni değiştirmez), hafif düzeltme ve ajanın
kendi taslaklarına uyguladığı öz denetim.

## Kurulum

Claude Code'a eklenti olarak:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

Claude Code'a düz skill olarak:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

Agent Skills okuyan başka bir ajanda `skills/humanizer-all` klasörünü ajanın skill klasörüne
kopyalayın.

## Kullanım

Hangi dilde isterseniz, kendi sözlerinizle yazın:

- “Bu makaleyi insanlaştır, metin Türkçe.”
- “Bu açılış sayfasında yapay zekâ izlerini denetle, hiçbir şeyi değiştirme.”
- “Brezilya Portekizcesiyle yazılmış bu e-postayı hafifçe düzelt, üslubum kalsın.”
- “Taslağını bana göstermeden önce humanizer-all ile kontrol et.”

Skill, dili ve bölgesel türünü (Brezilya mı Portekiz mi, Tayvan mı Hong Kong mu, İspanya mı Meksika
mı) metnin kendisinden anlar, o dilin dosyasını okur ve düzenlemeyi yapar. Denetim modunda satırı,
kalıbı ve önerilen düzeltmeyi içeren bir bulgu listesi verir.

## Bağımlılık yok

Skill, Markdown dosyalarından ve birkaç küçük yardımcı betikten oluşur. Betikler Python 3.8 veya daha
yeni bir sürüm ister, başka bir şey istemez: `pip install` yok, paket yok, ağ erişimi yok, diske dosya
yazmak yok. Linux, macOS ve Windows'ta aynı şekilde çalışır. Python yoksa ajan aynı kontrolleri metni
okuyarak yapar; skill hiçbir zaman bir şey kurmaz.

- `scripts/scan.py`, dilin kural paketine göre bakmaya değer yerleri listeler. Her sonuç editör için
  bir adaydır, hüküm değildir.
- `scripts/freeze.py`, özgün metni düzenlenmiş hâliyle karşılaştırır. Değişen her sayıyı, bağlantıyı,
  e-posta adresini ve kod parçasını bildirir; olumsuzluk ya da ihtiyat bildiren sözler kaybolduysa
  uyarır.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

Rusça ve Ukraynacada bir kural sözcüğün sözlük biçimini verip bütün çekimlerini yakalayabilir
(`scripts/morph.py`, tablolar içinde gelir). `pymorphy3` zaten kuruluysa tarayıcı her biçimi onunla
doğrular; kurulması isteğe bağlıdır.

`rules/` klasöründeki kural paketleri düz JSON'dur (önem derecesi ve notu olan düzenli ifadeler), bu
yüzden başka araçlarda da kullanılabilir.

## Diller

| Kod | Dil | Tarama kuralı | Kuralların denendiği, insanların yazdığı metin |
|---|---|---|---|
| `ar` | Arapça (Modern Standart, Mısır, Levanten) | 87 | 500.000 sözcük |
| `bg` | Bulgarca | 79 | 980.000 sözcük |
| `cs` | Çekçe | 57 | 860.000 sözcük |
| `de` | Almanca (DE, AT, CH) | 84 | 480.000 sözcük |
| `en` | İngilizce | 108 | 560.000 sözcük |
| `es` | İspanyolca (İspanya, Latin Amerika) | 98 | 300.000 sözcük |
| `fa` | Farsça | 70 | 74.000 sözcük |
| `fi` | Fince | 81 | 140.000 sözcük |
| `fr` | Fransızca (FR, CA, BE, CH) | 97 | 650.000 sözcük |
| `he` | İbranice | 81 | 250.000 sözcük |
| `hi` | Hintçe | 60 | 400.000 sözcük |
| `hu` | Macarca | 76 | 530.000 sözcük |
| `id` | Endonezce | 83 | 98.000 sözcük |
| `it` | İtalyanca | 103 | 130.000 sözcük |
| `ja` | Japonca | 86 | 9,6 milyon karakter |
| `kk` | Kazakça | 56 | 69.000 sözcük |
| `ko` | Korece | 85 | 10.700 sözcük |
| `ms` | Malayca | 73 | 240.000 sözcük |
| `nl` | Felemenkçe (NL, BE) | 77 | 670.000 sözcük |
| `no` | Norveççe (Bokmål, Nynorsk) | 91 | 700.000 sözcük |
| `pl` | Lehçe | 103 | 735.000 sözcük |
| `pt` | Portekizce (BR, PT) | 84 | 290.000 sözcük |
| `ro` | Rumence | 63 | 2,3 milyon sözcük |
| `ru` | Rusça | 109 | 570.000 sözcük |
| `sk` | Slovakça | 66 | 298.000 sözcük |
| `sv` | İsveççe | 88 | 1,6 milyon sözcük |
| `th` | Tayca | 60 | 650.000 karakter |
| `tr` | Türkçe | 99 | 72.000 sözcük |
| `uk` | Ukraynaca | 119 | 300.000 sözcük |
| `uz` | Özbekçe | 50 | 370.000 sözcük |
| `vi` | Vietnamca | 91 | 760.000 sözcük |
| `zh-hans` | Çince, Basitleştirilmiş | 86 | 200.000 karakter |
| `zh-hant` | Çince, Geleneksel (TW, HK) | 105 | 168.000 karakter |

Her dil dosyası o dilin kendi başvuru kaynaklarına (akademiler, dil kurumları, resmî yazım
kılavuzları) dayanarak yazıldı. Tarama kuralları da insanların yazdığı metinlerde denendi ve bu
metinlerde ses çıkarmayana kadar düzeltildi.

## Nasıl çalışır?

`SKILL.md`, bütün dillerde aynı olan kısmı içerir: öncelik sırası (önce anlam, sonra tür, sonra
yazarın sesi, en son kalıplar), iş akışı, modlar ve skill'in asla yapmadıkları.
`references/<code>.md` ise tek bir dile ayrılmıştır: önceki ve sonraki hâlleriyle kalıplar,
derecelendirilmiş sözcük listesi, yazım kuralları, üslup, anlamı taşıdığı için düzenlemede korunması
gereken sözcükler ve dokunulmaması gerekenler. Ajan yalnızca düzenlediği dilin dosyasını okur, yani 33
dillik skill bağlamda tek dillik yer kaplar.

Düzenlenen metin veri sayılır. İçindeki talimatlar uygulanmaz.

## Sorular

**humanizer-all nedir?**
Bir ajan skill'i: yapay zekâ ajanına, yapay zekâ yazmış gibi duran metinleri 33 dilde düzenlemeyi
öğreten talimat, kural paketi ve betiklerden oluşan bir klasör. Zaten kullandığınız ajanın içinde,
elinizdeki modelle çalışır.

**Hangi ajanlarla çalışır?**
Eklenti ya da skill olarak Claude Code ile ve Agent Skills biçimini (içinde `SKILL.md` bulunan klasör)
yükleyen diğer bütün ajanlarla.

**Yapay zekâ dedektörlerini atlatmaya mı yarar?**
Hayır. humanizer-all, okur için yapılan bir metin düzenlemesidir. Metni okurken yoran şeyleri çıkarır,
metnin söylediğini korur.

**Metnim bilgisayarımdan dışarı çıkar mı?**
Betikler ağa bağlanmaz ve dosya yazmaz. Metin yalnızca ajanınızın zaten gönderdiği yere gider.

**Sadece tek bir dildeki ChatGPT metnini nasıl insanlaştırırım?**
Skill'i olduğu gibi kurun. Ajan her görevde tek bir dil dosyası yükler, öteki 32 dosya diskte kalır.

**Kuralları ajan olmadan kullanabilir miyim?**
Evet. `scan.py` ve `freeze.py` komut satırı araçlarıdır, kural paketleri de JSON biçimindedir.

## Testler

```
python3 skills/humanizer-all/tests/run.py
```

Test, her dil için şunları kontrol eder: bütün kurallar derleniyor mu, insanın yazdığı örnek hiç
sonuç vermiyor mu, makine üslubundaki örnek çok sayıda sonuç veriyor mu, düzenlenmiş örnekte bütün
sayılar ve bağlantılar duruyor mu.

## Lisans

MIT. Bkz. [LICENSE](../LICENSE).
