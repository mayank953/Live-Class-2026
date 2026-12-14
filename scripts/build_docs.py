#!/usr/bin/env python3
"""Generate the class pages and indexes from data/classes.json (no dependencies).

  python3 scripts/build_docs.py          # write classes/*.md, classes/README.md, README class tables
  python3 scripts/build_docs.py --check  # fail if any generated file is out of date or a link is broken

data/classes.json is the single source of truth: one entry per class, written from the
transcript. Edit it (or add a class to it), run this script, commit both.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date as Date
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CLASSES_DIR = ROOT / "classes"
BEGIN, END = "<!-- BEGIN GENERATED: {} -->", "<!-- END GENERATED: {} -->"
CUE = re.compile(r"^(\d\d:\d\d:\d\d)\.\d{3} -->")


def load():
    classes = json.loads((DATA / "classes.json").read_text(encoding="utf-8"))
    modules = json.loads((DATA / "modules.json").read_text(encoding="utf-8"))
    return classes, {m["id"]: m for m in modules}, modules


def link(path: str, frm: Path) -> str:
    """Relative markdown link target from file `frm` to repo path `path` (spaces escaped)."""
    rel = Path(*([".."] * (len(frm.relative_to(ROOT).parts) - 1)), path)
    return quote(rel.as_posix(), safe="/#.-_~()&,")


def nice_date(iso: str) -> str:
    d = Date.fromisoformat(iso)
    return f"{d:%a} {d.day} {d:%b} {d.year}"


def cue_lines(vtt: Path) -> dict[str, int]:
    """timestamp -> 1-based line number of the cue in the .vtt file (for #L anchors)."""
    out = {}
    for i, line in enumerate(vtt.read_text(encoding="utf-8").splitlines(), 1):
        m = CUE.match(line)
        if m and m.group(1) not in out:
            out[m.group(1)] = i
    return out


def at(t: str | None, c: dict, frm: Path, lines: dict[str, int]) -> str:
    if not t:
        return ""
    n = lines.get(t)
    target = link(c["transcript"], frm) + (f"#L{n}" if n else "")
    return f"[{t}]({target})"


def where(r: dict, frm: Path) -> str:
    if r.get("path"):
        return f"[`{r['path'].split('/')[-1] or r['path']}`]({link(r['path'], frm)})"
    if r.get("url"):
        host = re.sub(r"^https?://(www\.)?", "", r["url"]).split("/")[0]
        return f"[{host}]({r['url']})"
    return "not in the repo"


def esc(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ")


def class_page(c: dict, prev: dict | None, nxt: dict | None, modules: dict) -> str:
    frm = ROOT / c["page"]
    lines = cue_lines(ROOT / c["transcript"])
    m = modules[c["module"]]
    o = [f"# Class {c['n']} · {nice_date(c['date'])} · {c['title']}", "", f"> {c['tagline']}", ""]
    meta = [f"**Module:** [{m['title']}]({link(m['folder'], frm)})",
            f"**Transcript:** [{Path(c['transcript']).name}]({link(c['transcript'], frm)})"]
    if c.get("duration"):
        meta.append(f"**Recording:** {c['duration']}")
    if c.get("notes"):
        meta.append(f"**Full notes:** [{Path(c['notes']).name}]({link(c['notes'], frm)})")
    if c.get("recap"):
        meta.append(f"**Earlier recap:** [{Path(c['recap']).name}]({link(c['recap'], frm)})")
    o += [" · ".join(meta), ""]
    if c.get("transcript_issues_major") or c.get("confidence") == "low":
        o += ["> **Note:** " + esc(c.get("transcript_issues_major") or "The transcript for this class is incomplete; parts of this page come from the notes and are unverified."), ""]
    o += ["## What was taught", "", c["what_taught"], "", "## Main ideas", ""]
    o += [f"- {x}" for x in c["main_ideas"]] + [""]
    o += ["## Timeline", "", "Click a time to open the transcript at that moment.", "", "| Time | Topic | What happens |", "|---|---|---|"]
    o += [f"| {at(t['t'], c, frm, lines)} | {esc(t['label'])} | {esc(t['detail'])} |" for t in c["timeline"]] + [""]
    if c["resources"]:
        o += ["## Files and resources used", "", "| Time | Resource | Where | How it was used |", "|---|---|---|---|"]
        o += [f"| {at(r.get('t'), c, frm, lines)} | {esc(r['name'])} | {where(r, frm)} | {esc(r['how_used'])} |" for r in c["resources"]] + [""]
    if c.get("colabs"):
        o += ["## Colab notebooks", "", "| Time | Notebook | Note |", "|---|---|---|"]
        o += [f"| {at(x.get('t'), c, frm, lines)} | [{esc(x['name'])}]({x['url']}){'' if x.get('shared', True) else ' (not shared yet)'} | {esc(x.get('note', ''))} |" for x in c["colabs"]] + [""]
    if c.get("code"):
        o += ["## Code folders", ""] + [f"- [`{p}`]({link(p, frm)})" if not p.startswith("http") else f"- <{p}>" for p in c["code"]] + [""]
    if c.get("qa"):
        o += ["## Questions from class", ""]
        o += [f"- {at(q['t'], c, frm, lines)} **{esc(q['q'])}** {esc(q['a'])}" for q in c["qa"]] + [""]
    if c.get("assignments"):
        o += ["## Assignments", ""] + [f"- {a}" for a in c["assignments"]] + [""]
    if c.get("notes_corrections"):
        o += ["## Corrections to the notes", "", "Where the full notes and the recording disagree, the recording wins.", "",
              "| Time | The notes say | The recording shows |", "|---|---|---|"]
        o += [f"| {at(x.get('t'), c, frm, lines)} | {esc(x['notes_say'])} | {esc(x['transcript_shows'])} |" for x in c["notes_corrections"]] + [""]
    if c.get("transcript_issues"):
        o += ["## About the recording", ""] + [f"- {x}" for x in c["transcript_issues"]] + [""]
    nav = []
    if prev:
        nav.append(f"← [Class {prev['n']}: {prev['title']}]({link(prev['page'], frm)})")
    nav.append(f"[All classes]({link('classes/README.md', frm)})")
    if nxt:
        nav.append(f"[Class {nxt['n']}: {nxt['title']}]({link(nxt['page'], frm)}) →")
    o += ["---", "", " · ".join(nav), "", "<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>", ""]
    return "\n".join(o)


def class_table(classes, modules, frm: Path) -> str:
    o = ["| # | Date | Class | Module |", "|---|---|---|---|"]
    for c in classes:
        o.append(f"| {c['n']} | {nice_date(c['date'])} | [{esc(c['title'])}]({link(c['page'], frm)}) | {modules[c['module']]['title']} |")
    return "\n".join(o)


def by_month(classes, modules, frm: Path) -> str:
    o, month = [], None
    for c in classes:
        d = Date.fromisoformat(c["date"])
        if d.month != month:
            month = d.month
            o += ["", f"### {d:%B %Y}", "", "| # | Date | Class | What it covered |", "|---|---|---|---|"]
        o.append(f"| {c['n']} | {d:%a} {d.day} | [{esc(c['title'])}]({link(c['page'], frm)}) | {esc(c['tagline'])} |")
    return "\n".join(o).strip()


def module_table(classes, modules_list, frm: Path) -> str:
    o = ["| Module | Classes | What it covers | Code |", "|---|---|---|---|"]
    for m in modules_list:
        cs = [c for c in classes if c["module"] == m["id"]]
        if not cs:
            continue
        rng = f"{cs[0]['n']}–{cs[-1]['n']}" if len(cs) > 1 else str(cs[0]["n"])
        code = f"[`{m['folder']}/`]({link(m['folder'], frm)})"
        if m.get("repo"):
            code += f" · [project repo]({m['repo']})"
        o.append(f"| **{m['title']}** | {rng} | {esc(m['summary'])} | {code} |")
    return "\n".join(o)


def module_classes(m, classes, frm: Path) -> str:
    o = ["| # | Date | Class |", "|---|---|---|"]
    for c in classes:
        if c["module"] == m["id"]:
            o.append(f"| {c['n']} | {nice_date(c['date'])} | [{esc(c['title'])}]({link(c['page'], frm)}) |")
    return "\n".join(o)


def splice(text: str, name: str, body: str) -> str:
    b, e = BEGIN.format(name), END.format(name)
    if b not in text:
        raise SystemExit(f"marker {b} missing")
    head, rest = text.split(b, 1)
    _, tail = rest.split(e, 1)
    return f"{head}{b}\n{body}\n{e}{tail}"


def render() -> dict[Path, str]:
    classes, modules, modules_list = load()
    out: dict[Path, str] = {}
    for i, c in enumerate(classes):
        prev = classes[i - 1] if i else None
        nxt = classes[i + 1] if i + 1 < len(classes) else None
        out[ROOT / c["page"]] = class_page(c, prev, nxt, modules)
    idx = CLASSES_DIR / "README.md"
    out[idx] = "\n".join(["# All classes", "",
        "One page per class, written from the class recording. Each page lists what was taught, the main ideas, "
        "a timeline that opens the transcript at the right moment, and the exact files used.", "",
        by_month(classes, modules, idx), "",
        "<sub>Generated by scripts/build_docs.py from data/classes.json.</sub>", ""])
    colab = ROOT / "docs" / "colab-notebooks.md"
    rows = ["# Colab notebooks", "", "Every Colab notebook used in class, by class. Each link opens the original notebook in Google Colab; "
            "make a copy (File → Save a copy in Drive) before you run or change it.", "",
            "| Class | Date | Notebook | Note |", "|---|---|---|---|"]
    for c in classes:
        for x in c.get("colabs", []):
            note = x.get("note", "") + ("" if x.get("shared", True) else " Not shared yet: the link asks for access.")
            rows.append(f"| [{c['n']}]({link(c['page'], colab)}) | {nice_date(c['date'])} | [{esc(x['name'])}]({x['url']}) | {esc(note.strip())} |")
    out[colab] = "\n".join(rows + ["", "<sub>Generated by scripts/build_docs.py from data/classes.json.</sub>", ""])
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    text = splice(text, "modules", module_table(classes, modules_list, readme))
    text = splice(text, "classes", by_month(classes, modules, readme))
    out[readme] = text
    for m in modules_list:
        p = ROOT / m["folder"] / "README.md"
        if p.exists() and BEGIN.format("classes") in p.read_text(encoding="utf-8"):
            out[p] = splice(p.read_text(encoding="utf-8"), "classes", module_classes(m, classes, p))
    return out


def broken_links(files: dict[Path, str]) -> list[str]:
    bad = []
    for p, text in files.items():
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            from urllib.parse import unquote
            t = unquote(target.split("#")[0])
            if t and not (p.parent / t).resolve().exists():
                bad.append(f"{p.relative_to(ROOT)} -> {t}")
    return bad


def main() -> int:
    check = "--check" in sys.argv
    files = render()
    stale = [p for p, t in files.items() if not p.exists() or p.read_text(encoding="utf-8") != t]
    if check:
        for p in stale:
            print(f"out of date: {p.relative_to(ROOT)}")
    else:
        CLASSES_DIR.mkdir(exist_ok=True)
        for p in stale:
            p.write_text(files[p], encoding="utf-8")
        keep = {p for p in files if p.parent == CLASSES_DIR}
        for old in CLASSES_DIR.glob("*.md"):
            if old not in keep:
                old.unlink()
                print(f"removed stale page {old.name}")
        print(f"wrote {len(stale)} file(s)")
    bad = broken_links(files) + data_problems()
    for b in bad:
        print(f"problem: {b}")
    return 1 if (bad or (check and stale)) else 0


def data_problems() -> list[str]:
    """Every timestamp must exist in its transcript; numbering must run 0, 1, 2… in date order."""
    classes, modules, _ = load()
    out = []
    for i, c in enumerate(classes):
        if c["n"] != i:
            out.append(f"{c['date']}: n is {c['n']}, expected {i} (classes must be in date order)")
        if c["module"] not in modules:
            out.append(f"{c['date']}: unknown module {c['module']}")
        cues = cue_lines(ROOT / c["transcript"]) if (ROOT / c["transcript"]).exists() else {}
        if not cues:
            out.append(f"{c['date']}: transcript {c['transcript']} missing")
        for sec in ("timeline", "resources", "qa", "notes_corrections", "colabs"):
            for item in c.get(sec, []):
                if item.get("t") and item["t"] not in cues:
                    out.append(f"{c['date']}: {sec} time {item['t']} is not a cue in {c['transcript']}")
    return out


if __name__ == "__main__":
    sys.exit(main())
