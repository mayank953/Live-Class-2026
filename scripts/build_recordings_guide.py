#!/usr/bin/env python3
"""Build the recordings guide (names, sections, descriptions, chapters) from data/classes.json.

  python3 scripts/build_recordings_guide.py            # writes docs/recordings-guide.html and .pdf
  python3 scripts/build_recordings_guide.py --html-only

The PDF is printed with Google Chrome in headless mode (set CHROME=/path/to/chrome to override).
"""
from __future__ import annotations

import html
import json
import os
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_HTML = ROOT / "docs" / "recordings-guide.html"
OUT_PDF = ROOT / "docs" / "recordings-guide.pdf"
REPO = "https://github.com/mayank953/Live-Class-2026/blob/main/"
e = html.escape


def d(iso: str) -> date:
    return date.fromisoformat(iso)


def rec_name(c: dict) -> str:
    x = d(c["date"])
    return f"Class {c['n']:02d} · {x.day} {x:%b %Y} · {c.get('short_title') or c['title']}"


def section_name(m: dict, i: int) -> str:
    return f"{i:02d} · {m['title']}"


def build() -> str:
    classes = json.loads((ROOT / "data/classes.json").read_text(encoding="utf-8"))
    modules = json.loads((ROOT / "data/modules.json").read_text(encoding="utf-8"))
    mods = {m["id"]: (i, m) for i, m in enumerate(modules)}
    used = [m for m in modules if any(c["module"] == m["id"] for c in classes)]
    total_min = 0
    for c in classes:
        h, m = [int(x) for x in c["duration"].replace("h", "").replace("min", "").split()]
        total_min += h * 60 + m
    gaps = [c for c in classes if c.get("transcript_issues_major") or c.get("confidence") == "low"]

    sec_rows = "".join(
        f"<tr><td class='nm'>{e(section_name(m, mods[m['id']][0]))}</td>"
        f"<td>{len([c for c in classes if c['module'] == m['id']])}</td>"
        f"<td>{e(m['summary'])}</td></tr>" for m in used)

    rename_rows = "".join(
        f"<tr><td class='box'></td><td>{c['n']:02d}</td><td class='nw'>{d(c['date']):%a %d %b}</td><td class='nw'>{e(c['duration'])}</td>"
        f"<td class='nm'>{e(rec_name(c))}</td><td>{e(section_name(mods[c['module']][1], mods[c['module']][0]))}</td></tr>"
        for c in classes)

    def card(c: dict) -> str:
        i, m = mods[c["module"]]
        chapters = "".join(f"<li><span class='t'>{e(t['t'])}</span> {e(t['label'])}</li>" for t in c["timeline"])
        warn = c.get("transcript_issues_major") or ""
        return f"""
<section class="card">
  <p class="meta">Class {c['n']:02d} · {d(c['date']):%A %d %B %Y} · {e(c['duration'])} · Section: {e(section_name(m, i))}</p>
  <h3>{e(rec_name(c))}</h3>
  {f'<p class="warn">{e(warn)}</p>' if warn else ''}
  <div class="two">
    <div>
      <h4>Description to paste</h4>
      <p class="desc">{e(c['tagline'])} {e(c['what_taught'])}</p>
      {"".join(f'<p class="links">Colab: {e(x["name"])}: {e(x["url"])}{"" if x.get("shared", True) else " (private)"}{(" · copy: " + e(REPO + x["repo"])) if x.get("repo") else ""}</p>' for x in c.get("colabs", []))}
      <p class="links">Class page: {e(REPO + c['page'])}</p>
    </div>
    <div>
      <h4>Chapters</h4>
      <ol class="ch">{chapters}</ol>
    </div>
  </div>
</section>"""

    cards = []
    for m in used:
        i, _ = mods[m["id"]]
        cs = [c for c in classes if c["module"] == m["id"]]
        cards.append(f"<h2 class='sec'>{e(section_name(m, i))}</h2>" + "".join(card(c) for c in cs))

    gap_rows = "".join(
        f"<li><b>{e(rec_name(c))}</b>: {e(c.get('transcript_issues_major') or c['transcript_issues'][0])}</li>" for c in gaps)

    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Agentic AI 3.0 recordings guide</title>
