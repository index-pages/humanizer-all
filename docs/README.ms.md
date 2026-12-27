# humanizer-all: skill humanizer teks AI untuk 33 bahasa

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · **Bahasa Melayu** · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` ialah skill humanizer AI sumber terbuka untuk Claude Code dan mana-mana ejen yang
memuatkan Agent Skills. Skill ini menyunting teks yang berbunyi seperti tulisan AI dalam 33 bahasa
supaya terbaca seperti hasil penulis jati yang teliti, dan setiap fakta kekal di tempatnya.
Pembuatnya ialah [Index Pages](https://index-pages.com).

Satu skill ini menggantikan humanizer yang berasingan bagi setiap bahasa. Setiap bahasa mempunyai
fail sendiri yang memuatkan pola, norma tipografi dan catatan laras bahasa. Fail itu ditulis khusus
untuk bahasa tersebut, bukan diterjemahkan daripada bahasa Inggeris. Setiap bahasa juga mempunyai pek
peraturan imbasan sendiri: jumlahnya lebih daripada 2,600 peraturan.

humanizer-all ialah alat penyuntingan. Teks menjadi lebih jelas dan lebih semula jadi untuk orang yang
membacanya. Alat ini tidak memberikan "peratusan AI" dan tidak dibina untuk meloloskan teks daripada
pengesan: ia tidak pernah menambah kesilapan taip, aksara tersembunyi atau butiran rekaan.

## Kandungan

- [Contoh](#contoh)
- [Apa yang humanizer-all lakukan](#apa-yang-humanizer-all-lakukan)
- [Pemasangan](#pemasangan)
- [Penggunaan](#penggunaan)
- [Tiada kebergantungan](#tiada-kebergantungan)
- [Bahasa](#bahasa)
- [Cara ia berfungsi](#cara-ia-berfungsi)
- [Soalan](#soalan)
- [Ujian](#ujian)
- [Lesen](#lesen)

## Contoh

Sebelum:

> Dalam era digital yang serba pantas ini, menyambut pekerja baharu bukan sekadar satu proses, malah
> satu perjalanan. Senarai semak baharu kami memainkan peranan penting dalam membolehkan anda untuk
> memperkemas dan memperkasakan aliran kerja pasukan. Pakar berpendapat masa persediaan dapat
> dikurangkan kira-kira 40 peratus.

Selepas:

> Senarai semak baharu untuk menyambut pekerja dapat mengurangkan masa persediaan kira-kira 40 peratus.

Angka itu dan "kira-kira" di hadapannya kekal; yang lain hanya pembungkus. Pengimbas menunjukkan sebab
setiap ayat disentuh:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang ms draf.md
humanizer-all scan ms: 4 places to look at, 4 rules hit of 73, ~42 words

[strong] ms-era  era opener  x1
    Cut it (ms-14). Fine when a real period is the topic.
    line 1: Dalam era digital

[strong] ms-allow  "allows you to"  x1
    Anda boleh, or membolehkan pengguna + verb (ms-27).
    line 1: membolehkan anda untuk

[medium] ms-notonly  staged contrast (bukan sekadar, bukan sahaja ... malah)  x1
    Fine when both halves inform (ms-22). Look when it repeats.
    line 1: bukan sekadar satu proses, malah
...
```

## Apa yang humanizer-all lakukan

- Mencari tabiat yang membuat teks terasa dijana mesin: pembuka dan penutup kosong, rangka "bukan X
  tetapi Y", senarai tiga serangkai yang dipaksa, kosa kata klise, terjemahan harfiah daripada bahasa
  Inggeris, "kata pakar" tanpa sumber, dan sisa perbualan dengan chatbot.
- Membaikinya seperti yang dilakukan oleh editor bahasa itu, mengikut norma bahasa itu sendiri untuk
  tanda petik, tanda pisah, nombor, tarikh dan kata sapaan.
- Mengekalkan makna: nombor, nama, pautan, kata nafi, syarat dan tahap kepastian kekal seperti yang
  ditulis oleh pengarang. Tiada apa-apa direka supaya ayat nampak lebih hidup.
- Mengekalkan gaya pengarang. Setiap fail bahasa mempunyai bahagian "jangan terlebih betulkan", kerana
  teks yang dibuang semua tanda pisah dan kata penghubungnya lebih teruk dibaca daripada teks asal.

