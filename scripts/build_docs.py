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
    return esc(r.get("source") or "Shown in class")


GH = "https://github.com/mayank953/Live-Class-2026/blob/main/"


def repo_copy(x: dict, frm: Path) -> str:
    """Link to the notebook copy in colab/ plus an Open-in-Colab link that loads it from GitHub."""
    if not x.get("repo"):
        return "not copied (private)" if not x.get("shared", True) else ""
    return f"[`{Path(x['repo']).name}`]({link(x['repo'], frm)}) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/{quote(x['repo'])})"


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
    if c.get("transcript_issues_major"):
        o += ["> **About this recording:** " + esc(c.get("transcript_issues_major") or "The transcript for this class is shorter than the class; some topics are listed from the class notes."), ""]
    if c.get("diagram"):
        o += ["## The class at a glance", "", "```mermaid", c["diagram"].strip(), "```", ""]
    o += material(c, frm)
    o += ["## What was taught", "", c["what_taught"], "", "## Main ideas", ""]
    o += [f"- {x}" for x in c["main_ideas"]] + [""]
    o += ["## Timeline", "", "Click a time to open the transcript at that moment.", "", "| Time | Topic | What happens |", "|---|---|---|"]
    o += [f"| {at(t['t'], c, frm, lines)} | {esc(t['label'])} | {esc(t['detail'])} |" for t in c["timeline"]] + [""]
    if c["resources"]:
        o += ["## Files and resources used", "", "| Time | Resource | Where | How it was used |", "|---|---|---|---|"]
        o += [f"| {at(r.get('t'), c, frm, lines)} | {esc(r['name'])} | {where(r, frm)} | {esc(r['how_used'])} |" for r in c["resources"]] + [""]
    if c.get("colabs"):
        o += ["## Colab notebooks", "", "| Time | Notebook | Copy in this repo | Note |", "|---|---|---|---|"]
        o += [f"| {at(x.get('t'), c, frm, lines)} | [{esc(x['name'])}]({x['url']}){'' if x.get('shared', True) else ' (private)'} | {repo_copy(x, frm)} | {esc(x.get('note', ''))} |" for x in c["colabs"]] + [""]
    if c.get("code"):
        o += ["## Code folders", ""] + [f"- [`{p}`]({link(p, frm)})" if not p.startswith("http") else f"- <{p}>" for p in c["code"]] + [""]
    if c.get("qa"):
        o += ["## Questions from class", ""]
        o += [f"- {at(q['t'], c, frm, lines)} **{esc(q['q'])}** {esc(q['a'])}" for q in c["qa"]] + [""]
    if c.get("assignments"):
        o += ["## Assignments", ""] + [f"- {a}" for a in c["assignments"]] + [""]
    if c.get("recording_notes"):
        o += ["## About the recording", ""] + [f"- {x}" for x in c["recording_notes"]] + [""]
    o += follow_block()
    nav = []
    if prev:
        nav.append(f"← [Class {prev['n']}: {prev['title']}]({link(prev['page'], frm)})")
    nav.append(f"[All classes]({link('classes/README.md', frm)})")
    if nxt:
        nav.append(f"[Class {nxt['n']}: {nxt['title']}]({link(nxt['page'], frm)}) →")
    o += ["---", "", " · ".join(nav), "", "<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>", ""]
    return "\n".join(o)


RAW = "https://github.com/mayank953/Live-Class-2026/raw/main/"


def follow_block() -> list[str]:
    links = json.loads((DATA / "links.json").read_text(encoding="utf-8"))
    items = " · ".join(f"[{x['name']}]({x['url']})" for x in links["follow"])
    return ["## Follow " + links["instructor"].split()[0], "",
            f"New classes, free courses and AI updates: {items}", ""]
ZIP = "https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip"


