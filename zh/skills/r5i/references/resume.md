# 逐轮接续

继续同一问题，每轮先读实际留下的上一版。从对应原问回到证据和未决处，再看本轮改变了什么。[脉络图谱](thread-map.md)说明哪些联系要重查。换题另起。普通单次问答和纯传话不建档。

**先确定能否写入。** 用户要求逐轮保存或项目已有约定，才在获准的私有目录留版本。同一项研究共用一张图，另起研究另用目录，放在技能包和公开仓之外。只留必要材料，输入、回执和图谱均为明文。不要提交、上传或自动同步。获准存图不代表获准执行其中的提议。

- **只读时**，直接看最新一版的 `map.md` 和原件。`read` 会写回执，不能用。工具可用时，`verify` 只核对，不写文件。
- **没有脚本或写入权限时**，在答复里按需给一段可带走的记录，含来源与版本、原问、当前判断与依据、本轮变化或沿用、试算和缺口。说明哪些没有存档或无法验证。找不到上版就指出缺口，不能用回忆补写。
- **可写时**，每轮先 `read`，看完原图再工作，答复前把实际变化合成一次 `save`。没有实质变化也可明确沿用。首轮没有上版才用 `start`。已有普通笔记就先读原件，保留原话和位置，注明从哪一版转录，不补造旧回执。

## 用一张虚构的图试四轮

[resume.py](../scripts/resume.py) 只用 Python 3.9+ 标准库。在获准的私有工作区，把下文四段 JSON 分别存为 UTF-8 的 `start.json`、`trial.json`、`carry.json`、`update.json`。命令里的 `r5i` 换成实际技能目录，`garden-map` 换成新的图目录。路径有空格时加引号。

**第一轮建图。** `start.json` 只用图和簿。原问、记录和判断的原文放在 `text`，当前认识放在 `now`。`needs` 列出依据，`via` 记问题由何处引出。每个独立问题各有短名。

```json
{
  "mode": "start",
  "why": "院刊给出图 1 和首花簿。",
  "add": {
    "chart": {"text": "图 1，甲树约八成花开，去年 3 月 16 日，今年 3 月 9 日。"},
    "log": {"text": "首花簿封面写甲，去年 3 月 5 日，今年 3 月 4 日。"},
    "tree": {
      "text": "两年首花都属甲吗？",
      "now": "按封面暂认作甲。",
      "needs": ["log"]
    },
    "gap": {
      "text": "甲树从首花到盛花有几天？",
      "now": "暂算去年 11 天，今年 5 天。",
      "needs": ["tree", "chart", "log"]
    },
    "early": {
      "text": "甲树至少有一个花期提前吗？",
      "now": "是。两阶段任一提前就足够。",
      "needs": ["tree", "log", "chart"]
    },
    "claim": {
      "text": "这本簿能证明甲树首花早七天吗？",
      "now": "不能。",
      "needs": ["tree", "log"]
    },
    "who": {
      "text": "谁记了首花？",
      "via": ["tree"]
    }
  }
}
```

**第二轮只试。** `trial.json` 试换树号。`early` 仍成立，依据只剩图 1，所以要改 `needs`。`claim` 仍要对照树号和簿，答案仍是“不能”，在 `review` 说明。`who` 由树号问题引出，答案并不依赖树号。

```json
{
  "mode": "trial",
  "why": "只试两年都记乙。",
  "focus": "tree",
  "quote": "两年首花都属甲吗？",
  "edit": {
    "tree": {
      "now": "假设两年都属乙。",
      "needs": []
    },
    "gap": {
      "now": "若两年都属乙，甲树的间隔未知。"
    },
    "early": {
      "now": "图 1 独立证明甲树盛花早七天。",
      "needs": ["chart"]
    }
  },
  "review": {
    "claim": "若两行属乙，簿中就没有甲的首花日期。"
  }
}
```

**第三轮沿用。** `carry.json` 仍从暂认甲的有效图接起。试算保留在原页，下一版可从索引找回。

```json
{
  "mode": "carry",
  "why": "再看上轮，暂不采用。",
  "focus": "tree",
  "quote": "两年首花都属甲吗？"
}
```

