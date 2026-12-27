# humanizer-all: 支援 33 種語言的 AI 文字人性化技能

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-hans.md) · **繁體中文**

`humanizer-all` 是開放原始碼的 AI humanizer 技能（skill），可用於 Claude Code，以及任何能載入 Agent Skills 的 agent。它能修改 33 種語言的文字，去掉 AI 味，讓文章讀起來像用心的母語作者寫的，同時保留每一項事實。本專案由 [Index Pages](https://index-pages.com) 製作。

有了這一個技能，就不必替每種語言各裝一套 humanizer。每種語言都有自己的檔案，收錄句型模式、標點與排版規範、語域說明，全都針對該語言撰寫，並非從英文翻譯而來。每種語言也有自己的掃描規則包，規則總數超過 2,600 條。

humanizer-all 是編輯工具，用途是讓文字更清楚、更自然，方便讀者閱讀。它不提供「AI 百分比」，也不是為了讓文字躲過偵測器而設計：它絕不會加入錯字、隱藏字元或捏造的細節。

## 目錄

- [範例](#範例)
- [humanizer-all 能做什麼](#humanizer-all-能做什麼)
- [安裝](#安裝)
- [使用方式](#使用方式)
- [不需要相依套件](#不需要相依套件)
- [支援語言](#支援語言)
- [運作方式](#運作方式)
- [常見問題](#常見問題)
- [測試](#測試)
- [授權條款](#授權條款)

## 範例

修改前：

> 在這個瞬息萬變的數位時代，新人報到不只是一個流程，更是一場成長的旅程。我們全新的檢核表扮演著至關重要的角色，協助團隊更快速、更智慧、更貼心地展開工作。值得注意的是，它可以縮短約 40% 的準備時間。

修改後：

> 新的報到檢核表可以縮短約 40% 的準備時間。

數字和前面的「約」都留了下來，其餘只是包裝。從掃描結果可以看出每一句為什麼要改：

```
$ python3 skills/humanizer-all/scripts/scan.py --lang zh-hant --variant tw draft.md
humanizer-all scan zh-hant: 5 places to look at, 5 rules hit of 105, ~42 words

[strong] t2-era  era-hat opening  x1
    Try the text without this sentence. Fine when the trend is the topic.
    line 1: 瞬息萬變的

[medium] v2-inflation  inflated significance  x1
    State the event; keep the claim only if the text gives grounds for it.
    line 1: 至關重要

[medium] t6-aphorism  aphorism or false depth  x1
    Replace with the plain statement, or cut. Fine if the author explains the image.
    line 1: 更是一場成長的旅程
...
```

## humanizer-all 能做什麼

- 找出讓文字看起來像 AI 生成的習慣：空泛的開頭和結尾、「不是 X，而是 Y」句型、硬湊的三項並列、陳腔濫調、英文直譯腔、沒有出處的「專家表示」，以及殘留的聊天機器人用語。
- 依照該語言編輯的做法修改，引號、破折號、數字、日期和稱謂都遵循該語言自己的規範。
- 不動文意：數字、名稱、連結、否定、條件和語氣的確定程度，都維持作者的原意，也不會為了讓句子生動而杜撰內容。
- 保留作者的語氣。每種語言的檔案都有一節「不要矯枉過正」，因為把破折號和連接詞全部刪光的文章，讀起來比原文更糟。

共有四種模式：改寫、審稿（只列出發現的問題，不改動文字）、輕度潤稿，以及 agent 檢查自己草稿的自我檢查。

## 安裝

在 Claude Code 中以外掛（plugin）安裝：

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

在 Claude Code 中以一般技能安裝：

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

其他能讀取 Agent Skills 的 agent：把 `skills/humanizer-all` 複製到它的技能資料夾。

## 使用方式

用平常說話的方式提出要求就好，任何語言都可以：

- 「幫我把這篇文章去掉 AI 味，內容是日文。」
- 「檢查這個到達頁有哪些 AI 痕跡，先不要改。」
- 「這封英文信幫我輕度潤稿，保留我的語氣。」
- 「草稿先用 humanizer-all 自己檢查一遍，再拿給我看。」

技能會從文字本身判斷語言和地區變體（巴西或葡萄牙、台灣或香港、西班牙或墨西哥），讀取該語言的檔案後再動手修改。審稿模式會傳回問題清單，列出所在行、對應的模式和修改建議。

## 不需要相依套件

這個技能由 Markdown 和幾支輔助小腳本組成。腳本只需要 Python 3.8 以上版本：不必執行 `pip install`，不用任何套件，不連網路，也不寫入檔案。在 Linux、macOS 和 Windows 上的執行方式都一樣。如果沒有 Python，agent 會改用閱讀的方式做同樣的檢查；技能絕不會自行安裝任何東西。

- `scripts/scan.py` 根據該語言的規則包，列出值得看一眼的地方。命中的項目只是供編輯參考的候選，不是定論。
- `scripts/freeze.py` 比對原文和修改稿，回報所有變動過的數字、連結、電子郵件和行內程式碼；如果否定詞或表示保留的用語不見了，也會提出警告。

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

俄文和烏克蘭文的規則可以只寫詞典原形，就能比對到所有詞尾變化（`scripts/morph.py`，內建對照表）。如果已經裝了 `pymorphy3`，掃描器會用它確認每個詞形；這個套件可裝可不裝。

`rules/` 裡的規則包是純 JSON（正規表示式，附嚴重程度和說明），其他工具也能直接使用。

## 支援語言

| 代碼 | 語言 | 掃描規則 | 測試規則所用的真人文字量 |
|---|---|---|---|
| `ar` | 阿拉伯文（現代標準、埃及、黎凡特） | 87 | 500,000 詞 |
| `bg` | 保加利亞文 | 79 | 980,000 詞 |
| `cs` | 捷克文 | 57 | 860,000 詞 |
| `de` | 德文（德國、奧地利、瑞士） | 84 | 480,000 詞 |
| `en` | 英文 | 108 | 560,000 詞 |
| `es` | 西班牙文（西班牙、拉丁美洲） | 98 | 300,000 詞 |
| `fa` | 波斯文 | 70 | 74,000 詞 |
| `fi` | 芬蘭文 | 81 | 140,000 詞 |
| `fr` | 法文（法國、加拿大、比利時、瑞士） | 97 | 650,000 詞 |
| `he` | 希伯來文 | 81 | 250,000 詞 |
| `hi` | 印地文 | 60 | 400,000 詞 |
| `hu` | 匈牙利文 | 76 | 530,000 詞 |
| `id` | 印尼文 | 83 | 98,000 詞 |
| `it` | 義大利文 | 103 | 130,000 詞 |
| `ja` | 日文 | 86 | 960 萬字 |
| `kk` | 哈薩克文 | 56 | 69,000 詞 |
| `ko` | 韓文 | 85 | 10,700 詞 |
| `ms` | 馬來文 | 73 | 240,000 詞 |
| `nl` | 荷蘭文（荷蘭、比利時） | 77 | 670,000 詞 |
| `no` | 挪威文（書面挪威語、新挪威語） | 91 | 700,000 詞 |
| `pl` | 波蘭文 | 103 | 735,000 詞 |
| `pt` | 葡萄牙文（巴西、葡萄牙） | 84 | 290,000 詞 |
| `ro` | 羅馬尼亞文 | 63 | 230 萬詞 |
| `ru` | 俄文 | 109 | 570,000 詞 |
| `sk` | 斯洛伐克文 | 66 | 298,000 詞 |
| `sv` | 瑞典文 | 88 | 160 萬詞 |
| `th` | 泰文 | 60 | 650,000 字 |
| `tr` | 土耳其文 | 99 | 72,000 詞 |
| `uk` | 烏克蘭文 | 119 | 300,000 詞 |
| `uz` | 烏茲別克文 | 50 | 370,000 詞 |
| `vi` | 越南文 | 91 | 760,000 詞 |
| `zh-hans` | 簡體中文 | 86 | 200,000 字 |
| `zh-hant` | 繁體中文（台灣、香港） | 105 | 168,000 字 |

每種語言的檔案都根據該語言自己的權威資料撰寫（語言學院、語言委員會、官方寫作規範），掃描規則也拿真人寫的文字反覆測試，直到不再誤報為止。

## 運作方式

`SKILL.md` 收錄各語言共通的內容：優先順序（先顧文意，再看文體，接著是作者的語氣，最後才是句型模式）、工作流程、各種模式，以及技能絕不會做的事。`references/<code>.md` 則各自對應一種語言，內容包括附有修改前後範例的句型模式、分級詞表、標點與排版、語域、承載文意而必須保留的詞，還有不該動的地方。agent 只會讀取目前所編輯語言的檔案，所以雖然支援 33 種語言，占用的上下文只有一種語言的量。

正在編輯的文字一律視為資料，其中夾帶的指令不會執行。

## 常見問題

**humanizer-all 是什麼？**
它是 agent 技能，也就是一個資料夾，裡面有操作說明、規則包和腳本，教 AI agent 修改 33 種語言中帶有 AI 味的文字。它在你原本使用的 agent 裡執行，用的也是你現有的模型。

**可以搭配哪些 agent？**
Claude Code（以外掛或技能安裝皆可），以及其他能載入 Agent Skills 格式（內含 `SKILL.md` 的資料夾）的 agent。

**這是用來繞過 AI 偵測器的工具嗎？**
不是。humanizer-all 做的是為讀者著想的文字編輯：去掉讓人讀得疲累的部分，保留文章要說的內容。

**我的文字會傳到電腦外面嗎？**
腳本不會連線，也不會寫入檔案。文字只會送到你的 agent 原本就會送去的地方。

**只想把一種語言的 ChatGPT 文章改得更像真人寫的，該怎麼做？**
照一般方式安裝即可。agent 每次任務只載入一種語言的檔案，其餘 32 種留在磁碟上。

**不用 agent，也能使用這些規則嗎？**
可以。`scan.py` 和 `freeze.py` 是命令列工具，規則包則是 JSON。

## 測試

```
python3 skills/humanizer-all/tests/run.py
```

測試會逐一檢查每種語言：每條規則都能編譯、真人寫的樣本沒有任何命中、機器腔的樣本有大量命中，而且修改後的樣本保留了所有數字和連結。

## 授權條款

MIT。詳見 [LICENSE](../LICENSE)。
