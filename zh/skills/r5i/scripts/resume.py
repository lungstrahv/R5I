"""Versioned Thread Maps. Python 3.9+, standard library. One private directory per inquiry."""
import argparse
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re
import runpy
import secrets
import sys
import tempfile


def require(ok, why):
    if not ok:
        raise ValueError(why)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf8")


def line(value):
    return isinstance(value, str) and value.strip() == value and value and "\n" not in value and "\r" not in value


def unique(pairs):
    values = dict(pairs)
    require(len(values) == len(pairs), "JSON 对象中有重复键")
    return values


@lru_cache(maxsize=1)
def sources():
    return runpy.run_path(str(Path(__file__).with_name("source_check.py")))


def validate(nodes):
    require(isinstance(nodes, dict) and nodes, "图中至少留一个可接续的片段")
    for key, node in nodes.items():
        require(re.fullmatch(r"[\w.-]+", key) and isinstance(node, dict), "条目须有稳定短名")
        literal = "source" in node
        if "withdrawn" in node:
            require(literal and line(node["withdrawn"]), "撤用原话条目时请给出理由")
        require(set(node) <= {"text", "now", "needs", "via", "source", "withdrawn"} and
                (sources()["record_ok"](key, node) if literal else line(node.get("text"))),
                key + " 缺少原问、材料或判断正文，或有未知字段")
        require("now" not in node or line(node["now"]), key + " 当前说明须为非空单行")
        for tag in ("needs", "via"):
            refs = node.get(tag, [])
            require(isinstance(refs, list) and all(isinstance(k, str) and k in nodes and k != key for k in refs),
                    key + " 的联系指向不存在或自身")
            require(len(set(refs)) == len(refs), key + " 的联系重复")

    withdrawn = {k for k, node in nodes.items() if "withdrawn" in node}
    for k, node in nodes.items():
        require(not withdrawn.intersection(node.get("needs", [])),
                k + " 须重新检查并移除已撤用的依据")


def affected(nodes, keys):
    seen = set(keys)
    while True:
        more = {k for k, n in nodes.items() if seen.intersection(n.get("needs", []))} - seen
        if not more:
            return seen
        seen.update(more)


def apply(old, change):
    require(isinstance(change, dict) and line(change.get("why")), "写明触发本轮的原话或来源")
    mode = change.get("mode")
    if not old:
        require(mode == "start" and set(change) == {"mode", "why", "add"}, "首版使用 start")
        validate(change["add"])
        return change["add"]
    require(mode in ("update", "trial", "carry"), "选择 update、trial 或 carry")
    require(set(change) <= {"mode", "why", "focus", "quote", "add", "edit", "review"}, "未知改动字段")
    focus, quote = change.get("focus"), change.get("quote")
    require(isinstance(focus, str) and focus in old and
            (line(quote) or ("source" in old[focus] and quote == old[focus]["text"]))
            and any(quote in old[focus].get(f, "") and (len(quote) >= 4 or quote == old[focus][f])
                    for f in ("text", "now")),
            "定位句与上版条目不符，重读后再改")
    add, edit, review = (change.get(k, {}) for k in ("add", "edit", "review"))
    require(all(isinstance(d, dict) for d in (add, edit, review)), "改动必须按短名列出")
    if mode == "carry":
        require(not (add or edit or review), "carry 只能沿用")
        return old
    require(add or edit, "没有变动可用 carry")
    require(not add.keys() & old.keys() and edit.keys() <= old.keys(), "不能覆盖已有短名或修改未知条目")
    new = {**old, **add}
    for key, fields in edit.items():
        require(isinstance(fields, dict) and fields and set(fields) <= {"now", "needs", "withdrawn"},
                "只改当前判断、依据或原话的撤用理由。新问另加")
        if "withdrawn" in fields:
            require("source" in old[key] and "withdrawn" not in old[key] and mode == "update",
                    "只能在正式更新时撤用仍有效的原话条目")
        new[key] = {**old[key], **fields}
        require(new[key] != old[key], key + " 未实改")
    validate(new)
    # Both graphs matter when an edge itself changes. A question's origin is not a premise.
    pending = (affected(old, edit) | affected(new, edit)) - edit.keys() - add.keys()
    require(not pending - review.keys(), "仍须修改或说明为何保留：" + "、".join(sorted(pending - review.keys())))
    require(review.keys() == pending and all(line(v) for v in review.values()), "保留说明只填受影响且未改的项")
    return new