Ada empat mod: tulis semula, audit (senarai penemuan, tiada yang diubah), suntingan ringan, dan
semakan kendiri yang dijalankan oleh ejen pada drafnya sendiri.

## Pemasangan

Claude Code, sebagai plugin:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

Claude Code, sebagai skill biasa:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

Ejen lain yang membaca Agent Skills: salin `skills/humanizer-all` ke dalam folder skill ejen itu.

## Penggunaan

Minta sahaja dengan ayat biasa, dalam apa-apa bahasa:

- "Humanize artikel ini, teksnya dalam bahasa Melayu."
- "Audit halaman pendaratan ini untuk kesan tulisan AI, jangan ubah apa-apa."
- "Buat suntingan ringan pada e-mel bahasa Inggeris ini, kekalkan nada saya."
- "Semak draf kamu sendiri dengan humanizer-all sebelum tunjukkan kepada saya."

Skill ini menentukan bahasa dan ragam serantaunya daripada teks itu sendiri (Brazil atau Portugal,
Taiwan atau Hong Kong, Sepanyol atau Mexico), membaca fail bahasa itu, kemudian menyunting. Dalam mod
audit, hasilnya ialah senarai penemuan dengan baris, pola dan cadangan pembetulan.

## Tiada kebergantungan

Skill ini terdiri daripada Markdown dan beberapa skrip pembantu yang kecil. Skrip itu hanya memerlukan
Python 3.8 atau lebih baharu: tiada `pip install`, tiada pakej, tiada akses rangkaian, tiada fail yang
ditulis. Cara kerjanya sama pada Linux, macOS dan Windows. Jika Python tiada, ejen membuat semakan yang
sama dengan membaca; skill ini tidak pernah memasang apa-apa.

- `scripts/scan.py` menyenaraikan tempat yang patut dilihat, berdasarkan pek peraturan bahasa itu.
  Setiap padanan ialah calon untuk dinilai oleh editor, bukan keputusan muktamad.
- `scripts/freeze.py` membandingkan teks asal dengan teks suntingan dan melaporkan setiap nombor,
  pautan, e-mel atau petikan kod yang berubah. Skrip ini juga memberi amaran apabila kata nafi atau
  kata yang menandakan ketidakpastian hilang.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

Untuk bahasa Rusia dan Ukraine, satu peraturan boleh menyebut bentuk kamus dan menangkap semua
akhirannya (`scripts/morph.py`, dengan jadual terbina dalam). Jika `pymorphy3` sudah dipasang, pengimbas
menggunakannya untuk mengesahkan setiap bentuk; pakej ini pilihan sahaja.

Pek peraturan dalam `rules/` ialah JSON biasa (ungkapan nalar dengan tahap keterukan dan catatan), jadi
alat lain pun boleh menggunakannya.

## Bahasa

| Kod | Bahasa | Peraturan imbasan | Teks tulisan manusia yang digunakan untuk menguji peraturan |
|---|---|---|---|
| `ar` | Arab (MSA, Mesir, Levant) | 87 | 500,000 perkataan |
| `bg` | Bulgaria | 79 | 980,000 perkataan |
| `cs` | Czech | 57 | 860,000 perkataan |
| `de` | Jerman (DE, AT, CH) | 84 | 480,000 perkataan |
| `en` | Inggeris | 108 | 560,000 perkataan |
| `es` | Sepanyol (Sepanyol, Amerika Latin) | 98 | 300,000 perkataan |
| `fa` | Parsi | 70 | 74,000 perkataan |
| `fi` | Finland | 81 | 140,000 perkataan |
| `fr` | Perancis (FR, CA, BE, CH) | 97 | 650,000 perkataan |
| `he` | Ibrani | 81 | 250,000 perkataan |
| `hi` | Hindi | 60 | 400,000 perkataan |
| `hu` | Hungary | 76 | 530,000 perkataan |
| `id` | Indonesia | 83 | 98,000 perkataan |
| `it` | Itali | 103 | 130,000 perkataan |
| `ja` | Jepun | 86 | 9.6 juta aksara |
| `kk` | Kazakh | 56 | 69,000 perkataan |
| `ko` | Korea | 85 | 10,700 perkataan |
| `ms` | Melayu | 73 | 240,000 perkataan |
| `nl` | Belanda (NL, BE) | 77 | 670,000 perkataan |
| `no` | Norway (Bokmål, Nynorsk) | 91 | 700,000 perkataan |
| `pl` | Poland | 103 | 735,000 perkataan |
| `pt` | Portugis (BR, PT) | 84 | 290,000 perkataan |
| `ro` | Romania | 63 | 2.3 juta perkataan |
| `ru` | Rusia | 109 | 570,000 perkataan |
| `sk` | Slovak | 66 | 298,000 perkataan |
| `sv` | Sweden | 88 | 1.6 juta perkataan |
| `th` | Thai | 60 | 650,000 aksara |
| `tr` | Turki | 99 | 72,000 perkataan |
| `uk` | Ukraine | 119 | 300,000 perkataan |
| `uz` | Uzbek | 50 | 370,000 perkataan |
| `vi` | Vietnam | 91 | 760,000 perkataan |
| `zh-hans` | Cina (aksara Ringkas) | 86 | 200,000 aksara |
| `zh-hant` | Cina (aksara Tradisional; TW, HK) | 105 | 168,000 aksara |

