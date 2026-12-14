# How a class page is written from its transcript

Each entry in `data/classes.json` was written by reading the whole class transcript, not from memory or the notes. Use the same steps for a new class (by hand, or by giving this file to an AI assistant together with the transcript).

## Inputs

- The transcript: `transcripts/<DATE>.vtt`. A compact copy is easier to read:
  `python3 scripts/normalize_transcripts.py --compact /tmp/compact` writes `/tmp/compact/<DATE>.txt`, one `[HH:MM:SS] Speaker: text` line per cue.
- The long notes for the class, if any (`notes/<DATE>-*.md`). They are hints and may be wrong.
- The repo file list (`git ls-files`) and the project repos for project classes.
- The links posted on the course notes page for that week.

The transcript is the source of truth.

## Output
Produce one JSON object per class, shaped like this, then add it to `data/classes.json` with `n`, `module`, `page`, `transcript`, `notes`, `duration` and `code` filled in (see docs/maintaining.md):

```json
{
  "date": "2026-09-13",
  "title": "Short, accurate class title, max 60 chars",
  "tagline": "One sentence: what this class was about.",
  "what_taught": "3-5 plain sentences on what was actually covered, in order.",
  "main_ideas": ["5-8 one-sentence ideas a learner should leave with"],
  "timeline": [
    {"t": "00:12:30", "label": "Short topic label", "detail": "One sentence on what happens here."}
  ],
  "resources": [
    {"t": "01:05:10", "kind": "code|notebook|slides|diagram|site|repo|colab|tool|doc",
     "name": "Human name", "path": "exact path from repo_files.txt or project list, or null",
     "url": "URL from craft_links.md or said in class, or null", "how_used": "One line."}
  ],
  "qa": [{"t": "02:10:00", "q": "A real doubt asked in class", "a": "How it was answered, 1-2 sentences."}],
  "assignments": ["Homework or tasks given, if any"],
  "notes_corrections": [{"t": "01:40:00", "notes_say": "What the summary claims", "transcript_shows": "What actually happened"}],
  "transcript_issues": ["e.g. recording starts 17 min in; ends mid-sentence at 00:42:52; long silence"],
  "confidence": "high|medium|low"
}
```

## Rules
1. Every `t` must be a timestamp that appears in the transcript, copied from a `[HH:MM:SS]` marker at or just before the moment. No invented or rounded times.
2. `timeline`: 8–16 entries covering the whole class from first real teaching to the end, including breaks only if long. Skip greetings and set-up chatter.
3. `resources`: only files, notebooks, slides, sites, repos and Colabs that the transcript shows being opened, shown, run, built or explicitly pointed to. Use a repo path only if it exists in `git ls-files`; for files in the project repos give the full GitHub URL instead. Never invent URLs; take them from craft_links.md, or a URL spoken/spelled in class. If something was used but you cannot find the file, set both fields null and say so in `how_used`.
4. `notes_corrections`: list real factual mismatches only (wrong date, topic not covered, wrong order, invented code, wrong library names, things covered in class that the notes miss entirely). Up to 10, most important first. Empty list if the notes are accurate.
5. Privacy: never write any student's name, email, phone number, company, or personal detail anywhere in the output. Write "a student" instead. Do not include job posts, coupon codes, tokens or personal emails.
6. Plain English, short sentences, no marketing words, no emoji.
7. If the transcript is truncated, empty, or seems to be a different class than the date suggests, say so in `transcript_issues` and set confidence accordingly.
