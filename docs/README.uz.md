# humanizer-all: AI matnni insoniylashtirish uchun 33 tilli skill (AI humanizer)

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · **Oʻzbekcha** · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` – Claude Code va Agent Skills formatini oʻqiy oladigan har qanday agent uchun ochiq
kodli AI humanizer. Bu skill sunʼiy intellekt yozgani sezilib turgan matnni 33 tilda tahrir qiladi:
matn shu tilda yozadigan puxta muallif qoʻlidan chiqqandek oʻqiladi, faktlarning hammasi joyida
qoladi. Uni [Index Pages](https://index-pages.com) yaratgan.

Har bir til uchun alohida humanizer oʻrnatish shart emas, bitta skill yetadi. Har tilning oʻz fayli
bor: unda matn qoliplari, tipografiya meʼyorlari va uslubga oid izohlar ingliz tilidan tarjima
qilinmagan, aynan shu til uchun yozilgan. Har tilning skanerlash qoidalari toʻplami ham alohida,
jami 2 600 dan ortiq qoida.

humanizer-all – tahrir vositasi. U matnni oʻquvchi uchun tushunarliroq va tabiiyroq qiladi. “AI foizi”ni
koʻrsatmaydi va matnni detektorlardan oʻtkazish uchun moʻljallanmagan: matnga hech qachon ataylab
xato, yashirin belgi yoki oʻylab topilgan tafsilot qoʻshmaydi.

## Mundarija

- [Misol](#misol)
- [humanizer-all nima qiladi](#humanizer-all-nima-qiladi)
- [Oʻrnatish](#oʻrnatish)
- [Foydalanish](#foydalanish)
- [Qoʻshimcha paketlar kerak emas](#qoʻshimcha-paketlar-kerak-emas)
- [Tillar](#tillar)
- [Qanday ishlaydi](#qanday-ishlaydi)
- [Savollar](#savollar)
- [Testlar](#testlar)
- [Litsenziya](#litsenziya)

## Misol

Tahrirdan oldin:

> Tez oʻzgarayotgan zamonaviy dunyoda yangi xodimni ishga moslashtirish shunchaki jarayon emas, balki
> sayohatdir. Yangi roʻyxatimiz jamoalar ishini soddalashtirish, tezlashtirish va yangi bosqichga olib
> chiqishda muhim rol oʻynaydi. Mutaxassislar fikricha, u tayyorgarlik vaqtini taxminan 40 foizga
> qisqartirishi mumkin.

Tahrirdan keyin:

> Yangi xodimni ishga moslashtirish roʻyxati tayyorgarlik vaqtini taxminan 40 foizga qisqartirishi mumkin.

Raqam ham, “taxminan” soʻzi ham saqlandi, qolgani quruq bezak edi. Har bir gapga nega tegilganini
skaner koʻrsatadi:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang uz draft.md
humanizer-all scan uz: 5 places to look at, 5 rules hit of 50, ~36 words

[strong] uz-r07  "in the modern world" opener  x1
    Cut, or name the period.
    line 1: zamonaviy dunyoda

[medium] uz-r09  "plays an important role"  x1
    Name the action.
    line 1: muhim rol oʻyna

[medium] uz-r21  staged contrast "not just X"  x1
    State the second half. Keep it when the reader really believes the first.
    line 1: shunchaki jarayon emas, balki
...
```

## humanizer-all nima qiladi

- Matnning sunʼiy intellektdan chiqqanini bildirib qoʻyadigan odatlarni topadi: boʻsh kirish va
  xotimalar, “X emas, balki Y” qolipi, zoʻrma-zoʻraki uchliklar, siyqa soʻzlar, ingliz tilidan
  kalkalar, manbasiz “mutaxassislar aytishicha”, chatdan qolgan iboralar.
- Ularni shu tilning muharriri kabi tuzatadi: qoʻshtirnoq, tire, son, sana va murojaat shakllarida
  shu tilning oʻz meʼyorlariga amal qiladi.
- Maʼnoga tegmaydi: sonlar, ismlar, havolalar, inkor, shartlar va ishonch darajasi muallif
  yozganicha qoladi. Gapni jonlantirish uchun hech narsa toʻqib chiqarilmaydi.
- Muallif ovozini saqlaydi. Har bir til faylida “ortiqcha tuzatmang” boʻlimi bor, chunki hamma tiresi
  va bogʻlovchisi olib tashlangan matn asl nusxadan ham yomon oʻqiladi.

