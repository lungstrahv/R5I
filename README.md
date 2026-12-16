<p align="center"><img src="assets/plum.png" width="240" alt="五瓣墨梅与描金花蕊 · A five-petalled ink plum blossom with gold stamens"></p>

# R5I · 五墨

*A Record in Five Inks*

[下载中英文试用包 · Download the bilingual beta](https://github.com/lungstrahv/R5I/releases/download/v0.1.0-beta/R5I-v0.1.0-beta.zip) · [English](#english) · [MIT](LICENSE)

**一处更正，哪些话得改？**

院刊说，甲树今年的第一朵花比去年早开了七天。编辑手里有一张盛花图和两行首花记录。园丁刚来电话，说那两行都记在乙树名下。

五墨让五项技能共用一份**脉络图谱**。从原句找回材料，从更正找到需要重看的判断。在这个虚构例子里，甲树盛花早了七天，仍有图为证。甲树第一朵花早了几天，又成了一个待查的问题。

## 试一遍

1. 下载并解压整个文件夹，在浏览器打开 `zh/guide.html`。手册可离线使用。保留相邻的 `zh`、`en` 文件夹，随时可以换语言。
2. 点花心或任一根金线，选择「补入首花簿」，再选「更正树号」。把「给院刊写一句」换成「核甲树首花」，看看同一份记录怎样交给不同的人。
3. 在「下次从哪儿接着查」复制当前记录，带进新对话。也可直接读[三种交接写法](zh/continuation.md)。页面展示预先写好的示例，自己的研究记录由你保存。

## 在 Codex 里用

把 `zh/skills/` 下的六个文件夹复制到项目根目录的 `.agents/skills/`，让入口位于 `.agents/skills/r5i/SKILL.md`。切勿覆盖已有修改。中英文版调用名相同，选一种即可。打开新对话，试着输入下面这段话。也可以只取一瓣，单独复制它的文件夹。[Codex 技能说明](https://developers.openai.com/codex/skills/)

> 用 $r5i 接着查。图 1 记甲树八成花开，去年 3 月 16 日，今年 3 月 9 日。首花簿记去年 3 月 5 日，今年 3 月 4 日。园丁更正，两行首花记录都属于乙树。哪一句还能发？请用 $task-brief 给档案室写一份只查甲树首花的委托，写完就停。

| 入口 | 调用名 | 从哪里读起 | English |
|---|---|---|---|
| 五墨 | `$r5i` | [接续脉络图谱](zh/skills/r5i/SKILL.md) | [Thread Map](en/skills/r5i/SKILL.md) |
| 委托 | `$task-brief` | [整理可交办的任务](zh/skills/task-brief/SKILL.md) | [Brief](en/skills/task-brief/SKILL.md) |
| 研读 | `$close-reading` | [比较证据和解释](zh/skills/close-reading/SKILL.md) | [Read](en/skills/close-reading/SKILL.md) |
| 编排 | `$reading-design` | [安排图文与回查路径](zh/skills/reading-design/SKILL.md) | [Design](en/skills/reading-design/SKILL.md) |
| 写作 | `$write-and-revise` | [从笔记起草或改写](zh/skills/write-and-revise/SKILL.md) | [Write](en/skills/write-and-revise/SKILL.md) |
| 演进 | `$skill-maintenance` | [检验做法能否复用](zh/skills/skill-maintenance/SKILL.md) | [Evolve](en/skills/skill-maintenance/SKILL.md) |

## English

**When a source changes, which claims need another look?**

A garden bulletin says the first flower on tree A opened seven days earlier this year. The editor has a full-bloom chart and two entries in a first-flower log. The gardener calls. Both log entries belong to B.

Five skills share a **Thread Map**. Follow a sentence back to its sources or start at a correction and see which conclusions depend on it. In this fictional example, the chart still supports seven days for full bloom on A. The question about its first flower reopens.

1. Extract the full [beta archive](https://github.com/lungstrahv/R5I/releases/download/v0.1.0-beta/R5I-v0.1.0-beta.zip) and open `en/guide.html` in a browser. Keep the two language folders together. The guide works offline.
2. Select the centre or a gold filament. Add the log, correct its label and switch between writing for the bulletin and checking A’s first flower. Copy the current note or read [three ways to hand it on](en/continuation.md). The examples are prepared. Save your own notes separately.
3. In a Codex project, copy the six folders inside `en/skills/` into `.agents/skills/` at the project root. Check for `.agents/skills/r5i/SKILL.md`. Choose one language per skill and preserve existing edits. You can also use a single petal on its own. See [Codex skills](https://developers.openai.com/codex/skills/).

Try this in a new conversation with the skills available.

> Use $r5i. Figure 1 gives 80% bloom on A on March 16 last year and March 9 this year. The first-flower log gives March 5 and March 4 respectively. The gardener confirms that both entries belong to B. What can we still publish? Use $task-brief to ask the archivist for A’s first-flower records only. Stop at the brief.

## License · 许可

[MIT](LICENSE) covers the project. The embedded font subsets retain their own licenses. See [中文字体声明](zh/FONT-LICENSES.txt) and [English font notices](en/FONT-LICENSES.txt). The ink blossom uses AI-assisted artwork with an interactive gold overlay.
