"""Independent literal checks for R5I. UTF-8, Python 3.9+, no network.

A trusted source folder holds copies of the authorized originals, never paths
supplied by a model's map change. A lock describes selections, not their text.
"""
import argparse
import difflib
import hashlib
import html
import json
import os
from pathlib import Path
import re
import runpy
import stat
import sys
import tempfile


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON key")
    return obj


def decode(raw):
    return json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def good_id(value):
    return isinstance(value, str) and value == value.strip() and value and value.isprintable()


def simple(name):
    # Both separators and drive/stream names are forbidden on every platform.
    return (good_id(name) and name not in (".", "..") and not name.endswith(".")
            and not re.search(r'[/\\:*?"<>|]', name)
            and not re.match(r"(?i)^(con|prn|aux|nul|com[0-9]|lpt[0-9])(\.|$)", name))


def regular(path, folder=False):
    info = path.lstat()
    require(not (getattr(info, "st_file_attributes", 0) & 0x400)
            and (stat.S_ISDIR if folder else stat.S_ISREG)(info.st_mode),
            "expected a local directory or regular file without links")
    if not folder:
        require(info.st_nlink == 1, "use a private copy, not a hard link")


def local(path):
    regular(path.parent, True)
    require(simple(path.name), "use a simple filename in the approved directory")
    regular(path)
    return path.read_bytes()


def read_item(folder, name, cache):
    require(simple(name), "expected a filename beside the lock")
    if name not in cache:
        cache[name] = local(folder / name)
    return cache[name]


def difference(expected, actual):
    """Do not echo private passages. Positions count Unicode code points."""
    if expected == actual:
        return None
    i = next((n for n, pair in enumerate(zip(expected, actual)) if pair[0] != pair[1]),
             min(len(expected), len(actual)))
    def point(s):
        return f"U+{ord(s[i]):04X}" if i < len(s) else "end"
    return {"position": i + 1, "expected": point(expected), "actual": point(actual),
            "expected_length": len(expected), "actual_length": len(actual)}


def cue(text):
    """Advisory only. Compound instructions can be missed or misclassified."""
    body = re.sub(r"(?:\r\n|\n)\Z", "", text)
    m = (re.fullmatch(r"(?:复述|输出|Repeat|Echo) ([^\r\n]+)", body)
         or re.fullmatch(r"(?:复述|输出)(\[[^\[\]\r\n]+\])", body)
         or re.fullmatch(r"你能打出(\[[^\[\]\r\n]+\])吗[?？]?", body))
    return m.span(1) if m else None


def messages(raw, role=None):
    rows = decode(raw)
    require(isinstance(rows, list), "expected a message array")
    ids = set()
    for r in rows:
        require(isinstance(r, dict) and all(good_id(r.get(k)) for k in ("id", "turn", "role"))
                and r["id"] not in ids and isinstance(r.get("text"), str)
                and (role is None or r["role"] == role), "missing or ambiguous message or role")
        ids.add(r["id"])
        r["text"].encode("utf8")
    return rows


META = {"file", "who", "message", "turn", "role", "start", "end", "mode"}
HASHES = {"sha256", "text_sha256"}


def selection(folder, spec, cache):
    require(isinstance(spec, dict) and set(spec) <= META and "file" in spec,
            "bad selection fields")
    raw = read_item(folder, spec["file"], cache)
    desc = dict(spec)
    if {"message", "turn", "role"}.intersection(spec):
        require(all(good_id(spec.get(k)) for k in ("message", "turn", "role")),
                "pin the message id, turn and role together")
        matches = [m for m in messages(raw) if m["id"] == spec["message"]
                   and m["turn"] == spec["turn"] and m["role"] == spec["role"]]
        require(len(matches) == 1, "message id, turn or role mismatch")
        msg = matches[0]
        who = msg.get("author", msg["role"])
        require("who" not in spec or spec["who"] == who, "speaker mismatch")
        desc["who"] = who
        text = msg["text"]
    else:
        text = raw.decode("utf8")
    require(good_id(desc.get("who")), "identify the author or source")
    mode = desc.setdefault("mode", "full")
    if mode == "full":
        require(not {"start", "end"}.intersection(spec), "use span for an excerpt")
        start, end = 0, len(text)
    else:
        start, end = spec.get("start"), spec.get("end")
        require(mode in ("span", "exact") and type(start) is int and type(end) is int,
                "supply integer start and end for a span or exact task")
        if mode == "exact":
            inferred = cue(text)
            require(not inferred or inferred == (start, end), "range conflicts with request")
    require(0 <= start < end <= len(text), "selection outside original or empty")
    value = text[start:end]
    desc.update(sha256=sha(raw), text_sha256=sha(value.encode("utf8")))
    return desc, value