def material(c: dict, frm: Path) -> list[str]:
    """'Class material' block for the top of a class page: everything used, with Open and Download links."""
    rows, seen = [], set()

    def add(kind, name, open_, down):
        rows.append(f"| {kind} | {name} | {open_} | {down} |")

    for x in c.get("colabs", []):
        opens = [f"[Colab]({x['url']})" + ("" if x.get("shared", True) else " (private)")]
        if x.get("repo"):
            opens.append(f"[copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/{quote(x['repo'])})")
            opens.append(f"[view on GitHub]({link(x['repo'], frm)})")
        add("Colab notebook", esc(x["name"]), " · ".join(opens), f"[.ipynb]({RAW + quote(x['repo'])})" if x.get("repo") else "")
        seen.add(x["url"])
    for p in c.get("code", []):
        if p.startswith("http"):
            name = p.rstrip("/").split("/")[-1]
            add("Project repo", f"`{name}`", f"[GitHub]({p})", f"[ZIP]({p.rstrip('/')}/archive/refs/heads/main.zip) · `git clone {p}.git`")
        else:
            add("Code folder", f"`{p}/`", f"[open]({link(p, frm)})", f"[repo ZIP]({ZIP})")
        seen.add(p)
    files, links = [], []
    for r in c["resources"]:
        if r.get("path") and r["path"] not in seen:
            seen.add(r["path"])
            files.append(r)
        elif r.get("url") and r["url"] not in seen and not r.get("path"):
            seen.add(r["url"])
            links.append(r)
        elif not r.get("url") and not r.get("path") and r.get("source") == "Official documentation" and r["name"] not in seen:
            seen.add(r["name"])
            links.append(r)
    for r in files:
        p = r["path"]
        isdir = (ROOT / p).is_dir()
        name = f"{esc(r['name'])} (`{p.split('/')[-1]}{'/' if isdir else ''}`)"
        add("Folder" if isdir else (r.get("kind") or "file").capitalize(), name, f"[open]({link(p, frm)})",
            f"[repo ZIP]({ZIP})" if isdir else f"[download]({RAW + quote(p)})")
    for r in links:
        if not r.get("url"):
            add("Docs", esc(r["name"]), "Official documentation", "")
            continue
        u = r["url"]
        host = re.sub(r"^https?://(www\.)?", "", u).split("/")[0]
        down = f"[download]({u.replace('/blob/', '/raw/', 1)})" if "github.com" in u and "/blob/" in u else ""
        add((r.get("kind") or "link").capitalize(), esc(r["name"]), f"[{host}]({u})", down)
    add("Transcript", f"`{Path(c['transcript']).name}`", f"[open]({link(c['transcript'], frm)})", f"[.vtt]({RAW + quote(c['transcript'])})")
    if c.get("notes"):
        add("Notes", f"`{Path(c['notes']).name}`", f"[open]({link(c['notes'], frm)})", f"[.md]({RAW + quote(c['notes'])})")
    return ["## Class material", "",
            "Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the "
            f"[repo ZIP]({ZIP}) or `git clone` the repo. Times for each item are in *Files and resources used* below.", "",
            "| Type | Item | Open | Download |", "|---|---|---|---|", *rows, ""]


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
            "If a Drive link ever asks for access, use the copy in this repo: [`colab/`](../colab/) holds every shared notebook, and the \"open in Colab\" link runs it straight from GitHub.", "",
            "| Class | Date | Notebook | Copy in this repo | Note |", "|---|---|---|---|---|"]
    for c in classes:
        for x in c.get("colabs", []):
            note = x.get("note", "") + ("" if x.get("shared", True) else " Private notebook: the link asks for access.")
            rows.append(f"| [{c['n']}]({link(c['page'], colab)}) | {nice_date(c['date'])} | [{esc(x['name'])}]({x['url']}) | {repo_copy(x, colab)} | {esc(note.strip())} |")
    out[colab] = "\n".join(rows + ["", "<sub>Generated by scripts/build_docs.py from data/classes.json.</sub>", ""])
    # colab/README.md: the notebook copies, with the classes that used each
    cr = ROOT / "colab" / "README.md"
    used: dict[str, list] = {}
    for c in classes:
        for x in c.get("colabs", []):
            if x.get("repo"):
                used.setdefault(x["repo"], [x, []])[1].append(c)
    rows = ["# Colab notebooks from class", "",
            "Copies of every shared Colab notebook used in class, taken from the instructor's Drive on 14 Dec 2026, "
            "with API keys removed. Open one in Colab straight from GitHub with the \"open in Colab\" link, "
            "then use File → Save a copy in Drive.", "",
            "| Notebook | Used in | Original | Run |", "|---|---|---|---|"]
    for repo_path, (x, cs) in sorted(used.items()):
        ucs = " · ".join(f"[Class {c['n']}, {nice_date(c['date'])}]({link(c['page'], cr)})" for c in cs)
        rows.append(f"| [`{Path(repo_path).name}`]({Path(repo_path).name}) | {ucs} | [Drive]({x['url']}) | "
                    f"[open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/{quote(repo_path)}) |")
    out[cr] = "\n".join(rows + ["", "<sub>Generated by scripts/build_docs.py from data/classes.json.</sub>", ""])
    out.update(csv_exports(classes, modules))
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


