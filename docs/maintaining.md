# Maintaining the repo

The layout has one rule: **a class is described once, in `data/classes.json`; everything else is code or generated from that file.**

## After each class

1. **Code.** Put the class code in the module it belongs to, in a folder named `YYYY-MM-DD-short-topic/` (for example `modules/08-langgraph/2026-12-19-memory/`). If the class continued an existing folder (a notebook set, a project), commit to that folder instead. Include a `.env.example`, never a `.env`.
2. **Transcript.** Download the Zoom transcript and add it:

   ```bash
   python3 scripts/normalize_transcripts.py --add ~/Downloads/47_class_19-Dec-transcript.txt
   ```

   It is saved as `transcripts/2026-12-19.vtt` with the text encoding fixed.
3. **Colab notebook (if one was used).** Download it from Drive (File → Download .ipynb), remove any API key, save it as `colab/YYYY-MM-DD-topic.ipynb`, and add it to the class's `colabs` list in `data/classes.json` with `name`, `url` (the Drive link), `shared`, `repo` and the time it first comes up.
4. **Notes (optional).** Long notes go in `notes/YYYY-MM-DD-topic.md`.
5. **Class entry.** Write it from the transcript, following [class-review-brief.md](class-review-brief.md), and append it to `data/classes.json`. Copy the last entry and change every field. `t` values must be timestamps that exist in the transcript (`HH:MM:SS`), and `path` values must be real paths in this repo. Keep student names, emails and coupon codes out of the data.
6. **Build and check.**

   ```bash
   python3 scripts/build_docs.py          # writes classes/*.md, README tables, colab/README.md, data/csv/*.csv
   python3 scripts/build_docs.py --check  # fails on stale pages or broken links
   python3 scripts/check_repo_paths.py    # file names that break git on Windows/macOS/Linux
   ```

7. **Recordings guide.** Give the class a `short_title` (under 50 characters) in `data/classes.json`, then run `python3 scripts/build_recordings_guide.py` to refresh `docs/recordings-guide.pdf` (recording names, sections, descriptions and chapters).
8. Commit `data/`, `classes/`, `README.md`, `docs/recordings-guide.*`, the module README and the new files together.

## Fields in `data/classes.json`

| Field | Meaning |
|---|---|
| `n`, `date`, `module` | Class number, ISO date, module id from `data/modules.json` |
| `title`, `tagline` | Short title and a one-sentence summary |
| `page`, `transcript`, `notes`, `recap` | Paths of the generated page, the transcript and the notes |
| `duration` | Length of the recording |
| `what_taught`, `main_ideas` | A short paragraph and 5–8 key points |
| `timeline` | `{t, label, detail}` entries; each `t` links to that line of the transcript |
| `resources` | `{t, kind, name, path, url, source, how_used}`: files, notebooks, slides and sites used in class; `source` labels items without a link (for example "Official documentation") |
| `code` | Folders (or project repo URLs) that hold the class code |
| `qa`, `assignments` | Notable questions with answers, and homework |
| `diagram` | A small Mermaid flowchart shown at the top of the class page |
| `recording_notes` | Short neutral notes: when teaching starts, breaks, when the open Q&A begins |
| `colabs` | Colab notebooks used, with Drive link, repo copy and time |

## Do not

- Do not commit `.env`, `.venv/`, `__pycache__/`, logs or zip copies of folders (see `.gitignore`).
- Do not copy a folder to a new date to "snapshot" it; git history already keeps every version.
- Do not use `:`, `*`, `?`, `"`, `<`, `>`, `|` or a trailing space or dot in file names. Windows cannot check them out, and CI rejects them.
