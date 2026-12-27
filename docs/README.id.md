# humanizer-all: skill humanizer teks AI untuk 33 bahasa

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · **Bahasa Indonesia** · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` adalah skill humanizer AI sumber terbuka untuk Claude Code dan agen lain yang bisa
memuat Agent Skills. Skill ini menyunting teks yang terasa seperti buatan AI dalam 33 bahasa agar
terbaca natural, seperti ditulis dengan cermat oleh penutur asli, dan semua fakta tetap di tempatnya.
Pembuatnya adalah [Index Pages](https://index-pages.com).

Satu skill ini menggantikan humanizer terpisah untuk tiap bahasa. Setiap bahasa punya berkas sendiri
berisi pola, kaidah tipografi, dan catatan ragam bahasa yang ditulis khusus untuk bahasa itu, bukan
diterjemahkan dari bahasa Inggris. Setiap bahasa juga punya paket aturan pemindaian sendiri. Jumlah
seluruhnya lebih dari 2.600 aturan.

humanizer-all adalah alat penyuntingan. Teks menjadi lebih jelas dan lebih natural bagi orang yang
membacanya. Alat ini tidak memberi "persentase AI" dan tidak dibuat untuk meloloskan teks dari
detektor: ia tidak pernah menambahkan salah ketik, karakter tersembunyi, atau detail karangan.

## Daftar isi

- [Contoh](#contoh)
- [Yang dilakukan humanizer-all](#yang-dilakukan-humanizer-all)
- [Instalasi](#instalasi)
- [Penggunaan](#penggunaan)
- [Tanpa dependensi](#tanpa-dependensi)
- [Bahasa](#bahasa)
- [Cara kerja](#cara-kerja)
- [Pertanyaan](#pertanyaan)
- [Pengujian](#pengujian)
- [Lisensi](#lisensi)

## Contoh

Sebelum:

> Di era digital yang serba cepat ini, orientasi karyawan baru bukan sekadar proses, melainkan sebuah
> perjalanan. Daftar periksa terbaru kami memainkan peran penting dalam membantu tim menyederhanakan,
> mengoptimalkan, dan meningkatkan alur kerja mereka. Penting untuk dicatat bahwa daftar
> ini dapat memangkas waktu persiapan sekitar 40%.

Sesudah:

> Daftar periksa orientasi yang baru dapat memangkas waktu persiapan sekitar 40%.

Angka dan kata "sekitar" tetap ada, sisanya hanya kemasan. Pemindai menunjukkan mengapa setiap kalimat
disunting:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang id draf.md
humanizer-all scan id: 4 places to look at, 4 rules hit of 83, ~44 words

[strong] id-era  era opener (di era digital)  x1
    Cut it and start with the subject (id-28). Fine when a real period is the topic.
    line 1: Di era digital

[strong] id-announce  announcing filler before bahwa  x1
    Start with the statement itself (id-17). Keep a genuine safety warning.
    line 1: Penting untuk dicatat bahwa

[medium] id-morethan  "more than just"  x1
    State what the thing is (id-26). "Tidak lebih dari sekadar" (no more than) is a different phrase and is skipped.
    line 1: bukan sekadar
...
```

## Yang dilakukan humanizer-all

- Menemukan kebiasaan yang membuat teks terasa dihasilkan mesin: pembuka dan penutup kosong, pola
  "bukan X, melainkan Y", rangkaian tiga hal yang dipaksakan, kosakata klise, terjemahan harfiah dari
  bahasa Inggris, "menurut para ahli" tanpa sumber, dan sisa obrolan dengan chatbot.
- Memperbaikinya seperti yang dilakukan editor bahasa tersebut, sesuai dengan kaidah bahasa itu
  sendiri untuk tanda kutip, tanda pisah, angka, tanggal, dan kata sapaan.
- Menjaga makna: angka, nama, tautan, negasi, syarat, dan tingkat kepastian tetap seperti yang ditulis
  penulisnya. Tidak ada yang dikarang supaya kalimat lebih hidup.
