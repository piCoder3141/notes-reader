# Markdown Reader

A Kindle-style reader for Markdown and HTML notes, with reflowing text and LaTeX math.
It installs as an app from Chrome and works offline.

## Adding notes

1. Put `.md`, `.markdown`, `.txt` or `.html` files in the `notes/` folder (subfolders are fine).
2. Commit and push to `main`.
3. After about a minute, open the app and tap **Sync**. It also syncs on launch.

Everything in `notes/` is public at the site URL. Keep private notes out of this repo.

## One-time setup

In the repo, go to Settings, then Pages, and set Source to **GitHub Actions**.
Every push then rebuilds the notes index and publishes the site.

Without Actions, run `python3 tools/make_index.py` before each commit and use
Settings, Pages, Deploy from a branch. Delete `.github/workflows/pages.yml` in that case.

## CFA notes checks

`python3 tools/cfa/check_notes.py` validates the notes in `notes/cfa-l1/`: HTML, LaTeX (compiled with the app's own KaTeX) and every calculated number.