def csv_exports(classes, modules) -> dict[Path, str]:
    """data/csv/*.csv: the whole class record as flat tables (open on GitHub, in Excel or Google Sheets)."""
    import csv
    import io
    page_url = lambda c: GH + c["page"]

    def tline(c):
        return cue_lines(ROOT / c["transcript"])

    def turl(c, t, lines):
        n = lines.get(t) if t else None
        return GH + c["transcript"] + (f"#L{n}" if n else "") if t else ""

    def table(header, rows):
        buf = io.StringIO()
        w = csv.writer(buf, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
        return buf.getvalue()

    t_classes, t_time, t_res, t_colab, t_qa, t_fix = [], [], [], [], [], []
    for c in classes:
        lines = tline(c)
        d = Date.fromisoformat(c["date"])
        rec = f"Class {c['n']:02d} · {d.day} {d:%b %Y} · {c.get('short_title') or c['title']}"
        t_classes.append([c["n"], c["date"], f"{d:%A}", modules[c["module"]]["title"], c["title"], c.get("short_title", ""), rec,
                          c["duration"], c["tagline"], c["what_taught"], " | ".join(c["main_ideas"]), " | ".join(c.get("assignments", [])),
                          " | ".join(x["url"] for x in c.get("colabs", [])), " | ".join(c.get("code", [])),
                          page_url(c), GH + c["transcript"], c.get("transcript_issues_major", "")])
        for x in c["timeline"]:
            t_time.append([c["n"], c["date"], x["t"], x["label"], x["detail"], turl(c, x["t"], lines)])
        for r in c["resources"]:
            t_res.append([c["n"], c["date"], r.get("t") or "", r.get("kind") or "", r["name"], r.get("path") or "",
                          (GH + r["path"]) if r.get("path") else (r.get("url") or ""), r.get("source", ""), r.get("how_used", ""), turl(c, r.get("t"), lines)])
        for x in c.get("colabs", []):
            t_colab.append([c["n"], c["date"], x.get("t") or "", x["name"], x["url"], "yes" if x.get("shared", True) else "no",
                            x.get("repo", ""), x.get("note", "")])
        for q in c.get("qa", []):
            t_qa.append([c["n"], c["date"], q.get("t") or "", q["q"], q["a"], turl(c, q.get("t"), lines)])
    base = ROOT / "data" / "csv"
    return {
        base / "classes.csv": table(["n", "date", "weekday", "module", "title", "short_title", "recording_name", "duration", "tagline",
                                     "what_taught", "main_ideas", "assignments", "colab_urls", "code", "page_url", "transcript_url",
                                     "recording_note"], t_classes),
        base / "timeline.csv": table(["n", "date", "time", "topic", "detail", "transcript_url"], t_time),
        base / "resources.csv": table(["n", "date", "time", "kind", "name", "repo_path", "url", "source", "how_used", "transcript_url"], t_res),
        base / "colabs.csv": table(["n", "date", "time", "name", "drive_url", "shared", "repo_copy", "note"], t_colab),
        base / "questions.csv": table(["n", "date", "time", "question", "answer", "transcript_url"], t_qa),
    }


def broken_links(files: dict[Path, str]) -> list[str]:
    bad = []
    for p, text in files.items():
        if p.suffix != ".md":
            continue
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
            p.parent.mkdir(parents=True, exist_ok=True)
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
        for sec in ("timeline", "resources", "qa", "colabs"):
            for item in c.get(sec, []):
                if item.get("t") and item["t"] not in cues:
                    out.append(f"{c['date']}: {sec} time {item['t']} is not a cue in {c['transcript']}")
    return out


if __name__ == "__main__":
    sys.exit(main())
