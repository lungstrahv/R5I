<img align="right" src="assets/plum.png" width="128" alt="五瓣墨梅与描金花蕊 · An ink plum blossom with gold stamens">

# R5I · 五墨

*A Record in Five Inks*　·　**[v0.3.0-beta](https://github.com/lungstrahv/R5I/releases/tag/v0.3.0-beta)**

**给流体智力赋予形态**

**五墨是一套让你和 AI 一起研读、写作和复核的中英双语技能。** 你可以从一个还没想清楚的问题开始，请助手对照材料、提出解释，或写一份初稿。哪一步交给它，哪一步自己来，由你决定。

委托、研读、编排、写作和演进共用一份[<img src="assets/stamen.svg" width="24" height="24" align="center" alt=""> **脉络图谱**](zh/skills/r5i/references/thread-map.md)。它记下问题从哪句话来、判断靠哪些证据、还有什么没弄清。换个对话，带上图谱和原件，就能从上次停下的地方继续。

**这条限制是原文写的，还是我们自己加的？** 在 v0.3.0-beta 中，即使没有新材料，也可以请助手放开一条推断，试找反例，再从原件重查受影响的数字和决定。有另一份独立意见时，先各自判断，再对照分歧。脚本能核对登记过的引文、检查已记录的依赖，判断是否成立仍要回到证据。

应用也能把经验带回五墨。学生是在复述示范，还是借着提示补出了下一步？这个来自 AI 教学应用 T2AG 的问题，促成了五墨的[对话读法](zh/skills/r5i/references/dialogue.md)。T2AG 又把这套方法写进了课后复盘流程。读访谈时，也可以用它分清谁先提出了解释，谁又补上了理由。

**Give shape to fluid intelligence.**

**R5I is a set of AI skills for research, writing and review, available in English and Chinese.** Start with a question you can’t quite put into words. Ask your assistant to compare sources, suggest an explanation or draft a passage. You choose which steps to hand over and which to do yourself.

Brief, Read, Design, Write and Evolve share a [<img src="assets/stamen.svg" width="24" height="24" align="center" alt=""> **Thread Map**](en/skills/r5i/references/thread-map.md). It records what sparked a question, which evidence supports a claim and what remains open. Bring the map and the original sources to a new conversation to pick up where you left off.

**Did the source impose this restriction, or did we add it?** In v0.3.0-beta, you can revisit a claim even when the evidence hasn’t changed. Ask your assistant to set an inference aside, try a counterexample and recheck the figures and decisions that depended on it. If another reader is available, work separately before comparing disagreements. The scripts can check registered quotations and flag recorded dependencies. You still need to judge whether the evidence supports the claim.

Applications can also contribute new methods to R5I. Was a student repeating a step the tutor had demonstrated or working out the next step with a hint? That question came from T2AG, an AI tutoring app, and helped shape R5I’s [approach to reading conversations](en/skills/r5i/references/dialogue.md). T2AG has since made this approach part of its lesson reviews. In an interview, the same method can help identify who first offered an explanation and who added a reason.

[下载五墨 v0.3.0-beta · Download R5I (ZIP)](https://github.com/lungstrahv/R5I/releases/download/v0.3.0-beta/R5I-v0.3.0-beta.zip)　·　[中文用法](#中文用法)　·　[English](#english)　·　[MIT](LICENSE)

Codex · Claude Code · Antigravity · DeepSeek Harness · ChatGPT　[按平台安装](#按平台安装) / [Setup](#set-up-your-platform)

## 中文用法

[拿自己的材料试](#免安装试用)　·　[按平台安装](#按平台安装)　·　[选一项技能](#选一项技能)　·　[换个对话继续](#换个对话继续)

**写到结尾，哪一步想自己来？**

> 她把钥匙搁在桌上。门在她身后咔哒一声合上了。她不想再跟他吵了。
>
> 先别改稿。读到哪一句，你觉得故事就结束了？

假如模型选了第二句，作者也许才意识到，自己想留下关门声，让读者去猜她为什么走。接下来可以自己落笔，也可以请模型试一试。

> 试写两个结尾，都停在那声“咔哒”上。钥匙还在桌上，别替她解释。最后一句我来定。

那声“咔哒”属于这篇故事。换一篇，作者也许还想沿用这个办法，先听读感，再决定谁来动笔。

> 帮我写一句能贴到下次对话的提醒。只说我们怎么配合，钥匙和关门声留在这篇里。

[换个对话](#换个对话继续)时，作者可以随新稿附上这样一句话。

> 先说说你觉得故事在哪一句就结束了，等我请你试写时再动笔。

**几份材料，单看都说得通。放在一起，还该追问什么？**

假设月报写着“满意度从 80% 升到 90%”，问卷说明里却写着“本月起只回访续费用户”。两处放在一起，就多了一问。

> **上月也只看续费用户，满意度还升了吗？**

再假设上月的分组表显示，受访的续费用户中有 95% 满意。月报里的两个数字都没抄错。可只看受访的续费用户，满意度却**下降了 5 个百分点**。本月全体用户的满意度仍然未知。

### 免安装试用

挑一段想核对的结论，连同相关的表格、脚注或另一份记录交给助手。一句话也可以开始。

- **在聊天里试**　附上 [SKILL.md](zh/skills/r5i/SKILL.md) 和 [thread-map.md](zh/skills/r5i/references/thread-map.md)，也可以直接粘贴内容。从对话或访谈找问题时，再附上 [dialogue.md](zh/skills/r5i/references/dialogue.md)。
- **助手能读项目文件**　[下载 ZIP](https://github.com/lungstrahv/R5I/releases/download/v0.3.0-beta/R5I-v0.3.0-beta.zip) 并完整解压。把 `zh/skills/r5i/` 放进助手能读取的项目，告诉它文件夹的路径。

再附上你可以分享的原文，替换方括号里的内容，发送下面这段话。

```text
请读 [r5i 文件夹路径、附件或上文] 中的 SKILL.md 和 thread-map.md。
从对话里找问题时也请读 dialogue.md。参考页都在 references/ 下。
只在这次对话中使用五墨，不安装。读不到文件请告诉我缺哪一份。
我想弄清楚 [你的问题]。材料是 [文件名或粘贴的原文]。
先按材料回答，标出依据和位置。把几处线索放在一起，有没有容易漏掉的追问？
如果有，请指出哪几处引出了它，查到什么会改变刚才的判断。只用现有材料。
```

拿到答复，沿着追问回到原文。原文已经回答了它，还是只让人想到了它？等有了补件或更正，再试着接下去问。

> 补充一份材料［贴上新内容］。上次的问题现在能回答了吗？只改失去依据的部分，告诉我哪些判断还能保留。

**从对话找问题**　可以试问“谁先给了哪一步？对方后来重提时，自己又多做了什么？如果抽掉这一步，哪些话仍要谈？”五墨先看每个人前后在做什么，再核对提示和回应。初判留下后，用措辞和条件找遗漏。新发现要说清对谁、相对于哪一份记录是新的。长记录可用随包的 [cross.cjs](zh/skills/r5i/scripts/cross.cjs) 定位，短对话直接读。[看一段例子和运行方法](zh/skills/r5i/references/dialogue.md#可选的批量回查)

**只做 HTML 雏形**　可单独给助手[研读说明](zh/skills/close-reading/SKILL.md)和[预览检查](zh/skills/close-reading/references/audit-and-scenario-checklist.md#预览检查)。沿用现有排版，或附上、粘贴[基础样式](zh/skills/close-reading/assets/preview.css)。试着说“用这段原文和批注做一页预览，在桌面和窄屏检查图注、宽表和展开后的内容。只交雏形。”

**先看一屏效果**　附上[编排说明](zh/skills/reading-design/SKILL.md)和[出图说明](zh/skills/reading-design/references/visual-preview.md)。做新设计、试排或视觉改版时，先说清主题、结构、元素、呈现方式和细节，再出一张效果图并回看。要先选样，可说“先让我看图，暂不制作”。只评审、只改一处小问题或只要文字方案时直接做。

### 按平台安装

**选问题、补问和逐轮保存**　试着问“用途还没定，先查哪一问？什么会让你改选？”图谱页有[六个取舍角度](zh/skills/r5i/references/thread-map.md#先查哪一问)。[补问](zh/skills/r5i/references/optional.md)默认关闭，Node.js 计数工具按需使用。未启用图谱时可手记。

**启用脉络图谱后，即使只有一轮对话，助手也必须用随包的 Python 脚本 `resume.py` [建图和保存](zh/skills/r5i/references/resume.md)。** 首次用 `start` 保存首版，后续先 `read` 再 `save`。脚本未能保存时，助手应说明原因，不得手写替代。需要逐字引用时，可以[从原件取字，交付后读回核对](zh/skills/r5i/references/source-check.md)。只有获准后才把逐轮记录写入公开仓之外的私有目录。

**在本机项目里用**　从下表找到你的工具，在项目根目录创建对应目录。把 `zh/skills/` **里面的六个文件夹**完整复制进去，保留各自的 `references/`、`agents/`、五墨的 `scripts/` 和研读的 `assets/`。只想用一项，可以只复制对应文件夹。中英文技能同名，每项选一种语言，遇到同名文件夹先比较内容。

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
保留原问题、现在的结论、依据、改判原因和下一步。
把仍适用的约定和出处放在相关结论旁。谁能更改哪一项？哪些条件变了就要改判？
把值得接着问、这次还没追下去的问题和引出它的原句、位置放在一起。注明哪些还不能回答。
```

保存这段记录。下次把记录和能打开的原件一起带过去，再说 `从记录里的下一步继续，先核对材料有没有更新。` [查看三种交接写法](zh/continuation.md)

[复核旧判断](zh/skills/r5i/references/thread-map.md#复核自己用过的前提)时，试问“上次只留下合计，这次能查清少算了多少。我们还知道当时具体漏了哪几项吗？”

**随包读本**　解压后用浏览器打开 [zh/guide.html](zh/guide.html)，在“脉络图谱”里选“补入首花簿”，再点“带走这份记录”。把记录贴给助手，试试临时换个树号、正式采用更正，或只撤回凭封面认树的推断。

用途还没定，可以接着问“先查哪一问？和另一条方向比，什么结果会让你改选？”想再多看一处，等答完再请它“挑个容易略过的细节，对照结论所靠的前提。没有新问题就停。”

## English

[Try your own sources](#try-your-own-material-without-installing) · [Set up your platform](#set-up-your-platform) · [Choose a skill](#choose-a-skill) · [Resume later](#continue-in-a-new-conversation)

**Who writes the last line?**

> She left her key on the table. The door clicked shut behind her. She couldn’t face another argument with him.
>
> Hold off on edits. Which sentence felt like the end of the story?

Suppose the assistant picks the second sentence. The writer may realize they want readers to hear the door close and wonder why she left. They could write the ending themselves or ask for help.

> Draft two endings that stop at the click of the door. Leave the key on the table and her reasons unstated. I’ll choose the final line.

The click of the door belongs to this story. What the writer might carry into the next one is the habit of asking for a reader’s reaction before deciding who writes.

> Sum up how we worked together in one sentence I can paste into my next chat. Leave the key and the sound of the door in this story.

In a [new conversation](#continue-in-a-new-conversation), the writer can send this note along with the next draft.

> Tell me which sentence feels like the end of the story, then wait until I ask before rewriting anything.

**What question comes into focus when you read the sources together?**

Suppose a report says satisfaction rose from 80% to 90%. A footnote on the survey says that starting this month, only customers who renewed were contacted.

> **Did satisfaction rise among renewing customers?**

Now suppose last month’s breakdown shows 95% satisfaction among respondents who renewed. Both figures in the report are accurate, yet satisfaction among renewing respondents **fell by 5 percentage points**. This month’s figure for all customers is still unknown.

### Try your own material without installing

Choose a claim you want to check. Include a table, footnote or second source if you have one. A single sentence is enough to start.

- **In a chat app**, attach [SKILL.md](en/skills/r5i/SKILL.md) and [thread-map.md](en/skills/r5i/references/thread-map.md) or paste their contents. For questions arising from a conversation or interview, include [dialogue.md](en/skills/r5i/references/dialogue.md).
- **If your assistant reads local files**, [download the ZIP](https://github.com/lungstrahv/R5I/releases/download/v0.3.0-beta/R5I-v0.3.0-beta.zip) and extract it. Put the `en/skills/r5i/` folder in a project it can access and give it the folder path.

Attach your source or paste the passage. Replace the brackets in this prompt.

```text
Read SKILL.md and thread-map.md from [folder, attachments or pasted text].
For questions arising from a conversation, also read dialogue.md. Look under references/ for both reference files.
Use R5I for this conversation only. Do not install anything. Tell me if a file is missing.
My question is [question]. My source is [filename or pasted passage].
Answer first and show where the evidence is. Read the clues together.
Is there a question I might have missed? If so, show which passages raised it
and what finding would change the answer. Use only the material provided.
```

Follow a question back to the source. Does the passage answer it or just raise it? When a correction or another source arrives, try this follow-up.

> Here is an update [paste it here]. Can we answer the open question now? Revise only what has lost support and tell me which findings still hold.

**Reading a conversation** — Try “Who supplied each step first? When the other person came back to it, what did they add? Which parts of the discussion would still be necessary without that step?” R5I follows each person across turns, then checks prompts and replies. It keeps a first reading and tests it against wording and conditions. What counts as new depends on whose answer or which record you compare it with. Read short exchanges directly. For longer transcripts, [cross.cjs](en/skills/r5i/scripts/cross.cjs) can locate passages to compare. [See an example and commands](en/skills/r5i/references/dialogue.md#optional-checks-for-longer-transcripts)

**For an HTML preview alone**, provide the [Read instructions](en/skills/close-reading/SKILL.md) and [preview checks](en/skills/close-reading/references/audit-and-scenario-checklist.md#preview-checks). Reuse a suitable layout or attach or paste the [starter CSS](en/skills/close-reading/assets/preview.css). Try “Make a one-page preview with this passage and its notes. Check the captions, wide table and expanded content on desktop and narrow screens. Stop at the preview.”

**For a first look at a design**, provide the [Design instructions](en/skills/reading-design/SKILL.md) and [mockup guide](en/skills/reading-design/references/visual-preview.md). For new designs, layout trials and visual redesigns, the assistant describes the subject, structure, elements, presentation and details, then shows and checks one mockup. To choose a direction first, say “Show me the image and wait before building.” A review, small fix or text-only plan can proceed directly.

### Set up your platform

**Choosing a question and keeping a record** — Try “My purpose is still open. What should I check first? What would change your choice?” The map offers [six considerations](en/skills/r5i/references/thread-map.md#which-question-comes-first). The [extra question](en/skills/r5i/references/optional.md) is off by default. Word counts with Node.js are optional. You can keep personal notes without enabling the map.

**When the Thread Map is enabled, the assistant must use the bundled Python script `resume.py` to [create and save the map](en/skills/r5i/references/resume.md), even for a single turn.** Use `start` for the first version and `read` and `save` on later turns. If the script cannot save the map, explain why. Never substitute a handwritten file. For verbatim passages, [import the original and check the delivered file](en/skills/r5i/references/source-check.md). Save versions only with permission in a private directory outside public repositories.

**Local projects** — Create the directory for your tool at the project root. Copy the **six folders inside** `en/skills/` into it, keeping `references/`, `agents/`, R5I’s `scripts/` and the `assets/` folder inside `close-reading`. For a single skill, copy just its folder. Choose one language per skill and compare existing copies before replacing anything.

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
question, evidence, current findings, reasons for revisions and next step.
Keep standing agreements and their sources beside the decisions they govern.
Who can change what? Which changes would call for a different decision?
Keep each promising side question with the passage and location that prompted it.
Mark what remains unanswered.
```

Save the reply. In a new conversation, provide the note and accessible copies of the sources. Ask `Resume at the next step. First check whether the sources have changed.` [See three ways to hand off a record](en/continuation.md)

When you [revisit a claim](en/skills/r5i/references/thread-map.md#recheck-a-premise-you-used), try asking “The old notes only give a total. We know how far off it was. Can we tell which entries were missed?”

**Included guide** — Extract the ZIP and open [en/guide.html](en/guide.html) in a browser. In the Thread Map, select “Add the log” and then “Take the record with you”. Paste the note into your chat. Try a change of tree ID, adopt a correction or withdraw just the inference from the cover.

Still deciding how to use the findings? Ask “Which question would you check first? Compare it with another direction. What result would change your choice?” For an optional follow-up, wait for the answer, then ask “Pair an easily missed detail with a premise behind the conclusion. Stop if that raises no new question.”

## License · 许可

项目采用 [MIT 许可](LICENSE)。嵌入字体保留各自的许可。The project uses the [MIT license](LICENSE). Embedded fonts retain their own licenses. [中文字体声明](zh/FONT-LICENSES.txt) · [English font notices](en/FONT-LICENSES.txt). The plum blossom uses AI-assisted artwork with an interactive gold overlay.
