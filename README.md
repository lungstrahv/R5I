<img align="right" src="assets/plum.png" width="128" alt="五瓣墨梅与描金花蕊 · An ink plum blossom with gold stamens">

# R5I · 五墨

*A Record in Five Inks*

**五墨是一组可以搭配使用的 AI 技能。** 你可以从一句疑问、一份文件或一堆笔记开始。五墨把问题、原文和判断记在一份脉络图谱里。写稿时能回到出处，材料有更正时能找到需要改的句子。

**R5I is a collection of AI skills for reading and writing from sources.** Start with a question, a document or a folder of notes. A shared Thread Map connects claims to passages so you can check a draft and see which sentences need revising when a source changes.

[下载双语包 · Download ZIP](https://github.com/lungstrahv/R5I/archive/refs/heads/main.zip)　·　[中文用法](#中文用法)　·　[English](#english)　·　[MIT](LICENSE)

Codex · Claude Code · Antigravity · DeepSeek Harness · ChatGPT　[按平台安装](#按平台安装) / [Setup](#set-up-your-platform)

## 中文用法

[按平台安装](#按平台安装)　·　[选一项技能](#选一项技能)　·　[换个对话继续](#换个对话继续)

### 免安装试用

[下载 ZIP](https://github.com/lungstrahv/R5I/archive/refs/heads/main.zip) 并完整解压。打开 `zh/skills/r5i/`，先用自己的一小段材料试试。

- **助手能读项目文件**　把 `r5i` 文件夹放进它能读取的项目，告诉它文件夹的路径。
- **助手只能收附件**　附上这个文件夹里的 [SKILL.md](zh/skills/r5i/SKILL.md) 和 [references/thread-map.md](zh/skills/r5i/references/thread-map.md)。如果不支持附件，可以把两份文件的文字粘贴到对话里。

再附上你可以分享的原文，替换方括号里的内容，发送下面这段话。

```text
请读 [r5i 文件夹路径，或填“见附件”] 中的 SKILL.md 和 references/thread-map.md。
只在这次对话中使用五墨，不安装。读不到文件请告诉我缺哪一份。
我想弄清楚 [你的问题]。材料是 [文件名或粘贴的原文]。
请先回答问题，再列出支持答案的原句和位置，最后指出还缺什么证据。
```

拿到答复后，挑一句结论，按给出的页码、小标题或段落回到原文。看看原文说的是谁、什么时间、在什么条件下成立。

### 按平台安装

**在本机项目里用**　从下表找到你的工具，在项目根目录创建对应目录。把 `zh/skills/` **里面的六个文件夹**完整复制进去，保留各自的 `references/` 和 `agents/`。只想用一项，可以只复制对应文件夹。中英文技能同名，每项选一种语言，遇到同名文件夹先比较内容。

**在 ChatGPT 里用**　直接看表中 ChatGPT 一行。账号没有 Skills 入口时，可按上面的[免安装用法](#免安装试用)试用。

| 平台与官方说明 | 文件放在哪里 | 怎么开始 |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | 打开项目，新建对话，输入 `$r5i`。CLI 或 IDE 里也可用 `/skills` 查找。 |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | 在项目里启动 Claude Code，输入 `/r5i`。 |
| [Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills/` | 在 App 或 CLI 里输入 `/r5i`。 |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/subsystems/skills.md) | `.agents/skills/` 或 `.dsh/skills/` | 在项目根目录启动 `dsh`，说“请使用 r5i”。同名时 `.dsh/skills/` 优先。 |
| [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | Skills → Add → Upload from your computer | 检查内容后，按界面提示逐项上传，先加 `r5i`。输入 `@` 选择技能，再附上材料。 |

**检查安装位置**　例如在 Claude Code 项目中，应能直接打开 `.claude/skills/r5i/SKILL.md`。如果路径里多了一层 `zh/skills/`，把里面的技能文件夹移到上表所列目录。Codex、Antigravity 和 DeepSeek Harness 在同一项目里可以共用一份 `.agents/skills/`。

选中 `r5i` 后，把自己的文件和问题交给它。

```text
请读 [文件名]，帮我回答 [问题]。我要给 [读者] 写一份 [交付物]。
先核对关键说法，列出出处和仍有分歧的地方。等我确认后再写正文。
```

> 中英文各六项技能已在 Codex CLI 验证识别，在 DeepSeek Harness 的本地加载器验证识别和参考页读取。Claude Code、Antigravity 和 ChatGPT 的步骤依据上表中的官方文档整理，尚未逐一实测。检查范围不包括模型回答质量。

### 选一项技能

需要几步配合时选 `r5i`。只做一步时，按上表的方式选择左栏的技能名，再发右栏的任务。读本中出现的 `$close-reading` 是 Codex 写法，在 Claude Code 中用 `/close-reading`，在 ChatGPT 中输入 `@` 后选择 `close-reading`。

| 技能与调用名 | 可以这样说 |
| --- | --- |
| [五墨](zh/skills/r5i/SKILL.md) · `r5i` | `对照这份新材料和上次的记录。哪些结论要改，哪些仍成立？` |
| [委托](zh/skills/task-brief/SKILL.md) · `task-brief` | `把上面的讨论整理成一份能直接发给同事的任务说明，写清交付物、限制和验收办法。` |
| [研读](zh/skills/close-reading/SKILL.md) · `close-reading` | `对照这两份资料，指出它们对同一问题的分歧，分别附上原句和出处。` |
| [编排](zh/skills/reading-design/SKILL.md) · `reading-design` | `检查这份读本。读者从结论能找到图表吗？查完能回到原句吗？先指出最难走的地方。` |
| [写作](zh/skills/write-and-revise/SKILL.md) · `write-and-revise` | `把这些笔记写成给 [读者] 看的 [文体]。保留我的口吻，标出还需核实的地方。` |
| [演进](zh/skills/skill-maintenance/SKILL.md) · `skill-maintenance` | `对照原任务和这次答复，找出最值得改的一步，设计一个新任务检验改法。先不要改技能文件。` |

### 换个对话继续

结束前，选中 `r5i`，请它留下这次判断的来龙去脉。

```text
请把这次讨论整理成一份能粘贴到新对话的脉络图谱。
保留原问题、原文位置、现在的结论、改判原因和下一步。把还没核实的单独列出。
```

保存这段记录。下次把记录和能打开的原件一起带过去，再说 `从记录里的下一步继续，先核对材料有没有更新。` [查看三种交接写法](zh/continuation.md)

**离线读本**　用浏览器打开解压后的 `zh/guide.html`。点花心看图谱，点花瓣看单项技能。读本用虚构案例演示操作。处理自己的材料或保存研究记录时，请回到你选用的助手。

## English

[Set up your platform](#set-up-your-platform) · [Choose a skill](#choose-a-skill) · [Resume later](#continue-in-a-new-conversation)

### Try your own material without installing

[Download the ZIP](https://github.com/lungstrahv/R5I/archive/refs/heads/main.zip) and extract it. Open `en/skills/r5i/` and choose a short passage you can share.

- **If your assistant reads local files**, put the `r5i` folder in a project it can access and give it the folder path.
- **If you use a chat app**, attach [SKILL.md](en/skills/r5i/SKILL.md) and [references/thread-map.md](en/skills/r5i/references/thread-map.md) from that folder. You can also paste the contents of both files into the conversation.

Attach your source or paste the passage. Replace the brackets in this prompt.

```text
Read SKILL.md and references/thread-map.md from [r5i folder path or “the attachments”].
Use R5I for this conversation only. Do not install anything. Tell me if a file is missing.
My question is [question]. My source is [filename or pasted passage].
Give me the answer the evidence supports, quote the relevant lines with their
locations and tell me what is still missing.
```

Pick one claim in the reply and follow its page, heading or paragraph back to the source. Check the subject, time period and conditions.

### Set up your platform

**Local projects** — Create the directory for your tool at the project root. Copy the **six folders inside** `en/skills/` into it, keeping their `references/` and `agents/` subfolders. For a single skill, copy just its folder. Choose one language per skill and compare existing copies before replacing anything.

**ChatGPT** — Go straight to the ChatGPT row. If you do not see Skills in your account, use the [no-install instructions](#try-your-own-material-without-installing).

| Platform and official docs | Where to put the skills | How to start |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | Open the project and type `$r5i` in a new chat. Use `/skills` to browse in the CLI or IDE. |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | Start Claude Code in your project and type `/r5i`. |
| [Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills/` | Type `/r5i` in the App or CLI. |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/subsystems/skills.md) | `.agents/skills/` or `.dsh/skills/` | Start `dsh` at the project root and ask it to use r5i. The copy under `.dsh/skills/` takes priority. |
| [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | Skills → Add → Upload from your computer | Review the files. Follow the prompts to add one skill at a time, starting with `r5i`. Type `@` to select it and attach your source. |

**Check the path** — In Claude Code, for example, you should have `.claude/skills/r5i/SKILL.md`. If you see an extra `en/skills/` in that path, move the individual skill folders directly into the directory in the table. Codex, Antigravity and DeepSeek Harness can share one copy under `.agents/skills/` in the same project.

Select `r5i`, provide your material and describe the task.

```text
Read [filename] to help me answer [question]. I need a [deliverable] for [audience].
Check the main claims first. Show me the sources and any disagreements.
Wait for my review before drafting.
```

> We verified discovery of all six skills in each language in the Codex CLI and checked discovery and reference loading with the DeepSeek Harness filesystem provider. The Claude Code, Antigravity and ChatGPT instructions follow the linked documentation and have not been tested here. These checks do not measure answer quality.

### Choose a skill

Select `r5i` to combine tasks, or choose a single skill below and send the prompt alongside it. The guide uses Codex notation such as `$close-reading`. In Claude Code, type `/close-reading`. In ChatGPT, type `@` and select `close-reading`.

| Skill and ID | Try this |
| --- | --- |
| [R5I](en/skills/r5i/SKILL.md) · `r5i` | `Compare this new source with my previous notes. Which conclusions change and which still hold?` |
| [Brief](en/skills/task-brief/SKILL.md) · `task-brief` | `Turn this discussion into a brief for a colleague. Include the deliverable, constraints and how to check the result.` |
| [Read](en/skills/close-reading/SKILL.md) · `close-reading` | `Where do these two sources disagree? Quote each passage and give its location.` |
| [Design](en/skills/reading-design/SKILL.md) · `reading-design` | `Follow a claim to its chart and back to the original sentence. Where might a reader get lost?` |
| [Write](en/skills/write-and-revise/SKILL.md) · `write-and-revise` | `Turn these notes into a [format] for [audience]. Keep my voice and flag anything that needs checking.` |
| [Evolve](en/skills/skill-maintenance/SKILL.md) · `skill-maintenance` | `Compare my request with the reply. Pick one improvement and design a fresh task to test it. Leave the skill files unchanged.` |

### Continue in a new conversation

Before closing a conversation, select `r5i` and ask for a portable record.

```text
Make a Thread Map I can paste into a new conversation. Keep the original
question, source locations, current findings, reasons for revisions and next step.
List the unverified claims separately.
```

Save the reply. In a new conversation, provide the note and accessible copies of the sources. Ask `Resume at the next step. First check whether the sources have changed.` [See three ways to hand off a record](en/continuation.md)

**Offline guide** — Open `en/guide.html` in a browser. Select the flower centre for the Thread Map or a petal for a single skill. The guide demonstrates a fictional case. Use your chosen assistant to work on your own material and save the record.

## License · 许可

项目采用 [MIT 许可](LICENSE)。嵌入字体保留各自的许可。The project uses the [MIT license](LICENSE). Embedded fonts retain their own licenses. [中文字体声明](zh/FONT-LICENSES.txt) · [English font notices](en/FONT-LICENSES.txt). The plum blossom uses AI-assisted artwork with an interactive gold overlay.
