# 原话怎么核

逐字复述、保存原话或交付直接引文时，用[原文核对程序](../scripts/source_check.py)从获准原件取字。由用户的选择、宿主任务或导入方在看成稿前定范围。程序不看模型的把握，也不把先前答复当原件。概括、翻译和解释单列。只核其中明确引用的部分。

## 从原件到交付

下面是虚构的展厅通知。只交付引文且未启用图谱时可以跳过建图。脚本只需 Python 3.9+ 标准库。在获准的私有目录操作，把命令中的 `r5i` 换成实际技能目录。没有保存授权就不写文件。拿不到原件、只有图片或无法运行程序时，只说明能核实的部分，其余标为待核。

1. 由资料提供方把原始通知按原字节放在专用目录 `hall.sources/`，文件名 `notice.txt`。本例全文是“周五下午开放。”，不含引号或末尾换行。真实任务从选定文件或可信导出直接取得，不能让回答者依记忆重抄。
2. 在同一目录保存 `selection.json`，只指定出处和范围。这里默认取全文。执行 `lock` 生成清单。程序读取原件并固定版本，拒绝重名覆盖。

```json
{"quotes":{"notice":{"file":"notice.txt","who":"展厅"}}}
```

```sh
python -B -X utf8 r5i/scripts/source_check.py lock hall.sources/selection.json hall.sources/v1.json
```

3. 要把这一条记入图谱，把下列内容存为 `start.json`。回答者写判断，原话交给程序填。若 `notice` 已填了 `text`，程序逐字核对。即使漏掉 `source` 标志，清单要求的条目也不能整条漏掉。

```json
{"mode":"start","why":"核实开放通知","add":{"notice":{"source":true},"day":{"text":"何时开放？","now":"周五下午。","needs":["notice"]},"ask":{"text":"当晚开放吗？","via":["notice"]}}}
```

```sh
python -B -X utf8 r5i/scripts/resume.py hall start < start.json
python -B -X utf8 r5i/scripts/resume.py hall audit
```

PowerShell 的 `start` 写法见[逐轮接续](resume.md)。图名为 `hall` 时，`start` 自动查 `hall.sources/v1.json`。以后在第 N 版增引原话，先为该批新条目生成 `hall.sources/vN.json`，再照常 `read` 和 `save`。已有原话会重新核对。清单要与这轮预定的条目一一对应。试算只在试算页保留，采用时按新版本重新登记。

4. 输出一份直接引文。加上 `--map hall` 同时核对图中在用的出处。仅凭独立清单出稿时省去这个参数。`write` 创建新文件、回读实际字节并再查原件。转交前、改稿后或已有文件时，用 `check` 检查最终文件。

```sh
python -B -X utf8 r5i/scripts/source_check.py write hall.sources/v1.json reply.txt --map hall
python -B -X utf8 r5i/scripts/source_check.py check hall.sources/v1.json reply.txt --map hall
```

## 短引、对话和多处引用

- 只摘“周五”时，在通知的选择对象里加 `"mode":"span","start":0,"end":2`。范围按 Unicode 码点从零起算，含开头、不含末端。空白、标点、大小写、换行和组合字符都参与核对。全文不能事后改成短引。
- 对话用 UTF-8 JSON 数组。下面按消息编号和轮次定位一段原始请求。实际只用获准的消息，确保编号唯一。角色和轮次必须相符，发言人取自 `author`，缺省时只标角色。普通文本的 `who` 来自可信选择方，程序不能证明身份。若只选消息全文，省去 `mode` 和位置。明确复述范围可以用 `exact`，与简单复述指令冲突时先核实。

```json
[{"id":"m1","turn":"t1","role":"user","author":"方","text":"复述 周五下午开放。"}]
```

```json
{"quotes":{"line":{"file":"messages.json","message":"m1","turn":"t1","role":"user","mode":"exact","start":3,"end":10}}}
```

- 正文、脚注或多处引用可另建交付清单。在 `quotes` 同级加 `"template":"draft.txt"`。将常规文字写入模板，在每个引文位置放 `{{notice}}`，需要原件署名时用 `{{@notice}}`。按清单顺序每个短名用一次，多段各取一个短名。模板另行固定。漏引、串序、改动模板要重新核实。模板中的其他引号只产生 `review_hints` 提示，不授予原文核对资格。模板里自行填写的人名、解释和断言都得另外核实。

## 发现差异后

**旧图后来拿到了原件。** 在图目录外按原条目短名准备独立清单，再运行 `python -B -X utf8 r5i/scripts/source_check.py compare-map hall.sources/v1.json hall`。程序只读比较清单所选条目的 `text`，输出首差和复查范围。`no_historical_binding` 表示当初没登记出处，即使字面吻合也无法补证历史署名。命令不改旧图，不补写回执。

- `verify` 只验保存历史。`audit` 只读回查当前有效的已登记原件。没有登记的旧图可照旧接续，未登记条目在 `unbound` 中列出。只读时不用会写回执的 `read`。
- 首差位置从 1 起算，列出双方码点。只有交付稿有误时，改稿再核。若原件和记录不合，按 `impact.review` 复查沿 `needs` 找到的判断。`prompts` 是另行保留的问题，`unaffected` 未发现依赖，仍须注意漏记的联系。范围或版本不明先标待核。
- 需要更正已采用的原话，先核实新原件并按新短名登记。原句不动，在正式 `update` 的 `edit` 中给旧条目填 `"withdrawn":"撤用理由"`。移除下游对它的依赖，改接新依据或撤回结论。受影响但不变的旧条目在 `review` 逐项说明。原件只是缺失时先找回，不能擅自撤用。
- `check`、`write` 和 `audit` 成功返回 0，成稿不同返回 1，待核返回 2。没有有效登记的 `audit` 返回 3。图谱写入失败不产生成功版本。仅当结果通过并且成稿未再变化，才能交付对应的逐字片段。

有获准的两组消息导出时，可用 `python -B -X utf8 r5i/scripts/source_check.py scan users.json replies.json` 对照用户与助手的同轮消息。每轮每侧至多一条，各自有独立的消息编号。扫描仅提示可能的漏抄，可能误报或漏报。脚本没有接管宿主聊天发送。

**保管范围。** 原件、清单、模板与图谱都是明文，只置于专用私有目录，不随技能、公开仓或自动同步分发。选区与清单由可信一方保管，避免由答复方重定。源文件和模板只用同目录普通文件名，限 UTF-8，不能用链接。迁移时一并保留关联的 `.sources` 目录。保留原件摘要能识别版本变化，不能证明第一次选对了原件，更不能证明理解正确。