Toʻrtta rejim bor: qayta yozish, audit (topilmalar roʻyxati, matn oʻzgarmaydi), yengil tahrir va
agent oʻz qoralamalarini tekshiradigan oʻzini tekshirish rejimi.

## Oʻrnatish

Claude Code uchun, plagin sifatida:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

Claude Code uchun, oddiy skill sifatida:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

Agent Skills formatini oʻqiydigan boshqa agentlarda `skills/humanizer-all` papkasini agentning
skill papkasiga nusxalang.

## Foydalanish

Istalgan tilda, oddiy soʻzlar bilan soʻrang:

- “Bu maqolani odam yozgandek qilib tahrirla, matn oʻzbekcha.”
- “Bu lendingni AI izlariga tekshir, hech narsani oʻzgartirma.”
- “Braziliya portugalchasidagi bu xatni yengil tahrir qil, ohangim saqlansin.”
- “Qoralamangni menga koʻrsatishdan oldin humanizer-all bilan tekshir.”

Skill til va uning mintaqaviy variantini matnning oʻzidan aniqlaydi (Braziliya yoki Portugaliya,
Tayvan yoki Gonkong, Ispaniya yoki Meksika), shu tilning faylini oʻqiydi va tahrir qiladi. Audit
rejimida topilmalar roʻyxatini qaytaradi: satr, qolip va taklif qilingan tuzatish.

## Qoʻshimcha paketlar kerak emas

Skill Markdown fayllari va kichik yordamchi skriptlardan iborat. Skriptlarga Python 3.8 yoki undan
yangi versiya kerak, boshqa hech narsa kerak emas: `pip install` ham, paketlar ham yoʻq, tarmoqqa
chiqilmaydi, fayl yozilmaydi. Linux, macOS va Windowsda bir xil ishlaydi. Python boʻlmasa, agent shu
tekshiruvlarni matnni oʻqib bajaradi, skill esa hech qachon hech narsa oʻrnatmaydi.

- `scripts/scan.py` til qoidalari toʻplami boʻyicha koʻrib chiqishga arziydigan joylarni sanab beradi.
  Topilma hukm emas, muharrir koʻrib chiqadigan nomzod.
- `scripts/freeze.py` asl matnni tahrirlangani bilan solishtiradi, oʻzgargan har bir son, havola,
  email yoki kod parchasini koʻrsatadi, inkor yoki ehtimol bildirgan soʻzlar tushib qolsa, ogohlantiradi.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

Rus va ukrain tillarida qoidaga soʻzning lugʻatdagi shaklini yozish kifoya, u barcha qoʻshimchali
shakllarni topadi (`scripts/morph.py`, jadvallar ichida bor). `pymorphy3` allaqachon oʻrnatilgan boʻlsa,
skaner har bir shaklni u orqali tasdiqlaydi, lekin bu ixtiyoriy.

`rules/` ichidagi qoidalar toʻplami oddiy JSON (muntazam ifoda, jiddiylik darajasi va izoh), shuning
uchun ularni boshqa vositalarda ham ishlatish mumkin.

## Tillar

| Kod | Til | Skanerlash qoidalari | Qoidalar sinalgan, odam yozgan matn |
|---|---|---|---|
| `ar` | Arab (adabiy, Misr, Levant) | 87 | 500 000 soʻz |
| `bg` | Bolgar | 79 | 980 000 soʻz |
| `cs` | Chex | 57 | 860 000 soʻz |
| `de` | Nemis (DE, AT, CH) | 84 | 480 000 soʻz |
| `en` | Ingliz | 108 | 560 000 soʻz |
| `es` | Ispan (Ispaniya, Lotin Amerikasi) | 98 | 300 000 soʻz |
| `fa` | Fors | 70 | 74 000 soʻz |
| `fi` | Fin | 81 | 140 000 soʻz |
| `fr` | Fransuz (FR, CA, BE, CH) | 97 | 650 000 soʻz |
| `he` | Ivrit | 81 | 250 000 soʻz |
| `hi` | Hind | 60 | 400 000 soʻz |
| `hu` | Venger | 76 | 530 000 soʻz |
| `id` | Indonez | 83 | 98 000 soʻz |
| `it` | Italyan | 103 | 130 000 soʻz |
| `ja` | Yapon | 86 | 9,6 million belgi |
| `kk` | Qozoq | 56 | 69 000 soʻz |
| `ko` | Koreys | 85 | 10 700 soʻz |
| `ms` | Malay | 73 | 240 000 soʻz |
| `nl` | Niderland (NL, BE) | 77 | 670 000 soʻz |
| `no` | Norveg (bukmol, nyunorsk) | 91 | 700 000 soʻz |
| `pl` | Polyak | 103 | 735 000 soʻz |
| `pt` | Portugal (BR, PT) | 84 | 290 000 soʻz |
| `ro` | Rumin | 63 | 2,3 million soʻz |
| `ru` | Rus | 109 | 570 000 soʻz |
| `sk` | Slovak | 66 | 298 000 soʻz |
| `sv` | Shved | 88 | 1,6 million soʻz |
| `th` | Tay | 60 | 650 000 belgi |
| `tr` | Turk | 99 | 72 000 soʻz |
| `uk` | Ukrain | 119 | 300 000 soʻz |
| `uz` | Oʻzbek | 50 | 370 000 soʻz |
| `vi` | Vyetnam | 91 | 760 000 soʻz |
| `zh-hans` | Xitoy, soddalashtirilgan yozuv | 86 | 200 000 belgi |
| `zh-hant` | Xitoy, anʼanaviy yozuv (TW, HK) | 105 | 168 000 belgi |

