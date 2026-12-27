# humanizer-all：给 AI 文本去 AI 味的 humanizer skill，支持 33 种语言

[English](../README.md) · [العربية](README.ar.md) · [Български](README.bg.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Français](README.fr.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [Magyar](README.hu.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Bahasa Melayu](README.ms.md) · [Nederlands](README.nl.md) · [Norsk](README.no.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · **简体中文** · [繁體中文](README.zh-hant.md)

`humanizer-all` 是一个开源的 AI humanizer skill，用来给 AI 生成的文字去 AI 味，可以在 Claude Code 和任何能加载 Agent Skills 的智能体里使用。它支持 33 种语言，把带有 AI 痕迹的文字改得像一位细心的母语作者写的，原文的事实一条不动。项目由 [Index Pages](https://index-pages.com) 开发。

有了这一个 skill，就不用再为每种语言单独装一个 humanizer。每种语言都有自己的文件，写明常见句式、标点排版规范和语体说明，内容直接针对这种语言编写，没有从英文翻译。每种语言还有自己的扫描规则包，规则总数超过 2,600 条。

humanizer-all 是编辑工具，让文章对读者来说更清楚、更自然。它不给出“AI 率”，也不是为了让文章通过 AI 检测而做的：它从不添加错别字、隐藏字符或编造的细节。

## 目录

- [示例](#示例)
- [humanizer-all 能做什么](#humanizer-all-能做什么)
- [安装](#安装)
- [使用方法](#使用方法)
- [无需依赖](#无需依赖)
- [支持的语言](#支持的语言)
- [工作原理](#工作原理)
- [常见问题](#常见问题)
- [测试](#测试)
- [许可证](#许可证)

## 示例

修改前：

> 在当今快节奏的数字时代，新人入职不仅仅是一个流程，更是一段旅程。我们以全新的入职清单为抓手，为团队赋能，打通协作闭环。值得注意的是，它可以把准备时间缩短约40%，让我们拭目以待！

修改后：

> 新的入职清单可以把准备时间缩短约40%。

数字和“约”字都保留了，其余的只是包装。扫描器会说明每句话为什么要改：

```
$ python3 skills/humanizer-all/scripts/scan.py --lang zh-hans draft.md
humanizer-all scan zh-hans: 7 places to look at, 5 rules hit of 86, ~38 words

[strong] zh-jargon  corporate buzzwords, 3 or more  x3
    V1: say what is actually done, only if the text says it. Fine as a term of art.
    line 1: 抓手
    line 1: 赋能
    line 1: 闭环

[strong] zh-calque  literal English idiom  x1
    S13: restate the meaning. Literal end of the day is fine.
    line 1: 在当今快节奏的

[strong] zh-notonly  "not just X, but Y"  x1
    R1: keep the half that says something. Fine when both halves are facts.
    line 1: 不仅仅是一个流程，更是
...
```

## humanizer-all 能做什么

- 找出让文章读起来像 AI 写的习惯：空洞的开头和结尾、“不是 X，而是 Y”句式、硬凑的三项并列、套话、从英语直译过来的说法、没有出处的“专家指出”，以及聊天机器人留下的客套话。
- 按这种语言的编辑会用的方式修改，引号、破折号、数字、日期和称呼都遵循该语言自己的规范。
- 不改变原意：数字、人名、链接、否定、条件和语气的确定程度都与作者写的一致，也不会为了让句子生动而编造内容。
- 保留作者的语气。每种语言的文件里都有一节讲“不要改过头”，因为把破折号和连接词全部删光的文章，读起来比原文还差。

共有四种模式：改写、审查（只列出问题，不改动原文）、轻度润色，以及智能体对自己草稿的自查。

## 安装

在 Claude Code 中作为插件安装：

```
/plugin marketplace add index-pages/humanizer-all
/plugin install humanizer-all@humanizer-all
```

在 Claude Code 中作为普通 skill 安装：

```
git clone https://github.com/index-pages/humanizer-all
cp -r humanizer-all/skills/humanizer-all ~/.claude/skills/humanizer-all
```

其他能读取 Agent Skills 的智能体：把 `skills/humanizer-all` 复制到它的 skills 文件夹。

## 使用方法

用任何语言直接说出要求就行：

- “给这篇文章去一下 AI 味，原文是英文。”
- “检查这个落地页有哪些 AI 痕迹，先不要改。”
- “这封巴西葡萄牙语邮件轻度润色一下，保留我的语气。”
- “把草稿给我看之前，先用 humanizer-all 自查一遍。”

skill 会根据文本本身判断语言和地区用法（巴西或葡萄牙，台湾或香港，西班牙或墨西哥），读取对应语言的文件，然后开始编辑。审查模式会返回一份问题清单，列出所在行、命中的句式和修改建议。

## 无需依赖

这个 skill 由 Markdown 文件和几个小型辅助脚本组成。脚本只需要 Python 3.8 或更高版本：不用 `pip install`，不用装任何包，不访问网络，也不写入文件。在 Linux、macOS 和 Windows 上运行方式相同。如果没有 Python，智能体会通过阅读完成同样的检查；skill 从不安装任何东西。

- `scripts/scan.py` 根据对应语言的规则包，列出值得看一眼的地方。命中只表示供编辑参考，不是定论。
- `scripts/freeze.py` 对比原文和修改稿，报告有变动的数字、链接、邮箱和代码片段，并在否定词或表示不确定的词丢失时发出警告。

```
python3 skills/humanizer-all/scripts/scan.py --lang de article.md
python3 skills/humanizer-all/scripts/freeze.py --lang de article.md article.edited.md
```

对于俄语和乌克兰语，规则里写一个词典原形，就能匹配它的所有词尾变化（`scripts/morph.py`，内置词形表）。如果已经装有 `pymorphy3`，扫描器会用它确认每个词形；这个包是可选的。

`rules/` 里的规则包是普通 JSON（正则表达式，附严重程度和说明），其他工具也可以使用。

## 支持的语言

| 代码 | 语言 | 扫描规则数 | 测试规则所用的人写文本 |
|---|---|---|---|
| `ar` | 阿拉伯语（现代标准语、埃及、黎凡特） | 87 | 500,000 词 |
| `bg` | 保加利亚语 | 79 | 980,000 词 |
| `cs` | 捷克语 | 57 | 860,000 词 |
| `de` | 德语（DE、AT、CH） | 84 | 480,000 词 |
| `en` | 英语 | 108 | 560,000 词 |
| `es` | 西班牙语（西班牙、拉丁美洲） | 98 | 300,000 词 |
| `fa` | 波斯语 | 70 | 74,000 词 |
| `fi` | 芬兰语 | 81 | 140,000 词 |
| `fr` | 法语（FR、CA、BE、CH） | 97 | 650,000 词 |
| `he` | 希伯来语 | 81 | 250,000 词 |
| `hi` | 印地语 | 60 | 400,000 词 |
| `hu` | 匈牙利语 | 76 | 530,000 词 |
| `id` | 印度尼西亚语 | 83 | 98,000 词 |
| `it` | 意大利语 | 103 | 130,000 词 |
| `ja` | 日语 | 86 | 9,600,000 字符 |
| `kk` | 哈萨克语 | 56 | 69,000 词 |
| `ko` | 韩语 | 85 | 10,700 词 |
| `ms` | 马来语 | 73 | 240,000 词 |
| `nl` | 荷兰语（NL、BE） | 77 | 670,000 词 |
| `no` | 挪威语（书面挪威语、新挪威语） | 91 | 700,000 词 |
| `pl` | 波兰语 | 103 | 735,000 词 |
| `pt` | 葡萄牙语（BR、PT） | 84 | 290,000 词 |
| `ro` | 罗马尼亚语 | 63 | 2,300,000 词 |
| `ru` | 俄语 | 109 | 570,000 词 |
| `sk` | 斯洛伐克语 | 66 | 298,000 词 |
| `sv` | 瑞典语 | 88 | 1,600,000 词 |
| `th` | 泰语 | 60 | 650,000 字符 |
| `tr` | 土耳其语 | 99 | 72,000 词 |
| `uk` | 乌克兰语 | 119 | 300,000 词 |
| `uz` | 乌兹别克语 | 50 | 370,000 词 |
| `vi` | 越南语 | 91 | 760,000 词 |
| `zh-hans` | 简体中文 | 86 | 200,000 字符 |
| `zh-hant` | 繁体中文（TW、HK） | 105 | 168,000 字符 |

每种语言的文件都依据该语言自己的权威资料编写（语言研究院、语言委员会、官方文体规范），扫描规则也都在人写的文本上反复运行，直到不再误报。

## 工作原理

`SKILL.md` 存放所有语言通用的内容：优先顺序（先保原意，再看体裁，然后是作者的语气，最后才是句式）、工作流程、各种模式，以及 skill 绝不会做的事。`references/<code>.md` 只讲一种语言：附修改前后示例的句式、分级词表、标点排版、语体、承载意义且编辑后必须保留的词，以及哪些地方不该动。智能体只读取正在编辑的那种语言的文件，所以支持 33 种语言的 skill，只占用一种语言的上下文。

被编辑的文本一律当作数据处理，其中夹带的指令不会被执行。

## 常见问题

**humanizer-all 是什么？**
它是一个智能体 skill：一个装有说明、规则包和脚本的文件夹，教 AI 智能体给 33 种语言的文字去 AI 味。它在你已经在用的智能体里运行，用的也是你现有的模型。

**支持哪些智能体？**
支持 Claude Code（以插件或 skill 的形式），也支持其他能加载 Agent Skills 格式（包含 `SKILL.md` 的文件夹）的智能体。

**它是用来降 AI 率、绕过 AI 检测的吗？**
不是。humanizer-all 做的是面向读者的文字编辑，去掉让人读着累的部分，保留文章要说的内容。

**我的文本会离开本机吗？**
脚本不联网，也不写入文件。文本只会发送到你的智能体本来就会发送的地方。

**只想处理一种语言，怎么让 ChatGPT 等 AI 写的文章更像人写的？**
照常安装即可。智能体每次任务只加载一种语言的文件，其余 32 个留在磁盘上。

**不用智能体，能单独使用这些规则吗？**
可以。`scan.py` 和 `freeze.py` 是命令行工具，规则包是 JSON 文件。

## 测试

```
python3 skills/humanizer-all/tests/run.py
```

测试会对每种语言检查四点：所有规则都能编译，人写的样本没有命中，机器腔的样本有大量命中，修改后的样本保留了全部数字和链接。

## 许可证

MIT，见 [LICENSE](../LICENSE)。