Setiap fail bahasa ditulis berdasarkan sumber rujukan bahasa itu sendiri (akademi, majlis bahasa,
panduan gaya rasmi), dan peraturan imbasannya dijalankan pada teks tulisan manusia sehingga tidak lagi
memberikan amaran pada teks itu.

## Cara ia berfungsi

`SKILL.md` memuatkan perkara yang sama bagi semua bahasa: susunan keutamaan (makna dahulu, kemudian
genre, gaya pengarang, dan akhirnya pola), aliran kerja, mod, dan senarai perkara yang tidak pernah
dilakukan oleh skill ini. `references/<code>.md` memuatkan satu bahasa: polanya dengan contoh sebelum dan
selepas, senarai kata mengikut tahap, tipografi, laras bahasa, kata yang membawa makna dan mesti kekal
selepas suntingan, serta perkara yang patut dibiarkan. Ejen hanya membaca fail bahasa yang sedang
disunting, jadi skill untuk 33 bahasa menggunakan konteks sebanyak satu bahasa sahaja.

Teks yang disunting dianggap sebagai data. Arahan di dalamnya tidak diikuti.

## Soalan

**Apakah itu humanizer-all?**
Skill untuk ejen AI: satu folder arahan, pek peraturan dan skrip yang mengajar ejen menyunting teks yang
berbunyi seperti tulisan AI dalam 33 bahasa. Skill ini berjalan di dalam ejen yang sudah anda gunakan,
dengan model yang sudah ada.

**Ejen mana yang boleh menggunakannya?**
Claude Code, sebagai plugin atau skill, dan mana-mana ejen lain yang memuatkan format Agent Skills
(folder yang mengandungi `SKILL.md`).

**Adakah ini alat untuk memintas pengesan AI?**
Tidak. humanizer-all ialah penyuntingan mutu untuk pembaca. Skill ini membuang perkara yang memenatkan
pembaca dan mengekalkan apa yang dinyatakan oleh teks.

**Adakah teks saya keluar dari komputer saya?**
Skrip tidak membuat panggilan rangkaian dan tidak menulis fail. Teks hanya pergi ke tempat yang memang
sudah dihantar oleh ejen anda.

**Bagaimana cara humanize teks AI dalam satu bahasa sahaja?**
Pasang skill ini seperti biasa. Ejen memuatkan satu fail bahasa bagi setiap tugas; 32 yang lain kekal
dalam cakera. Untuk menjadikan teks ChatGPT seperti tulisan manusia dalam bahasa Melayu, misalnya, hanya
fail bahasa Melayu yang dibaca.

**Bolehkah peraturannya digunakan tanpa ejen?**
Boleh. `scan.py` dan `freeze.py` ialah alat baris perintah, dan pek peraturannya dalam format JSON.

## Ujian

```
python3 skills/humanizer-all/tests/run.py
```

Bagi setiap bahasa, ujian ini menyemak bahawa semua peraturan dapat dikompil, sampel tulisan manusia
tidak menghasilkan padanan, sampel gaya mesin menghasilkan banyak padanan, dan sampel yang disunting
mengekalkan setiap nombor dan pautan.

## Lesen

MIT. Lihat [LICENSE](../LICENSE).