# Each event keeps its rendering language so either edition can replay the map.
def render(n, parent, change, active, tried, trials, lang, source_view=1):
    zh = lang == "zh"
    space, comma = ("　", "、") if zh else (" ", ", ")
    fields = [("via", "问题来自" if zh else "Prompted by"),
              ("needs", "判断依赖" if zh else "Depends on")]
    lines = [f"# 脉络图谱 · v{n}" if zh else f"# Thread Map · v{n}", "", change["why"], ""]
    if parent:
        label = "上轮原图" if zh else "Previous map"
        focus, quote = change["focus"], change["quote"]
        if "source" in active[focus]:
            quote = sources()["display"](quote, source_view)
        lines += [f"[{label}](../v{n-1}/map.md) · {parent[:12]} · {change['mode']}",
                  f"接自 {focus}「{quote}」" if zh else f'From {focus} “{quote}”', ""]

    def entries(nodes, keys):
        for key in keys:
            node = nodes[key]
            body = sources()["citation"](node, zh, source_view) if "source" in node else node["text"]
            lines.append(f"- **{key}**{space}{body}")
            if "withdrawn" in node:
                lines.append(("  - 撤用理由　" if zh else "  - Withdrawn because ") + node["withdrawn"])
            if node.get("now"):
                lines.append("  - " + node["now"])
            for field, word in fields:
                if node.get(field):
                    lines.append("  - " + word + space + comma.join(node[field]))

    lines += ["## 当前采用" if zh else "## In effect", ""]
    entries(active, active)
    if tried is not None:
        lines += ["", "## 仅本次试算，未采用" if zh else "## Trial only", ""]
        entries(tried, [k for k in tried if tried[k] != active.get(k)])
    if change.get("edit") or change.get("add"):
        lines += ["", ("本轮涉及" if zh else "Touched this round") + space +
                  comma.join([*change.get("edit", {}), *change.get("add", {})])]
    for key, why in change.get("review", {}).items():
        lines.append(f"- 保留 {key}　{why}" if zh else f"- Kept {key} — {why}")
    if trials:
        lines += ["", "## 可回看的试算" if zh else "## Previous trials", ""]
        lines += [f"- [v{i}](../v{i}/map.md){space}{why}" for i, why in trials]
    return ("\n".join(lines) + "\n").encode("utf8")


def step(state, event):
    n, parent, old, trials = state
    require(event["parent"] == parent and event["n"] == n+1, "父版或序号不符")
    change = event["change"]
    candidate = apply(old, change)
    for k, node in change.get("add", {}).items():
        if "source" in node:
            require(sources()["record_ok"](k, node, n+1), "原话和版本不符")
    is_trial = change["mode"] == "trial"
    active = old if is_trial else candidate
    lang = event.get("lang", "zh")
    require(lang in ("zh", "en"), "记录中的语言无效")
    source_view = event.get("source_view", 1)
    require(source_view in (1, 2), "Unsupported source display version")
    view = render(n+1, parent, change, active, candidate if is_trial else None, trials, lang, source_view)
    if is_trial:
        trials = trials + [(n+1, change["why"])]
    return (n+1, digest(encode(event) + view), active, trials), view


def load(root):
    receipts = root / "reads"
    require(receipts.is_dir() and not receipts.is_symlink(),
            "读取凭据目录缺失或异常，请核对图目录或恢复原件")
    folders = sorted((p for p in root.iterdir() if re.fullmatch(r"v[0-9]+", p.name)),
                     key=lambda p: int(p.name[1:]))
    state = (0, "", {}, [])
    view = b""
    for i, path in enumerate(folders, 1):
        require(path.name == f"v{i}" and not path.is_symlink(), "版本断开或路径异常")
        raw = (path / "event.json").read_bytes()
        event = json.loads(raw, object_pairs_hook=unique)
        require(raw == encode(event), "记录格式已变")
        if i > 1:
            receipt = event["receipt"]
            require(re.fullmatch("[a-f0-9]{24}", receipt) and
                    (root / "reads" / receipt).read_text("ascii") == state[1],
                    f"v{i} 缺上版读取凭据")
        state, expected = step(state, event)
        view = (path / "map.md").read_bytes()
        require(view == expected and (path / "sha256").read_text("ascii").strip() == state[1],
                f"v{i} 与记录不符，请找回原件")
    return state, view


