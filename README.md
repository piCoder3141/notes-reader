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

## Highlights, notes and bookmarks

- **Highlight:** long-press a word, drag the two handles to adjust, then pick a colour. Tap a highlight later to change its colour, add or edit a note, copy it, or delete it.
- **Notes:** a highlight with a note shows a dotted underline. Notes can be up to 2000 characters.
- **Bookmarks:** open the menu (tap the middle of the screen) and tap the bookmark icon. A small ribbon shows on bookmarked pages.
- **List:** the speech-bubble icon in the menu lists every highlight, note and bookmark in the current note. Tap one to jump to it.
- **All notes at once:** on the notes screen, tap *Highlights and notes* (it appears once you have any). It lists everything grouped by note, with filters for notes, each colour and bookmarks, plus search over highlighted text, your notes and note titles. Tap an item to open that note at the exact spot. The back button returns to the list.
- **Formulas:** copying a highlight that includes a rendered formula gives its LaTeX source.
- **Backup:** annotations live only in this browser. On the notes screen, use *Export highlights and notes* to save a JSON file and *Import backup* to restore it (it merges, newest edit wins). Do this now and then, because clearing the browser's site data deletes them.

Annotations are stored separately from the notes, so syncing from GitHub never touches them. If a note is edited, each highlight is re-found by its text. A highlight whose text no longer exists is listed as "could not be found" with a Remove button, and is never deleted automatically.
Highlighting uses the CSS Custom Highlight API (Chrome and Edge 105 and later, and recent versions of Safari and Firefox). Without it the reader still works, but long-press does nothing.

## Updates

The app asks for a new version each time it opens. After a deploy, open the app once to download the update and once more to run it.

## CFA notes checks

`python3 tools/cfa/check_notes.py` validates the notes in `notes/cfa-l1/`: HTML, LaTeX (compiled with the app's own KaTeX) and every calculated number.