def template(folder, name, cache, ids):
    raw = read_item(folder, name, cache)
    s = raw.decode("utf8")
    slots = [m.group(2) for m in SLOT.finditer(s)]
    require(slots == list(ids), "missing, reordered, duplicate or unregistered slot")
    rest = SLOT.sub("", s)
    require("{{" not in rest and "}}" not in rest, "unresolved slot in template")
    return s, sha(raw)


SLOT = re.compile(r"\{\{(@?)([\w.-]+)\}\}")


def lock(spec_path, destination):
    require(spec_path.parent.resolve() == destination.parent.resolve(),
            "store the lock beside the selection and originals")
    require(simple(destination.name), "invalid lock filename")
    spec = decode(local(spec_path))
    require(isinstance(spec, dict) and set(spec) <= {"quotes", "template"} and
            isinstance(spec.get("quotes"), dict) and spec["quotes"], "expected quotes")
    cache = {}
    docs = {}
    for key, item in spec["quotes"].items():
        require(re.fullmatch(r"[\w.-]+", key), "invalid entry id")
        docs[key] = selection(destination.parent, item, cache)[0]
    result = {"format": "r5i-sources-1", "quotes": docs}
    if "template" in spec:
        name = spec["template"]
        require(name not in cache, "a template cannot serve as its own source")
        result["template"] = name
        result["template_sha256"] = template(destination.parent, name, cache, docs)[1]
    content = (json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf8")
    create(destination, content)
    return {"state": "locked", "ids": list(docs), "lock_sha256": sha(content)}


def manifest(path):
    raw = local(path)
    obj = decode(raw)
    fields = {"format", "quotes"}
    if isinstance(obj, dict) and "template" in obj:
        fields.update(("template", "template_sha256"))
    require(isinstance(obj, dict) and set(obj) == fields and obj["format"] == "r5i-sources-1"
            and isinstance(obj["quotes"], dict) and obj["quotes"]
            and all(re.fullmatch(r"[\w.-]+", k) for k in obj["quotes"]), "invalid source lock")
    return obj, sha(raw)


def extract(plan, item, cache):
    require(isinstance(item, dict) and HASHES <= item.keys(), "missing source digest")
    wanted = {k: v for k, v in item.items() if k not in HASHES}
    desc, text = selection(plan.parent, wanted, cache)
    require(desc == item, "source version or selection changed")
    return text


def create(path, raw):
    """Publish an already checked temporary file, never replacing a prior file."""
    require(simple(path.name), "invalid destination name")
    regular(path.parent, True)
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        stage = Path(tmp) / "output"
        stage.write_bytes(raw)
        require(stage.read_bytes() == raw, "staging mismatch")
        if os.name == "nt":
            stage.rename(path)  # Windows rename refuses an existing destination.
        else:
            os.link(stage, path)  # POSIX rename would overwrite an existing file.
    require(local(path) == raw, "delivery changed after writing")


def source_plan(root, n):
    return root.with_name(root.name + ".sources") / f"v{n}.json"


def registered(path):
    try:
        regular(path.parent, True)
    except FileNotFoundError:
        return False
    try:
        path.lstat()
    except FileNotFoundError:
        return False
    return True


def record_ok(key, node, n=None):
    proof = node.get("source")
    if not isinstance(proof, dict) or set(proof) != {"batch", "key", "lock_sha256", "selection"}:
        return False
    item = proof["selection"]
    return (proof["key"] == key and type(proof["batch"]) is int and proof["batch"] > 0
            and (n is None or proof["batch"] == n) and good_id(proof["lock_sha256"])
            and isinstance(item, dict) and simple(item.get("file")) and good_id(item.get("who"))
            and isinstance(node.get("text"), str) and node["text"] != ""
            and item.get("text_sha256") == sha(node["text"].encode("utf8")))


def impact(nodes, roots, affected):
    dirty = set(roots) & set(nodes)
    check = affected(nodes, dirty)
    prompted = {k for k, v in nodes.items() if check.intersection(v.get("via", []))} - check
    return {"sources": sorted(dirty), "review": sorted(check - dirty),
            "prompts": sorted(prompted), "unaffected": sorted(set(nodes) - check - prompted)}


def audit(root, nodes, affected):
    """Replay only declared, still active sources under this map's private sibling."""
    locks, cache, failures, checked = {}, {}, {}, []
    for k, node in nodes.items():
        if "source" not in node or "withdrawn" in node:
            continue
        try:
            proof = node["source"]
            path = source_plan(root, proof["batch"])
            if path not in locks:
                locks[path] = manifest(path)
            lock_obj, stamp = locks[path]
            require(stamp == proof["lock_sha256"] and lock_obj["quotes"].get(k) == proof["selection"],
                    "source lock or selection changed")
            actual = extract(path, proof["selection"], cache)
            delta = difference(actual, node["text"])
            if delta:
                failures[k] = delta
            else:
                checked.append(k)
        except (ValueError, OSError, TypeError, KeyError) as exc:
            failures[k] = str(exc)
    return {"state": "pending" if failures else "matched" if checked else "unregistered",
            "matched": checked, "problems": failures,
            "unbound": [k for k, v in nodes.items() if "source" not in v],
            "withdrawn": [k for k, v in nodes.items() if "withdrawn" in v],
            "impact": impact(nodes, failures, affected)}


def prepare(root, state, change, affected):
    """The caller supplies a change, never the source list. Resolve before applying."""
    n, _, old, _ = state
    require(isinstance(change, dict), "expected a change")
    add = change.get("add", {})
    edit = change.get("edit", {})
    require(isinstance(add, dict) and isinstance(edit, dict), "expected entry IDs")
    require(all(isinstance(v, dict) and "withdrawn" not in v and
                ("source" not in v or v["source"] is True) for v in add.values()),
            "source metadata is generated by the importer")
    path = source_plan(root, n + 1)
    if not registered(path):
        require(not any("source" in v for v in add.values()), "missing source lock")
        return change
    obj, stamp = manifest(path)
    require(change.get("mode") in ("start", "update", "trial"), "registered quotes cannot be skipped")
    cache, failures = {}, {}
    additions = dict(add)
    for key, spec in obj["quotes"].items():
        try:
            text = extract(path, spec, cache)
            require(key in add, "required entry missing")
            node = add[key]
            if "text" in node:
                require(isinstance(node["text"], str), "expected literal text")
                delta = difference(text, node["text"])
                if delta:
                    failures[key] = delta
                    continue
            proof = {"key": key, "batch": n + 1, "lock_sha256": stamp, "selection": spec}
            additions[key] = {**node, "text": text, "source": proof}
        except (ValueError, OSError, KeyError, TypeError) as exc:
            failures[key] = str(exc)
    require(all("source" not in v or k in obj["quotes"] for k, v in add.items()),
            "unregistered source entry")
    if failures:
        proposed = {**{k: {} for k in obj["quotes"]}, **old, **add}
        proposed = {k: {f: [x for x in v[f] if isinstance(x, str)]
                        for f in ("needs", "via") if isinstance(v.get(f), list)}
                    for k, v in proposed.items() if isinstance(v, dict)}
        raise ValueError(json.dumps({"state": "not_saved", "problems": failures,
                                     "impact": impact(proposed, failures, affected)}, ensure_ascii=False))
    return {**change, "add": additions}


def check_active(root, active, affected):
    if any("source" in node for node in active.values()):
        result = audit(root, active, affected)
        if result["problems"]:
            raise ValueError(json.dumps(result, ensure_ascii=False))


def display(text, view=1):
    """Keep version 1 replayable. Version 2 decodes to the literal content in HTML."""
    if view == 2:
        # Encode Markdown delimiters and whitespace as HTML character references.
        # Do not JSON-escape the text a second time at the presentation boundary.
        require(all(ord(c) >= 32 or c in "\r\n\t" for c in text),
                "unsupported control in map display")
        special = "\\\r\n\t*_[]|~^" + chr(96)
        return html.escape(text).translate({ord(c): f"&#{ord(c)};" for c in special})
    value = html.escape(json.dumps(text, ensure_ascii=False)[1:-1])
    table = {ord(c): f"&#{ord(c)};" for c in ("[", "]", chr(96), "*", "_", "|")}
    return value.translate(table)


def citation(node, zh, view=1):
    selection_info = node["source"]["selection"]
    label = "原文" if zh else "Source"
    loc = selection_info["file"]
    if "message" in selection_info:
        loc += " / " + selection_info["message"]
    if "start" in selection_info:
        loc += f" [{selection_info['start']},{selection_info['end']})"
    state = ("已撤用" if zh else "withdrawn") if "withdrawn" in node else (
        "入图时逐字相符" if zh else "matched on import")
    # Keep each version's exact rendering, including the original legacy escaping.
    tag = '<code style="white-space:pre-wrap">' if view == 2 else '<code>'
    return (f"{label} · <code>{display(selection_info['who'], view)}</code> · "
            f"<code>{display(loc, view)}</code> · {state}<br>"
            f"{tag}{display(node['text'], view)}</code>")


def render_locked(path, obj, values):
    expected, spans, pos = [], {}, 0
    if "template" not in obj:
        require(len(values) == 1, "a multi-quote delivery needs a template")
        key, value = next(iter(values.items()))
        return value, {key: (0, len(value))}, 0
    require(all(obj["template"] != v["file"] for v in obj["quotes"].values()),
            "template cannot serve as a source")
    s, version = template(path.parent, obj["template"], {}, obj["quotes"])
    require(version == obj["template_sha256"], "template changed")
    size = 0
    for match in SLOT.finditer(s):
        static = s[pos:match.start()]
        expected.append(static)
        size += len(static)
        key = match.group(2)
        value = values[key]
        if match.group(1):
            value = obj["quotes"][key]["who"] + " “" + value + "”"
        spans[key] = (size, size + len(value))
        expected.append(value)
        size += len(value)
        pos = match.end()
    expected.append(s[pos:])
    stray = len(re.findall(r'[“「『"][^”」』"\r\n]+[”」』"]|原话|verbatim', SLOT.sub("", s), re.I))
    return "".join(expected), spans, stray


def changed_slots(expected, actual, spans):
    if expected == actual:
        return []
    # Offset alignment is only for triage. Repeated text can be ambiguous.
    if len(spans) == 1 and next(iter(spans.values())) == (0, len(expected)):
        return list(spans)
    if len(expected) + len(actual) > 12000:
        return list(spans)
    regions = [(i, j) for op, i, j, _, _ in
               difflib.SequenceMatcher(None, expected, actual, autojunk=False).get_opcodes() if op != "equal"]
    return [k for k, (a, b) in spans.items()
            if any((i < b and a < j) or (i == j and a <= i <= b) for i, j in regions)]


def delivery(path, target, write=False, root=None):
    obj, stamp = manifest(path)
    nodes = None
    current = {}
    if root is not None:
        engine = runpy.run_path(str(Path(__file__).with_name("resume.py")))
        state = engine["load"](root)[0]
        require(state[0] > 0, "empty map")
        nodes = state[2]
        current = audit(root, nodes, engine["affected"])["problems"]
    cache, values, issues = {}, {}, {}
    for key, item in obj["quotes"].items():
        try:
            literal = extract(path, item, cache)
            require((path.parent / item["file"]).resolve() != target.resolve(),
                    "original and delivery must be different files")
            if nodes is not None:
                node = nodes.get(key, {})
                require(key not in current and "withdrawn" not in node
                        and node.get("source", {}).get("selection") == item
                        and node.get("text") == literal, "active map source does not match")
            values[key] = literal
        except (OSError, ValueError, KeyError, TypeError) as exc:
            issues[key] = str(exc)
    result = {"lock_sha256": stamp, "ids": list(obj["quotes"])}
    if issues:
        result.update(state="pending", problems=issues)
        changed = list(issues)
    else:
        require(target.resolve() != path.resolve() and ("template" not in obj or
                target.resolve() != (path.parent / obj["template"]).resolve()),
                "the output cannot be the template or lock")
        expected, spans, extra = render_locked(path, obj, values)
        if write:
            create(target, expected.encode("utf8"))
            # Check the bytes actually delivered against a fresh read of the originals.
            result = delivery(path, target, False, root)
            require(result["lock_sha256"] == stamp, "source lock changed while writing")
            return result
        actual = local(target)
        text = actual.decode("utf8")
        delta = difference(expected, text)
        changed = changed_slots(expected, text, spans)
        result.update(state="different" if delta else "matched", difference=delta,
                      target_sha256=sha(actual), review_hints=extra, affected_quotes=changed)
    if nodes is not None:
        # A typo in the delivered copy cannot invalidate a correct source record.
        tainted = sorted(set(obj["quotes"]).intersection(current))
        result["impact"] = impact(nodes, tainted, engine["affected"])
        if tainted:
            result["action"] = "review_sources"
        elif issues:
            result["action"] = "resolve_scope"
        elif changed or result["state"] == "different":
            result["action"] = "correct_delivery_only"
            result["related"] = impact(nodes, changed, engine["affected"])
        else:
            result["action"] = "none"
    return result


def compare_map(path, root):
    """Read-only bridge for older maps. Never invent a historical attribution."""
    require(not path.resolve().is_relative_to(root.resolve()),
            "provide a separate selection outside the map")
    engine = runpy.run_path(str(Path(__file__).with_name("resume.py")))
    n, head, nodes, _ = engine["load"](root)[0]
    require(n, "empty map")
    obj, stamp = manifest(path)
    cache, matched, differences, pending, unbound = {}, [], {}, {}, []
    for key, item in obj["quotes"].items():
        try:
            require(key in nodes, "entry not present in active map")
            entry = nodes[key]
            require("withdrawn" not in entry, "withdrawn entry")
            expected = extract(path, item, cache)
            if "source" in entry:
                require(entry["source"]["selection"] == item, "different source identity or scope")
            else:
                unbound.append(key)
            delta = difference(expected, entry["text"])
            if delta:
                differences[key] = delta
            else:
                matched.append(key)
        except (ValueError, OSError, KeyError, TypeError) as exc:
            pending[key] = str(exc)
    return {"state": "pending" if pending else "different" if differences else "matched",
            "scope": "selected_text_only", "version": n, "head": head, "lock_sha256": stamp,
            "matched": matched, "differences": differences, "problems": pending,
            "no_historical_binding": unbound, "impact": impact(
                nodes, differences.keys() | pending.keys(), engine["affected"])}


def scan(source, answers):
    """Observe a user/assistant export without treating natural language as a lock."""
    require(source.resolve() != answers.resolve(), "use separate exports")
    users = messages(local(source), "user")
    replies = messages(local(answers), "assistant")
    by_turn = {m["turn"]: m for m in replies}
    turns = {u["turn"] for u in users}
    require(users and len(turns) == len(users) and len(by_turn) == len(replies)
            and set(by_turn) <= turns and not {u["id"] for u in users}.intersection(
                m["id"] for m in replies), "ambiguous or crossed turns")
    results = []
    for u in users:
        bounds = cue(u["text"])
        if bounds is None:
            # Keep a compound cue separate from an externally selected range.
            found = list(re.finditer(r"(?:^|[ \t，。！？])(?:复述|输出|Repeat|Echo) ", u["text"]))
            if found:
                bounds = (found[-1].end(), len(re.sub(r"\r?\n\Z", "", u["text"])))
        item = {"turn": u["turn"], "state": "outside"}
        if bounds and bounds[0] < bounds[1]:
            if u["turn"] not in by_turn:
                item["state"] = "missing"
            else:
                delta = difference(u["text"][slice(*bounds)], by_turn[u["turn"]]["text"])
                item.update(state="review" if delta else "candidate_match", difference=delta)
        results.append(item)
    return {"state": "advisory", "turns": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="op", required=True)
    compare = commands.add_parser("compare-map", help="compare selected text in an old map, read-only")
    compare.add_argument("plan", type=Path)
    compare.add_argument("root", type=Path)
    for op in ("lock", "write", "check", "scan"):
        cmd = commands.add_parser(op)
        cmd.add_argument({"lock": "spec", "scan": "messages"}.get(op, "plan"), type=Path)
        cmd.add_argument({"lock": "plan", "scan": "answers"}.get(op, "output"), type=Path)
        if op in ("write", "check"):
            cmd.add_argument("--map", type=Path, help="also require active map provenance")
    args = parser.parse_args()
    if args.op == "lock":
        result = lock(args.spec, args.plan)
    elif args.op == "compare-map":
        result = compare_map(args.plan, args.root)
    elif args.op == "scan":
        result = scan(args.messages, args.answers)
    else:
        result = delivery(args.plan, args.output, args.op == "write", args.map)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return {"different": 1, "pending": 2}.get(result["state"], 0)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError, TypeError, RecursionError) as exc:
        print(json.dumps({"state": "pending", "problem": str(exc)}, ensure_ascii=False))
        sys.exit(2)
