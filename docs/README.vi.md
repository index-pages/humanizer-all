# humanizer-all: skill humanizer giúp văn bản AI tự nhiên như người viết, cho 33 ngôn ngữ

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · **Tiếng Việt** · [简体中文](README.zh-hans.md) · [繁體中文](README.zh-hant.md)

`humanizer-all` là skill AI humanizer mã nguồn mở cho Claude Code và mọi agent đọc được Agent Skills.
Skill này biên tập văn bản AI bằng 33 ngôn ngữ sao cho đọc lên tự nhiên như một người bản ngữ viết
cẩn thận, còn mọi dữ kiện vẫn giữ nguyên. Dự án do [Index Pages](https://index-pages.com) thực hiện.

Chỉ cần một skill thay cho mỗi ngôn ngữ một humanizer riêng. Ngôn ngữ nào cũng có tệp riêng về các
mẫu câu cần sửa, quy tắc trình bày và văn phong, viết cho chính ngôn ngữ đó chứ không dịch từ tiếng
Anh, kèm một bộ quy tắc quét riêng. Tổng cộng có hơn 2.600 quy tắc.

humanizer-all là công cụ biên tập, giúp văn bản rõ ràng và tự nhiên hơn với người đọc. Skill không
chấm “tỷ lệ AI” và không được làm ra để qua mặt các công cụ phát hiện AI: không bao giờ thêm lỗi
chính tả, ký tự ẩn hay chi tiết bịa đặt.

## Mục lục

- [Ví dụ](#ví-dụ)
- [humanizer-all làm gì](#humanizer-all-làm-gì)
- [Cài đặt](#cài-đặt)
- [Cách dùng](#cách-dùng)
- [Không cần cài thêm gì](#không-cần-cài-thêm-gì)
- [Ngôn ngữ](#ngôn-ngữ)
- [Cách hoạt động](#cách-hoạt-động)
- [Câu hỏi thường gặp](#câu-hỏi-thường-gặp)
- [Kiểm thử](#kiểm-thử)
- [Giấy phép](#giấy-phép)

## Ví dụ

Trước:

> Trong thời đại công nghệ số ngày nay, đón nhân viên mới không chỉ là một quy trình mà còn là một
> hành trình. Checklist mới của chúng tôi đóng vai trò then chốt, giúp đội ngũ tinh gọn, tối ưu và
> nâng tầm công việc. Điều đáng nói là nó có thể rút ngắn thời gian làm quen khoảng 40%.

Sau:

> Checklist mới dành cho nhân viên mới có thể rút ngắn thời gian làm quen khoảng 40%.

Con số và chữ “khoảng” còn nguyên, phần bỏ đi chỉ là lớp vỏ. Trình quét cho biết vì sao từng câu bị
sửa:

```
$ python3 skills/humanizer-all/scripts/scan.py --lang vi draft.md
humanizer-all scan vi: 5 places to look at, 5 rules hit of 91, ~60 words

[strong] vi-r06  generic scene-setting opener  x1
    C4. Cut it. Fine when the context is specific and dated.
    line 1: Trong thời đại công nghệ số

[strong] vi-r17  marketing calque  x1
    B11. Name the action or the feature; leave an approved slogan.
    line 1: nâng tầm

[medium] vi-r04  không chỉ … mà còn / mà là  x1
    C1. Keep if both halves are news; otherwise state the half that matters.
    line 1: không chỉ là một quy trình mà còn
...
```

## humanizer-all làm gì

- Tìm những thói quen khiến văn bản nghe như máy viết: câu mở và câu kết rỗng, khung “không phải X mà
  là Y”, bộ ba gượng ép, từ ngữ sáo mòn, lối dịch sát tiếng Anh, “chuyên gia cho rằng” mà không dẫn
  nguồn, câu chữ còn sót lại từ khung chat.
- Sửa như một biên tập viên của chính ngôn ngữ đó, theo đúng quy tắc của ngôn ngữ ấy về dấu ngoặc kép,
  dấu gạch ngang, con số, ngày tháng và cách xưng hô.
- Giữ nguyên ý nghĩa: con số, tên riêng, liên kết, phủ định, điều kiện và mức độ chắc chắn vẫn đúng
  như tác giả viết. Không bịa thêm gì để câu văn sinh động hơn.
- Giữ giọng của tác giả. Tệp ngôn ngữ nào cũng có mục “đừng sửa quá tay”, vì một văn bản bị gọt sạch
  dấu gạch ngang và từ nối còn khó đọc hơn bản gốc.

Có bốn chế độ: viết lại, rà soát (chỉ liệt kê chỗ cần xem, không sửa gì), sửa nhẹ và tự kiểm tra, tức
là agent tự soát bản nháp của chính nó.

## Cài đặt

Claude Code, cài dưới dạng plugin:

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

Claude Code, cài dưới dạng skill thông thường:

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

Với agent khác đọc được Agent Skills: chép `skills/humanizer-all` vào thư mục skill của agent đó.

## Cách dùng

Cứ yêu cầu bằng lời bình thường, ngôn ngữ nào cũng được:

- “Humanize bài viết này giúp tôi, bài bằng tiếng Việt.”
- “Rà xem trang landing page này có chỗ nào nghe như AI viết, đừng sửa gì cả.”
- “Sửa nhẹ email tiếng Anh này, giữ nguyên giọng của tôi.”
- “Tự kiểm tra bản nháp bằng humanizer-all rồi hãy đưa tôi xem.”

Skill tự xác định ngôn ngữ và biến thể vùng miền từ chính văn bản (Brazil hay Bồ Đào Nha, Đài Loan hay
Hồng Kông, Tây Ban Nha hay Mexico), đọc tệp của ngôn ngữ đó rồi biên tập. Ở chế độ rà soát, skill trả
về danh sách các chỗ cần xem, mỗi chỗ gồm dòng, mẫu câu và gợi ý sửa.

## Không cần cài thêm gì

Skill gồm các tệp Markdown và vài script nhỏ hỗ trợ. Script chỉ cần Python 3.8 trở lên: không
`pip install`, không gói ngoài, không truy cập mạng, không ghi tệp. Trên Linux, macOS và Windows, skill
chạy như nhau. Máy không có Python thì agent tự đọc và kiểm tra đúng những điểm đó; skill không bao giờ
tự cài thứ gì.

- `scripts/scan.py` liệt kê những chỗ đáng xem lại, dựa trên bộ quy tắc của ngôn ngữ. Mỗi kết quả là
  một gợi ý cho người biên tập, chưa phải kết luận.
- `scripts/freeze.py` so bản gốc với bản đã sửa, báo mọi con số, liên kết, email hoặc đoạn mã bị thay
  đổi, và cảnh báo khi thiếu mất từ phủ định hay từ chỉ mức độ chắc chắn.

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

Với tiếng Nga và tiếng Ukraina, quy tắc có thể ghi dạng từ điển của một từ và bắt được mọi biến đuôi của
từ đó (`scripts/morph.py`, bảng biến đổi có sẵn). Nếu máy đã cài `pymorphy3`, trình quét dùng thêm nó để
xác nhận từng dạng từ; gói này không bắt buộc.

Các bộ quy tắc trong `rules/` là JSON thuần (biểu thức chính quy kèm mức độ và ghi chú), nên công cụ
khác cũng dùng được.

## Ngôn ngữ

| Mã | Ngôn ngữ | Quy tắc quét | Văn bản người viết dùng để kiểm thử quy tắc |
|---|---|---|---|
| `ar` | Tiếng Ả Rập (MSA, Ai Cập, Levant) | 87 | 500.000 từ |
| `bg` | Tiếng Bulgaria | 79 | 980.000 từ |
| `cs` | Tiếng Séc | 57 | 860.000 từ |
| `de` | Tiếng Đức (DE, AT, CH) | 84 | 480.000 từ |
| `en` | Tiếng Anh | 108 | 560.000 từ |
| `es` | Tiếng Tây Ban Nha (Tây Ban Nha, Mỹ Latinh) | 98 | 300.000 từ |
| `fa` | Tiếng Ba Tư | 70 | 74.000 từ |
| `fi` | Tiếng Phần Lan | 81 | 140.000 từ |
| `fr` | Tiếng Pháp (FR, CA, BE, CH) | 97 | 650.000 từ |
| `he` | Tiếng Do Thái | 81 | 250.000 từ |
| `hi` | Tiếng Hindi | 60 | 400.000 từ |
| `hu` | Tiếng Hungary | 76 | 530.000 từ |
| `id` | Tiếng Indonesia | 83 | 98.000 từ |
| `it` | Tiếng Ý | 103 | 130.000 từ |
| `ja` | Tiếng Nhật | 86 | 9,6 triệu ký tự |
| `kk` | Tiếng Kazakh | 56 | 69.000 từ |
| `ko` | Tiếng Hàn | 85 | 10.700 từ |
| `ms` | Tiếng Mã Lai | 73 | 240.000 từ |
| `nl` | Tiếng Hà Lan (NL, BE) | 77 | 670.000 từ |
| `no` | Tiếng Na Uy (Bokmål, Nynorsk) | 91 | 700.000 từ |
| `pl` | Tiếng Ba Lan | 103 | 735.000 từ |
| `pt` | Tiếng Bồ Đào Nha (BR, PT) | 84 | 290.000 từ |
| `ro` | Tiếng Romania | 63 | 2,3 triệu từ |
| `ru` | Tiếng Nga | 109 | 570.000 từ |
| `sk` | Tiếng Slovakia | 66 | 298.000 từ |
| `sv` | Tiếng Thụy Điển | 88 | 1,6 triệu từ |
| `th` | Tiếng Thái | 60 | 650.000 ký tự |
| `tr` | Tiếng Thổ Nhĩ Kỳ | 99 | 72.000 từ |
| `uk` | Tiếng Ukraina | 119 | 300.000 từ |
| `uz` | Tiếng Uzbek | 50 | 370.000 từ |
| `vi` | Tiếng Việt | 91 | 760.000 từ |
| `zh-hans` | Tiếng Trung giản thể | 86 | 200.000 ký tự |
| `zh-hant` | Tiếng Trung phồn thể (TW, HK) | 105 | 168.000 ký tự |

Tệp của mỗi ngôn ngữ được viết dựa trên tài liệu chuẩn của chính ngôn ngữ đó (viện hàn lâm, hội đồng
ngôn ngữ, cẩm nang văn phong chính thức). Bộ quy tắc quét thì được chạy thử trên văn bản do người viết
cho đến khi không còn báo nhầm.

## Cách hoạt động

`SKILL.md` chứa những gì chung cho mọi ngôn ngữ: thứ tự ưu tiên (ý nghĩa trước, rồi đến thể loại, giọng
tác giả, sau cùng mới là mẫu câu), quy trình làm việc, các chế độ và danh sách những việc skill không bao
giờ làm. `references/<code>.md` dành cho từng ngôn ngữ: các mẫu câu kèm ví dụ trước và sau, danh sách từ
chia theo cấp, quy tắc trình bày, văn phong, những từ mang nghĩa phải còn nguyên sau khi sửa, và những
gì nên để yên. Agent chỉ đọc tệp của ngôn ngữ đang biên tập, nên skill cho 33 ngôn ngữ chỉ tốn ngữ cảnh
bằng một ngôn ngữ.

Văn bản đang biên tập được coi là dữ liệu. Agent không làm theo chỉ dẫn nằm trong văn bản đó.

## Câu hỏi thường gặp

**humanizer-all là gì?**
Là một skill cho agent: thư mục gồm chỉ dẫn, bộ quy tắc và script, dạy AI agent cách biên tập văn bản AI
bằng 33 ngôn ngữ cho tự nhiên hơn. Skill chạy ngay trong agent bạn đang dùng, với mô hình bạn đang có.

**Skill dùng được với những agent nào?**
Claude Code, dưới dạng plugin hoặc skill, và mọi agent khác đọc được định dạng Agent Skills (một thư mục
có tệp `SKILL.md`).

**Đây có phải công cụ vượt AI detector không?**
Không. humanizer-all biên tập để văn bản hay hơn cho người đọc. Skill bỏ những gì làm người đọc mệt và
giữ lại điều văn bản muốn nói.

**Văn bản của tôi có bị gửi ra khỏi máy không?**
Các script không kết nối mạng và không ghi tệp. Văn bản chỉ đi tới nơi agent của bạn vốn vẫn gửi.

**Tôi chỉ cần viết lại văn bản ChatGPT tiếng Việt cho tự nhiên thì làm thế nào?**
Cứ cài skill như bình thường. Mỗi lần làm việc, agent chỉ nạp tệp của một ngôn ngữ, 32 tệp còn lại nằm
yên trên ổ đĩa.

**Không có agent thì dùng bộ quy tắc được không?**
Được. `scan.py` và `freeze.py` là công cụ dòng lệnh, còn các bộ quy tắc là JSON.

## Kiểm thử

```
python3 skills/humanizer-all/tests/run.py
```

Với mỗi ngôn ngữ, lệnh này kiểm tra rằng mọi quy tắc đều biên dịch được, mẫu do người viết không bị báo
chỗ nào, mẫu kiểu máy viết bị báo nhiều chỗ, và mẫu đã biên tập còn đủ mọi con số và liên kết.

## Giấy phép

MIT. Xem [LICENSE](../LICENSE).