- Menjaga gaya penulis. Setiap berkas bahasa punya bagian "jangan menyunting berlebihan", sebab teks
  yang kehilangan semua tanda pisah dan kata penghubungnya lebih tidak enak dibaca daripada aslinya.

Ada empat mode: tulis ulang, audit (daftar temuan, tanpa mengubah apa pun), suntingan ringan, dan
pemeriksaan mandiri yang dijalankan agen pada drafnya sendiri.

## Instalasi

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

Agen lain yang membaca Agent Skills: salin `skills/humanizer-all` ke folder skill agen tersebut.

## Penggunaan

Minta dengan kalimat biasa, dalam bahasa apa pun:

- "Humanize artikel ini, teksnya dalam bahasa Indonesia."
- "Audit landing page ini, cari ciri-ciri tulisan AI, jangan ubah apa pun."
- "Sunting ringan email berbahasa Inggris ini, pertahankan gaya saya."
- "Periksa drafmu sendiri dengan humanizer-all sebelum menunjukkannya kepada saya."

Skill ini mengenali bahasa dan ragam regionalnya dari teks itu sendiri (Brasil atau Portugal, Taiwan
atau Hong Kong, Spanyol atau Meksiko), membaca berkas untuk bahasa itu, lalu menyunting. Dalam mode
audit, hasilnya berupa daftar temuan yang memuat baris, pola, dan saran perbaikan.

## Tanpa dependensi

Skill ini terdiri atas Markdown dan beberapa skrip bantu kecil. Skripnya hanya memerlukan Python 3.8
atau yang lebih baru: tanpa `pip install`, tanpa paket, tanpa akses jaringan, dan tanpa menulis
berkas. Cara kerjanya sama di Linux, macOS, dan Windows. Kalau Python tidak ada, agen melakukan
pemeriksaan yang sama dengan membaca teksnya; skill ini tidak pernah memasang apa pun.

- `scripts/scan.py` mendaftar bagian yang layak dilihat berdasarkan paket aturan bahasa tersebut.
  Setiap temuan adalah calon suntingan untuk ditimbang editor, bukan vonis.
- `scripts/freeze.py` membandingkan teks asli dengan hasil suntingan dan melaporkan setiap angka,
  tautan, email, atau potongan kode yang berubah, serta memberi peringatan jika ada negasi atau
  penanda ketidakpastian yang hilang.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

Untuk bahasa Rusia dan Ukraina, sebuah aturan dapat menyebut bentuk kamus suatu kata dan menangkap
semua akhirannya (`scripts/morph.py`, dengan tabel bawaan). Jika `pymorphy3` sudah terpasang, pemindai
memakainya untuk memastikan setiap bentuk; paket ini opsional.

Paket aturan di `rules/` berupa JSON biasa (ekspresi reguler dengan tingkat keparahan dan catatan),
jadi bisa dipakai dari alat lain.

## Bahasa

| Kode | Bahasa | Aturan pemindaian | Teks tulisan manusia untuk menguji aturan |
|---|---|---|---|
| `ar` | Arab (baku modern, Mesir, Levant) | 87 | 500.000 kata |
| `bg` | Bulgaria | 79 | 980.000 kata |
| `cs` | Ceko | 57 | 860.000 kata |
| `de` | Jerman (DE, AT, CH) | 84 | 480.000 kata |
| `en` | Inggris | 108 | 560.000 kata |
| `es` | Spanyol (Spanyol, Amerika Latin) | 98 | 300.000 kata |
| `fa` | Persia | 70 | 74.000 kata |
| `fi` | Finlandia | 81 | 140.000 kata |
| `fr` | Prancis (FR, CA, BE, CH) | 97 | 650.000 kata |
| `he` | Ibrani | 81 | 250.000 kata |
| `hi` | Hindi | 60 | 400.000 kata |
| `hu` | Hungaria | 76 | 530.000 kata |
| `id` | Indonesia | 83 | 98.000 kata |
| `it` | Italia | 103 | 130.000 kata |
| `ja` | Jepang | 86 | 9,6 juta karakter |
| `kk` | Kazakh | 56 | 69.000 kata |
| `ko` | Korea | 85 | 10.700 kata |
| `ms` | Melayu | 73 | 240.000 kata |
| `nl` | Belanda (NL, BE) | 77 | 670.000 kata |
| `no` | Norwegia (Bokmål, Nynorsk) | 91 | 700.000 kata |
| `pl` | Polandia | 103 | 735.000 kata |
| `pt` | Portugis (BR, PT) | 84 | 290.000 kata |
| `ro` | Rumania | 63 | 2,3 juta kata |
| `ru` | Rusia | 109 | 570.000 kata |
| `sk` | Slovakia | 66 | 298.000 kata |
| `sv` | Swedia | 88 | 1,6 juta kata |
| `th` | Thai | 60 | 650.000 karakter |
| `tr` | Turki | 99 | 72.000 kata |
| `uk` | Ukraina | 119 | 300.000 kata |
| `uz` | Uzbek | 50 | 370.000 kata |
| `vi` | Vietnam | 91 | 760.000 kata |
| `zh-hans` | Tionghoa, Aksara Sederhana | 86 | 200.000 karakter |
| `zh-hant` | Tionghoa, Aksara Tradisional (TW, HK) | 105 | 168.000 karakter |