Har bir til fayli shu tilning oʻz manbalari (akademiyalar, til kengashlari, rasmiy uslub
qoʻllanmalari) asosida yozilgan. Skanerlash qoidalari esa odamlar yozgan matnlarda ortiqcha signal
bermay qoʻyguncha sinab koʻrilgan.

## Qanday ishlaydi

`SKILL.md` faylida hamma til uchun umumiy narsalar turadi: ustuvorlik tartibi (avval maʼno, keyin
janr, keyin muallif ovozi, keyin qoliplar), ish tartibi, rejimlar va skill hech qachon qilmaydigan
ishlar roʻyxati. `references/<code>.md` bitta tilga bagʻishlangan: “oldin” va “keyin” misollari bilan
qoliplar, darajalarga ajratilgan soʻzlar roʻyxati, tipografiya, uslub, maʼno tashiydigan va tahrirda
saqlanishi shart boʻlgan soʻzlar, tegmaslik kerak boʻlgan joylar. Agent faqat tahrir qilinayotgan
tilning faylini oʻqiydi, shuning uchun 33 tilli skill kontekstda bitta til uchun yozilgan skillcha joy
oladi.

Tahrir qilinayotgan matn maʼlumot deb qaraladi. Uning ichidagi koʻrsatmalar bajarilmaydi.

## Savollar

**humanizer-all nima?**
Agent uchun skill: AI agentga sunʼiy intellekt yozgandek tuyuladigan matnni 33 tilda tahrir qilishni
oʻrgatadigan koʻrsatmalar, qoidalar toʻplami va skriptlar papkasi. U siz ishlatib yurgan agent ichida,
oʻzingizdagi model bilan ishlaydi.

**Qaysi agentlar bilan ishlaydi?**
Claude Code bilan (plagin yoki skill sifatida) va Agent Skills formatini (`SKILL.md` fayli bor papka)
yuklaydigan har qanday boshqa agent bilan.

**Bu AI detektorni aldash vositasimi?**
Yoʻq. humanizer-all matn sifatini oʻquvchi uchun yaxshilaydi. U oʻqishni charchatadigan narsalarni olib
tashlaydi, matnda aytilgan gapni esa saqlaydi.

**Matnim kompyuterimdan tashqariga chiqadimi?**
Skriptlar tarmoqqa murojaat qilmaydi va fayl yozmaydi. Matn faqat agentingiz uni shundoq ham
yuboradigan joyga boradi.

**ChatGPT matnini faqat bitta tilda insoniylashtirish uchun nima qilish kerak?**
Skillni boricha oʻrnating. Agent har bir vazifa uchun bitta til faylini yuklaydi, qolgan 32 tasi diskda
turaveradi.

**Qoidalarni agentsiz ishlatsa boʻladimi?**
Ha. `scan.py` va `freeze.py` buyruq satrida ishlaydi, qoidalar toʻplami esa JSON formatida.

## Testlar

```
python3 skills/humanizer-all/tests/run.py
```

Test har bir til uchun toʻrt narsani tekshiradi: hamma qoida kompilyatsiya boʻladi, odam yozgan namunada
topilma chiqmaydi, mashina uslubidagi namunada koʻp topilma chiqadi, tahrirlangan namunada barcha son va
havolalar saqlangan.

## Litsenziya

MIT. Qarang: [LICENSE](../LICENSE).