<style>
@page {{ size: A4; margin: 16mm 14mm 16mm; }}
* {{ box-sizing: border-box; }}
body {{ font: 10pt/1.45 "Helvetica Neue", Helvetica, Arial, sans-serif; color: #141413; margin: 0; }}
h1 {{ font-size: 24pt; line-height: 1.1; margin: 0 0 6pt; }}
h2 {{ font-size: 15pt; margin: 18pt 0 8pt; }}
h2.sec {{ break-before: page; color: #B5573A; border-bottom: 2px solid #D97757; padding-bottom: 4pt; }}
h3 {{ font-size: 11.5pt; margin: 2pt 0 6pt; }}
h4 {{ font-size: 8.5pt; text-transform: uppercase; letter-spacing: .04em; color: #5E5D59; margin: 0 0 3pt; }}
.lede {{ font-size: 11.5pt; color: #3a3935; max-width: 160mm; }}
.figs {{ display: flex; gap: 10pt; margin: 12pt 0; }}
.figs div {{ border: 1px solid #E3E0D3; border-radius: 6pt; padding: 6pt 10pt; }}
.figs b {{ display: block; font-size: 16pt; }}
.steps {{ padding-left: 16pt; }} .steps li {{ margin-bottom: 4pt; }}
code, .nm {{ font-family: "SF Mono", Menlo, monospace; font-size: 8.6pt; }}
.rule {{ background: #FBEBE3; border-radius: 6pt; padding: 8pt 10pt; margin: 8pt 0; }}
table {{ border-collapse: collapse; width: 100%; font-size: 8.8pt; }}
th, td {{ border-bottom: 1px solid #E3E0D3; padding: 4pt 5pt; text-align: left; vertical-align: top; }}
th {{ background: #F0EEE6; font-size: 8pt; }}
td.nw {{ white-space: nowrap; }}
tr {{ break-inside: avoid; }}
td.box {{ width: 12pt; }} td.box::before {{ content: ""; display: inline-block; width: 9pt; height: 9pt; border: 1px solid #5E5D59; border-radius: 2pt; }}
.card {{ border: 1px solid #E3E0D3; border-radius: 6pt; padding: 8pt 10pt; margin: 0 0 8pt; break-inside: avoid; }}
.meta {{ color: #5E5D59; font-size: 8.5pt; margin: 0; }}
.two {{ display: grid; grid-template-columns: 1.25fr 1fr; gap: 12pt; }}
.desc {{ margin: 0 0 4pt; }}
.links {{ font-size: 7.5pt; color: #5E5D59; word-break: break-all; margin: 0; }}
.ch {{ list-style: none; padding: 0; margin: 0; font-size: 8.6pt; }}
.ch li {{ padding: 1pt 0; }}
.t {{ font-family: Menlo, monospace; font-size: 8pt; color: #B5573A; margin-right: 4pt; }}
.warn {{ background: #FBEBE3; border-left: 3px solid #D97757; padding: 4pt 8pt; margin: 0 0 6pt; font-size: 8.8pt; }}
.pb {{ break-before: page; }}
.small {{ font-size: 8.5pt; color: #5E5D59; }}
</style></head><body>

<h1>Agentic AI 3.0: recordings guide</h1>
<p class="lede">How to rename and arrange the {len(classes)} class recordings so learners can find any class by number, date or topic. Every name, description and chapter list below comes from the class transcripts.</p>
<div class="figs"><div><b>{len(classes)}</b>recordings</div><div><b>{round(total_min / 60)} h</b>of class time</div><div><b>{len(used)}</b>sections</div><div><b>{d(classes[0]['date']):%d %b} – {d(classes[-1]['date']):%d %b %Y}</b>first to last class</div></div>

<h2>What to do on the recordings platform</h2>
<ol class="steps">
  <li><b>Create one section per module</b> in the order of the table below, using the section names as written. A recording goes in exactly one section.</li>
  <li><b>Rename every recording</b> with the name from the rename checklist. Tick the box as you go.</li>
  <li><b>Paste the description and the chapters</b> from the class's card into the recording's description. If the platform supports chapters, use the times as chapter marks.</li>
  <li><b>Sort each section by name.</b> The zero-padded class number keeps them in teaching order.</li>
  <li><b>Fix the gaps</b> listed at the end of this guide (recordings that are cut short or need replacing).</li>
</ol>
<div class="rule"><b>Naming rule.</b> <code>Class NN · D Mon YYYY · Short title</code>, for example <code>{e(rec_name(classes[20]))}</code>. The number is the class number used in the notes, the class pages and the GitHub repo (Class 00 is the induction on 21 Jun). The date helps learners who remember which weekend it was. The short title says the topic in under 50 characters; project and module classes carry a part number (MCP 5, Meridian 3).</div>
<p class="small">Chapter times are from the Zoom recording. If a platform copy was trimmed at the start, shift every time by the same amount.</p>

<h2>Sections</h2>
<table><thead><tr><th>Section name</th><th>Classes</th><th>What it covers</th></tr></thead><tbody>{sec_rows}</tbody></table>

<h2>Rename checklist</h2>
<p class="small">Length is the length of the class transcript. The 19 Jul transcript stops early, so that recording may be longer.</p>
<table><thead><tr><th></th><th>#</th><th>Date</th><th>Length</th><th>New recording name</th><th>Section</th></tr></thead><tbody>{rename_rows}</tbody></table>

{''.join(cards)}

<h2 class="pb">Gaps to fix</h2>
<ul>{gap_rows}
<li><b>18 Jul doubt session</b>: the file shared as the doubt-session transcript is a copy of the 18 Jul class transcript. If the doubt session was recorded, upload it as <code>Class 07b · 18 Jul 2026 · Doubt session</code> in the LangChain section.</li>
<li><b>No class</b> on 2 Aug and 26 Sep (holiday), and none between 2 and 13 Nov. Nothing is missing there.</li>
</ul>
<p class="small">Generated from data/classes.json in the Live-Class-2026 repository by scripts/build_recordings_guide.py. Rebuild it after adding a class.</p>
</body></html>
"""


def chrome() -> str | None:
    for c in [os.environ.get("CHROME"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chrome")]:
        if c and Path(c).exists():
            return c
    return None


def main() -> int:
    OUT_HTML.write_text(build(), encoding="utf-8")
    print(f"wrote {OUT_HTML.relative_to(ROOT)}")
    if "--html-only" in sys.argv:
        return 0
    exe = chrome()
    if not exe:
        print("Chrome not found: open the HTML file in a browser and print it to PDF.")
        return 1
    subprocess.run([exe, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={OUT_PDF}", OUT_HTML.as_uri()], check=True, capture_output=True)
    print(f"wrote {OUT_PDF.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
