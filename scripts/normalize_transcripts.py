#!/usr/bin/env python3
"""Tidy class transcripts in transcripts/<YYYY-MM-DD>.vtt.

Every transcript is a Zoom WEBVTT export named by class date. This script:
  * fixes mojibake left by a cp1252 round-trip ("â€¦" -> "…", "â€”" -> "—", "â€™" -> "’")
  * with --add SRC, copies a new raw Zoom export into transcripts/<date>.vtt first
    (the date is read from names like `12_class_26-July-transcript.txt` or given with --date)
  * with --compact DIR, also writes DIR/<date>.txt, one line per cue: "[HH:MM:SS] Speaker: text"

Usage:
  python3 scripts/normalize_transcripts.py                       # fix every transcript in place
  python3 scripts/normalize_transcripts.py --add ~/Downloads/47_class_19-Dec-transcript.txt
  python3 scripts/normalize_transcripts.py --compact /tmp/compact
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRANSCRIPTS = ROOT / "transcripts"
YEAR = 2026
MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
NAME_RE = re.compile(r"(\d{1,2})[-_ ]([A-Za-z]{3,9})", re.I)
CUE_RE = re.compile(r"^(\d{2}):(\d{2}):(\d{2})\.\d{3} --> ")
MOJIBAKE = {"â€¦": "…", "â€”": "—", "â€“": "–", "â€™": "’", "â€˜": "‘", "â€œ": "“", "â€\x9d": "”", "Â ": " "}


def fix(text: str) -> str:
    for bad, good in MOJIBAKE.items():
        text = text.replace(bad, good)
    return text


def date_from_name(name: str) -> str | None:
    for m in NAME_RE.finditer(name):
        month = MONTHS.get(m.group(2)[:3].lower())
        if month:
            return f"{YEAR}-{month:02d}-{int(m.group(1)):02d}"
    return None


def compact(vtt: str) -> str:
    out, stamp = [], None
    for line in vtt.splitlines():
        line = line.strip()
        m = CUE_RE.match(line)
        if m:
            stamp = ":".join(m.groups())
            continue
        if not line or line == "WEBVTT" or line.isdigit() or stamp is None:
            continue
        out.append(f"[{stamp}] {line}")
    return "\n".join(out) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--add", type=Path, help="raw Zoom transcript to add")
    ap.add_argument("--date", help="class date YYYY-MM-DD for --add, if the file name has none")
    ap.add_argument("--compact", type=Path, help="also write compact .txt copies here")
    args = ap.parse_args()

    if args.add:
        date = args.date or date_from_name(args.add.name)
        if not date:
            sys.exit("cannot read a date from the file name; pass --date YYYY-MM-DD")
        target = TRANSCRIPTS / f"{date}.vtt"
        if target.exists():
            sys.exit(f"{target.name} already exists")
        shutil.copyfile(args.add, target)
        print(f"added {args.add.name} -> transcripts/{target.name}")

    for f in sorted(TRANSCRIPTS.glob("*.vtt")):
        raw = f.read_text(encoding="utf-8")
        text = fix(raw)
        if text != raw:
            f.write_text(text, encoding="utf-8")
            print(f"fixed encoding: {f.name}")
        if args.compact:
            args.compact.mkdir(parents=True, exist_ok=True)
            (args.compact / f"{f.stem}.txt").write_text(compact(text), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
