# Class data

Everything known about each class, in two forms:

- **`classes.json`**: the source. Every class page, the README tables, the CSV files below, the recordings guide and the tracker website are built from it. Edit this file, then run `python3 scripts/build_docs.py`.
- **`csv/`**: the same data as flat tables. Open them on GitHub (searchable table view), in Excel or in Google Sheets (File → Import → Upload). They are rebuilt by `scripts/build_docs.py`; don't edit them by hand.

| File | One row per | Columns |
|---|---|---|
| [`csv/classes.csv`](csv/classes.csv) | class | number, date, weekday, module, title, short title, recording name, length, summary, what was taught, main ideas, homework, Colab links, code folders, class page, transcript, gaps |
| [`csv/timeline.csv`](csv/timeline.csv) | moment in a class | class, date, time, topic, what happens, link to that line of the transcript |
| [`csv/resources.csv`](csv/resources.csv) | file, notebook, slide or site used | class, time, kind, name, repo path, link, how it was used |
| [`csv/colabs.csv`](csv/colabs.csv) | Colab notebook used | class, time, name, Drive link, shared or private, copy in `colab/` |
| [`csv/questions.csv`](csv/questions.csv) | question asked in class | class, time, question, answer, transcript link |
| [`csv/notes_corrections.csv`](csv/notes_corrections.csv) | mismatch between the notes and the recording | class, time, what the notes say, what the recording shows |

Times are `HH:MM:SS` from the start of the Zoom recording. `n` is the class number used everywhere else (Class 0 is the induction on 21 Jun 2026). `modules.json` lists the modules with their date ranges.