**第四轮正式采用。** `update.json` 以新增的更正条为据。先读最新图和相关试算，再按最新条件重查，不能直接把试算当证据。

```json
{
  "mode": "update",
  "why": "院刊确认采用园丁更正条。",
  "focus": "tree",
  "quote": "两年首花都属甲吗？",
  "add": {
    "note": {
      "text": "园丁更正条，两年首花都属乙，日期不变。",
      "via": ["log"]
    }
  },
  "edit": {
    "tree": {
      "now": "两年都属乙。",
      "needs": ["note"]
    },
    "gap": {
      "now": "缺甲树的首花日期，间隔未知。"
    },
    "early": {
      "now": "图 1 独立证明甲树盛花早七天。",
      "needs": ["chart"]
    }
  },
  "review": {
    "claim": "簿中两行都属乙，无法证明甲的首花提前。"
  }
}
```

在支持输入重定向的终端逐行运行。每次 `read` 先看输出，再把紧随其后的 `TICKET` 替换成刚拿到的回执。

```sh
python -B -X utf8 r5i/scripts/resume.py garden-map start < start.json
python -B -X utf8 r5i/scripts/resume.py garden-map read
python -B -X utf8 r5i/scripts/resume.py garden-map save TICKET < trial.json
python -B -X utf8 r5i/scripts/resume.py garden-map read
python -B -X utf8 r5i/scripts/resume.py garden-map save TICKET < carry.json
python -B -X utf8 r5i/scripts/resume.py garden-map read
python -B -X utf8 r5i/scripts/resume.py garden-map save TICKET < update.json
python -B -X utf8 r5i/scripts/resume.py garden-map verify --rounds 4
```

PowerShell 用下面的管道替换带 `<` 的写入行。后两次保存分别换文件名和新回执。`read` 和 `verify` 的写法不变。

```powershell
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
Get-Content -Raw -Encoding UTF8 start.json | python -B -X utf8 r5i/scripts/resume.py garden-map start
Get-Content -Raw -Encoding UTF8 trial.json | python -B -X utf8 r5i/scripts/resume.py garden-map save TICKET
```

## 写自己的记录

**哪些条件以后还要用？** `why` 交代这一轮的来由。每版开头只显示当轮来由，先前的试算另有索引。长期有效的条件或分工应写进相关条目，或用 `add` 另记原话和出处。某个判断确实依赖它时，再用 `needs` 连上。最新版没写清的，沿上轮链接回查原件，找不到就说明缺口。

- 每轮 `why` 留触发语或来源。首版以后，`focus` 指向上一版有效条目，`quote` 逐字引用它的 `text` 或 `now`，取至少四个字符或整句。文字字段用非空单行。短名可用文字、数字、点、横线和下划线。
- `add` 只增新条目。`edit` 只能改 `now` 和 `needs`。保留原话和来路，更正另加。撤一步推断就查这一步及其下游，独立证据和原问仍在。沿改动前后的 `needs` 逐层检查，改动的条目写入 `edit`。`review` 只列受影响但无需修改的旧条目，逐项说明理由。未受影响的条目留在原处即可。联合、择一和未知要写明。工具无法判断理由是否成立或联系是否漏写。
- `trial` 自动退出，包括仅在试算中新添的问题。要继续或采用其中一部分，先从相应原页找回，再在最新有效图上重查。`carry` 不改图。`update` 只带入获准的变化。
- 每次成功写入新增一版，输出 `vN/map.md` 和指纹。一起保留各版的 `event.json`、`map.md`、`sha256` 和根目录的 `reads/`。回执失效就重读合并，漏检就补查。保存失败先确认目录现状，不能声称已保存。断档或损坏时恢复原件，不另建同名图绕过检查。
- 迁移时连空的 `reads/` 一起复制。若已独立确认只有首版且原目录为空，只因迁移漏带了空目录，获准写入后可补回空的 `reads/`，再对照留存的首版指纹复核。其他情况要找回原件，不能补造回执。
- 用 `verify --rounds N --head HASH` 对照独立统计的轮数和上次写入时另存的指纹。只查现存文件看不出末尾整版丢失。核对通过只说明已写记录一致，无法证明每轮都曾保存、读者真正理解原文或推断正确。
