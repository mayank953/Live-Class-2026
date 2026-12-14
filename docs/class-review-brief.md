# How a class page is written

Each entry in `data/classes.json` is written from the whole class transcript, for learners. Use the same steps for a new class, by hand or by giving this file and the transcript to an AI assistant.

## Inputs

- The transcript: `transcripts/<DATE>.vtt`. A compact copy is easier to read:
  `python3 scripts/normalize_transcripts.py --compact /tmp/compact` writes `/tmp/compact/<DATE>.txt`, one `[HH:MM:SS] Speaker: text` line per cue.
- The long notes for the class, if any (`notes/<DATE>-*.md`).
- The repo file list (`git ls-files`) and the project repos for project classes.
- The links posted on the course notes page for that week, and the Colab notebooks from the course Drive.

## The entry

```json
{
  "date": "2026-12-19",
  "title": "Short title, max 60 characters",
  "short_title": "Recording name topic, max 50 characters",
  "tagline": "One sentence: what this class was about.",
  "what_taught": "3-5 plain sentences on what was covered, in order.",
  "main_ideas": ["5-8 one-sentence ideas a learner should leave with"],
  "diagram": "flowchart LR\n  A[\"First idea\"] --> B[\"Second idea\"] --> C[\"Result\"]",
  "timeline": [{"t": "00:12:30", "label": "Short topic", "detail": "One sentence on what is taught here."}],
  "resources": [{"t": "01:05:10", "kind": "code|notebook|slides|diagram|site|repo|colab|tool|doc",
                 "name": "Human name", "path": "repo path or null", "url": "link or null",
                 "source": "only when path and url are null, e.g. Official documentation", "how_used": "One line."}],
  "colabs": [{"t": "00:20:00", "name": "Notebook title", "url": "Drive link", "shared": true, "repo": "colab/<date>-<topic>.ipynb", "note": ""}],
  "qa": [{"t": "02:10:00", "q": "A question asked in class", "a": "The answer, 1-2 sentences."}],
  "assignments": ["Homework, if any"],
  "recording_notes": ["0-3 short lines: when teaching starts, breaks, when the open Q&A begins"]
}
```

Fill `n`, `module`, `page`, `transcript`, `notes`, `duration` and `code` as described in [maintaining.md](maintaining.md).

## Rules

1. **Timestamps are real.** Every `t` is a `[HH:MM:SS]` marker that exists in the transcript, at or just before the moment. `build_docs.py --check` rejects any other.
2. **Paths and links are real.** `path` only for files in `git ls-files`; for project repos use the full GitHub URL. Never invent a URL. An item with no file or link gets a `source` label: Official documentation, Live demo in class, Written live in class, Whiteboard in class, Shown on screen in class, or Tool used in class.
3. **Write for learners.** Describe what was taught and how, with teaching verbs (explained, walked through, showed, set as homework). Don't write about demos that went wrong, audio, speech-to-text or schedule changes; describe the concept the moment was teaching. Never claim something ran or was built if it was not.
4. **Diagram.** `flowchart LR`, 4–7 nodes, ids `A`, `B`, `C`…, short quoted labels in plain ASCII (no parentheses, colons, quotes, `#`, `&` or `<`), no styling. It shows the sequence or mechanism the class taught.
5. **Privacy.** No student names, emails, phone numbers, companies, coupon codes or job posts. Say "a student".
6. **Style.** Plain English, short sentences, no emoji, no marketing words.