Setiap berkas bahasa ditulis berdasarkan rujukan bahasa itu sendiri (akademi, lembaga bahasa, pedoman
gaya resmi). Aturan pemindaiannya lalu dijalankan pada teks tulisan manusia sampai tidak lagi memberi
temuan di sana.

## Cara kerja

`SKILL.md` memuat hal yang sama untuk semua bahasa: urutan prioritas (makna dulu, lalu genre, lalu gaya
penulis, baru pola), alur kerja, mode, dan daftar hal yang tidak pernah dilakukan skill ini.
`references/<code>.md` memuat satu bahasa: pola dengan contoh sebelum dan sesudah, daftar kata
bertingkat, tipografi, ragam bahasa, kata pembawa makna yang harus bertahan setelah penyuntingan, dan
hal yang sebaiknya dibiarkan. Agen hanya membaca berkas bahasa yang sedang disunting, jadi skill untuk
33 bahasa hanya memakan konteks sebesar satu bahasa.

Teks yang disunting diperlakukan sebagai data. Instruksi di dalamnya tidak diikuti.

## Pertanyaan

**Apa itu humanizer-all?**
Sebuah skill agen: folder berisi instruksi, paket aturan, dan skrip yang mengajari agen AI menyunting
teks yang terasa seperti buatan AI dalam 33 bahasa. Skill ini berjalan di dalam agen yang sudah Anda
pakai, dengan model yang sudah ada.

**Agen apa saja yang didukung?**
Claude Code, sebagai plugin atau skill, dan agen lain yang memuat format Agent Skills (folder dengan
`SKILL.md`).

**Apakah ini alat untuk mengakali detektor AI?**
Tidak. humanizer-all menyunting mutu tulisan untuk pembaca. Yang dihilangkan adalah hal yang membuat
teks melelahkan dibaca, sedangkan isinya dipertahankan.

**Apakah teks saya keluar dari komputer saya?**
Skripnya tidak mengakses jaringan dan tidak menulis berkas. Teks hanya dikirim ke tempat yang memang
sudah dipakai agen Anda.

**Bagaimana cara membuat tulisan ChatGPT lebih manusiawi dalam satu bahasa saja?**
Pasang skill ini apa adanya. Agen memuat satu berkas bahasa untuk setiap tugas; 32 lainnya tetap di
disk.

**Bisakah aturannya dipakai tanpa agen?**
Bisa. `scan.py` dan `freeze.py` adalah alat baris perintah, dan paket aturannya berformat JSON.

## Pengujian

```
python3 skills/humanizer-all/tests/run.py
```

Untuk setiap bahasa, pengujian ini memeriksa bahwa semua aturan dapat dikompilasi, contoh tulisan
manusia tidak menghasilkan temuan, contoh bergaya mesin menghasilkan banyak temuan, dan contoh hasil
suntingan mempertahankan semua angka dan tautan.

## Lisensi

MIT. Lihat [LICENSE](../LICENSE).
