# Teleprompter

Markdown-driven teleprompter. Add a folder + `.md` file, run the generator, open `index.html`.

## Structure

```
teleprompter/
  index.html                 # the teleprompter app
  build-catalog.py           # scans folders, writes catalog.jsonl
  catalog.jsonl              # auto-generated — do not edit manually
  001-intro/
    intro.md
  002-overview/
    00-overview.md           # shown first, titled "Overview"
    01-submodule.md          # sub-script, titled "submodule"
  .github/workflows/
    build-catalog.yml        # regenerates catalog.jsonl on push
```

A folder can hold multiple `.md` files. Each becomes its own menu entry,
grouped under the folder's title. Prefix filenames with numbers
(`00-`, `01-`, ...) to control order — `00-overview.md` (or a file matching
the folder name) is treated as "Overview" and shown first; the rest appear
as indented sub-items.

## Add a new script

1. Create a new folder, e.g. `003-module/`
2. Add one or more markdown files inside it:
   - `00-overview.md` for the fly-over
   - `01-submodule.md`, `02-submodule.md` for submodules
3. Run:
   ```
   ./generate-manifest.sh
   ```
4. Commit and push — or just push and let the GitHub Action regenerate it for you.

## Markdown format

```markdown
# 002 – Module

`0:00–0:20 — INTRO`

Your script text here.

`0:20–1:00 — NEXT SECTION`

More script text.
```

Blank line between blocks = new paragraph. Backtick lines render as small grey timecodes.

## Running locally

Must be served over HTTP — `file://` blocks the `fetch()` calls.

```
cd teleprompter
python3 -m http.server 8000
```

Open `http://localhost:8000`.

