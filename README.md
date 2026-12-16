<img align="right" src="assets/plum.png" width="128" alt="五瓣墨梅与描金花蕊 · An ink plum blossom with gold stamens">

# R5I · 五墨

*A Record in Five Inks*

**五墨是一组能在 Codex 里配合使用的 AI 技能。** 你可以从一句疑问、一份文件或一堆笔记开始，查清证据，写出初稿，再沿着原文核对和修改。

**R5I is a set of AI skills for Codex.** Start with a question, a document or a folder of notes. Check the evidence, draft a piece and trace each claim back to its source.

[下载双语包 · Download ZIP](https://github.com/lungstrahv/R5I/releases/download/v0.1.0-beta/R5I-v0.1.0-beta.zip)　·　[中文用法](#中文用法)　·　[English](#english)　·　[MIT](LICENSE)

## 中文用法

[用自己的材料试一次](#免安装试用)　·　[安装到项目](#安装到项目)　·　[选一项技能](#选一项技能)　·　[换个对话继续](#换个对话继续)

### 免安装试用

1. [下载 ZIP](https://github.com/lungstrahv/R5I/releases/download/v0.1.0-beta/R5I-v0.1.0-beta.zip) 并完整解压。找到同时包含 `zh` 和 `en` 的文件夹，记下它的完整路径。
2. 在 Codex 中打开你要工作的项目。把要读的文件放进项目，或直接把原文粘贴到对话里。若 Codex 只能读取项目内的文件，把解压后的文件夹也放进项目。
3. 把下面方括号里的内容换成自己的路径、文件名和问题，再把整段话发给 Codex。

```text
五墨解压在 [完整路径]。请先读这个目录下的 zh/skills/r5i/SKILL.md，
再读同一目录下的 zh/skills/close-reading/SKILL.md。只在这次对话里使用，不安装。
材料是 [项目内文件名或粘贴的原文]。我想弄清楚 [你的问题]。
请先给出目前能确定的答案，再列出支撑它的原句和位置，最后指出还缺什么证据。
如果文件读不到，请说明缺哪一份。
```

拿到答复后，挑一句结论，按给出的页码、小标题或段落回到原文。看看原文说的是谁、什么时间、在什么条件下成立。只有一句话、还没有材料，也可以先请五墨列出需要找的证据。

### 安装到项目

在 Codex 里打开要使用五墨的项目，把下面这段话发给它，就可以让它帮你安装。

```text
请把 [解压后的完整路径]/zh/skills/ 里的六个技能文件夹复制到当前项目的 .agents/skills/。
缺少目录就创建，遇到同名文件夹先跳过并告诉我。不要改全局设置。
复制后请列出每个技能的名称和 SKILL.md 路径。
```

也可以手动安装。

1. 打开你平时放资料和稿件的项目文件夹，在里面创建 `.agents/skills/`。已有这个目录就直接使用。
2. 把解压包中 `zh/skills/` **里面的六个文件夹**整份复制进去，保留各自的 `references/` 和 `agents/`。只用一项时可以单独复制它。中文和英文调用名相同，每项选一个版本，遇到同名目录先比较内容。
3. 在 Codex 中打开该项目，新建对话，输入 `$` 查找 `r5i`。如果没有出现，先核对下图的目录层级，再重启 Codex。[Codex 官方技能说明](https://developers.openai.com/codex/skills/)

```text
你的项目/
└── .agents/
    └── skills/
        ├── r5i/
        │   ├── SKILL.md
        │   ├── agents/
        │   └── references/
        ├── task-brief/
        ├── close-reading/
        ├── reading-design/
        ├── write-and-revise/
        └── skill-maintenance/
```

**安装后就可以直接说任务了。** 例如，选中 `$r5i`，把自己的问题和文件名填进这段话。

```text
$r5i 请读 [文件名]，帮我回答 [问题]。我要给 [读者] 写一份 [交付物]。
先核对关键说法，列出出处和仍有分歧的地方。等我确认后再写正文。
```

### 选一项技能

想把几步工作接起来就用 `$r5i`。只想完成一步，直接复制对应行的指令即可。

| 你想做什么 | 可以这样说 |
| --- | --- |
| [五墨](zh/skills/r5i/SKILL.md) · 接着研究 | `$r5i 对照这份新材料和上次的记录。哪些结论要改，哪些仍成立？` |
| [委托](zh/skills/task-brief/SKILL.md) · 交给别人做 | `$task-brief 把上面的讨论整理成一份能直接发给同事的任务说明，写清交付物、限制和验收办法。` |
| [研读](zh/skills/close-reading/SKILL.md) · 核对原文 | `$close-reading 对照这两份资料，指出它们对同一问题的分歧，分别附上原句和出处。` |
| [编排](zh/skills/reading-design/SKILL.md) · 改善阅读体验 | `$reading-design 检查这份读本。读者从结论能找到图表吗？查完能回到原句吗？先指出最难走的地方。` |
| [写作](zh/skills/write-and-revise/SKILL.md) · 从笔记起草 | `$write-and-revise 把这些笔记写成给 [读者] 看的 [文体]。保留我的口吻，标出还需核实的地方。` |
| [演进](zh/skills/skill-maintenance/SKILL.md) · 改进工作方法 | `$skill-maintenance 对照原任务和这次答复，找出最值得改的一步，设计一个新任务检验改法。先不要改技能文件。` |

### 换个对话继续

**脉络图谱**把问题、材料出处、当前判断和改判理由记在一起。它可以只是一段文字。结束前可以这样说。

```text
$r5i 请把这次讨论整理成一份能粘贴到新对话的脉络图谱。
保留原问题、原文位置、现在的结论、改口的原因和下一步。把还没核实的单独列出。
```

保存这段记录。下次把记录和接手者能打开的原件一起带过去，再说 `$r5i 从记录里的下一步继续，先核对材料有没有更新。` 新对话需要你提供这份记录，离线手册不会自动保存研究进度。

想先看操作效果，可以用浏览器打开 `zh/guide.html`。点花心看图谱，点花瓣看单项技能。手册用虚构案例演示操作，处理自己的文件时回到 Codex。[查看三种交接写法](zh/continuation.md)

## English

[Try your own material](#try-your-own-material-without-installing) · [Install](#install-in-a-project) · [Choose a skill](#choose-a-skill) · [Resume later](#continue-in-a-new-conversation)

### Try your own material without installing

1. [Download the ZIP](https://github.com/lungstrahv/R5I/releases/download/v0.1.0-beta/R5I-v0.1.0-beta.zip) and extract it. Find the folder that contains both `en` and `zh`. Copy its full path.
2. Open your working project in Codex. Put the document in the project or paste the relevant passage into the conversation. If Codex can only read project files, put the extracted folder there too.
3. Replace the bracketed parts below and send the prompt to Codex.

```text
I extracted R5I to [full folder path]. Read en/skills/r5i/SKILL.md there.
For close reading, also read en/skills/close-reading/SKILL.md.
Use these instructions for this conversation only. Do not install anything.
My source is [project filename or pasted passage]. My question is [your question].
Give me the answer the evidence supports, quote the relevant lines with their
locations, and tell me what is still missing. Flag any file you cannot open.
```

Pick one claim in the reply and follow its page, heading or paragraph back to the source. Check the subject, time period and conditions. If you have only a question, ask what evidence would help answer it.

### Install in a project

Open the project in Codex and ask it to install the English skills for you.

```text
Copy the six skill folders inside [full extraction path]/en/skills/ into
.agents/skills/ in the current project. Create missing directories. Skip and
report existing folders. Leave global settings unchanged. List each skill
and its SKILL.md path when done.
```

To install by hand, follow these steps.

1. In the root of your working project, create `.agents/skills/` if it does not exist.
2. Copy the **six folders inside** `en/skills/` into that directory, including their contents. Check that you have `.agents/skills/r5i/SKILL.md` and, for example, `.agents/skills/close-reading/SKILL.md`. You can also copy a single skill. Choose one language per skill and compare existing folders before replacing anything.
3. Open the project in Codex. Start a new conversation and type `$` to find `r5i`. If it is missing, check the paths above and restart Codex. See [Codex skills](https://developers.openai.com/codex/skills/).

Once installed, select `$r5i` and describe your task.

```text
$r5i Read [filename] to help me answer [question]. I need a [deliverable]
for [audience]. Check the main claims first. Show me the sources and any
disagreements. Wait for my review before drafting.
```

### Choose a skill

Use `$r5i` to carry a question across several tasks. For one specific job, start with the corresponding prompt.

| What you want | Try this |
| --- | --- |
| [R5I](en/skills/r5i/SKILL.md) · Continue an inquiry | `$r5i Compare this new source with my previous notes. Which conclusions change and which still hold?` |
| [Brief](en/skills/task-brief/SKILL.md) · Hand off a task | `$task-brief Turn this discussion into a brief for a colleague. Include the deliverable, constraints and how to check the result.` |
| [Read](en/skills/close-reading/SKILL.md) · Check sources | `$close-reading Where do these two sources disagree? Quote each passage and give its location.` |
| [Design](en/skills/reading-design/SKILL.md) · Review a reading experience | `$reading-design Follow a claim to its chart and back to the original sentence. Where might a reader get lost?` |
| [Write](en/skills/write-and-revise/SKILL.md) · Draft from notes | `$write-and-revise Turn these notes into a [format] for [audience]. Keep my voice and flag anything that needs checking.` |
| [Evolve](en/skills/skill-maintenance/SKILL.md) · Improve a method | `$skill-maintenance Compare my request with the reply. Pick one improvement and design a fresh task to test it. Leave the skill files unchanged.` |

### Continue in a new conversation

A **Thread Map** can be a short note connecting your questions, sources, judgments and reasons for revising them. Before closing a conversation, ask for a portable record.

```text
$r5i Make a Thread Map I can paste into a new conversation. Keep the original
question, source locations, current findings, reasons for revisions and next step.
List the unverified claims separately.
```

Save the reply. In the next conversation, provide the note and accessible copies of the sources. Ask `$r5i Resume at the next step. First check whether the sources have changed.` The offline guide does not save your work.

To explore the controls, open `en/guide.html` in a browser. Select the flower centre for the Thread Map or a petal for an individual skill. The guide demonstrates a fictional case. Use Codex for your own material. [See three ways to hand off a record](en/continuation.md)

## License · 许可

项目采用 [MIT 许可](LICENSE)。嵌入字体保留各自的许可。The project uses the [MIT license](LICENSE). Embedded fonts retain their own licenses. [中文字体声明](zh/FONT-LICENSES.txt) · [English font notices](en/FONT-LICENSES.txt). The plum blossom uses AI-assisted artwork with an interactive gold overlay.