def publish(root, state, change, ticket, source_root=None):
    origin = root if source_root is None else source_root
    # A private sibling directory registers the expected sources outside the draft.
    folder = origin.with_name(origin.name + ".sources")
    if folder.exists() or folder.is_symlink():
        change = sources()["prepare"](origin, state, change, affected)
    else:
        require(isinstance(change, dict) and isinstance(change.get("add", {}), dict) and
                all(isinstance(node, dict) and not {"source", "withdrawn"}.intersection(node)
                    for node in change.get("add", {}).values()), "缺少独立原文清单")
    event = {"n": state[0]+1, "parent": state[1], "receipt": ticket, "change": change}
    if any("source" in v for group in (state[2], change.get("add", {})) for v in group.values()):
        event["source_view"] = 2
    event["lang"] = "zh"
    nxt, view = step(state, event)
    target = root / f"v{nxt[0]}"
    # Stage all three files together. A concurrent writer may have won the same slot.
    require(not target.exists(), "目标版本已存在，请重读")
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        stage = Path(tmp) / "staged"
        stage.mkdir()
        (stage / "event.json").write_bytes(encode(event))
        (stage / "map.md").write_bytes(view)
        (stage / "sha256").write_bytes((nxt[1] + "\n").encode("ascii"))
        if any("source" in v for v in nxt[2].values()):
            sources()["check_active"](origin, nxt[2], affected)
        if change["mode"] == "trial" and any("source" in v for v in change.get("add", {}).values()):
            sources()["check_active"](origin, apply(state[2], change), affected)
        stage.rename(target)
    return target, nxt[1]


def run(root, op, ticket=None, data=None):
    if op == "start":
        require(not root.exists() and not root.is_symlink(),
                "首版必须使用新目录，已有图请 read")
        root.parent.mkdir(parents=True, exist_ok=True)
        # Publish the first version and its receipt directory together.
        with tempfile.TemporaryDirectory(dir=root.parent) as tmp:
            folder = Path(tmp) / "new"
            folder.mkdir(mode=0o700)
            (folder / "reads").mkdir()
            version, head = publish(folder, (0, "", {}, []), data, None, root)
            require(not root.exists() and not root.is_symlink(),
                    "图目录已存在，请重读")
            folder.rename(root)
        return root / version.name, head
    state, view = load(root)
    n, parent, _, _ = state
    require(n, "没有上版，核对路径或恢复原件")
    if op == "verify":
        return n, parent
    if op == "audit":
        return sources()["audit"](root, state[2], affected), parent
    if op == "read":
        if any("source" in node for node in state[2].values()):
            status = sources()["audit"](root, state[2], affected)
            if status["problems"]:
                print(json.dumps(status, ensure_ascii=False), file=sys.stderr)
        token = secrets.token_hex(12)
        with (root / "reads" / token).open("x", encoding="ascii") as out:
            out.write(parent)
        return view.decode("utf8"), token
    require(op == "save" and re.fullmatch("[a-f0-9]{24}", ticket or ""), "先 read 再带回执 save")
    receipt = root / "reads" / ticket
    require(receipt.is_file() and receipt.read_text("ascii") == parent, "回执缺失、串图或已过期，重新 read")
    return publish(root, state, data, ticket)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("op", choices=("start", "read", "save", "verify", "audit"),
                        help="verify 只检历史一致性，audit 只读复查登记原件")
    parser.add_argument("ticket", nargs="?")
    parser.add_argument("--rounds", type=int, help="核对独立记录的应有版本数")
    parser.add_argument("--head", help="核对上次留存的最新指纹")
    args = parser.parse_args()
    require(args.op == "verify" or (args.rounds is None and args.head is None), "核对选项仅用于 verify")
    require(args.op == "save" or args.ticket is None, "仅 save 接受回执")
    data = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"), object_pairs_hook=unique) if args.op in ("start", "save") else None
    result, key = run(args.root, args.op, args.ticket, data)
    if args.op == "audit":
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit({"matched": 0, "pending": 2, "unregistered": 3}[result["state"]])
    if args.op == "read":
        print(result)
        print("本轮回执", key)
    elif args.op == "verify":
        require(args.rounds is None or result == args.rounds, f"实际 {result} 版，与预期 {args.rounds} 轮不符")
        require(args.head is None or key == args.head, "当前指纹与另存的值不符")
        print(f"已复核 v1–v{result}", key)
    else:
        print(result / "map.md", key)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, RecursionError) as exc:
        sys.exit("未通过：" + str(exc))
