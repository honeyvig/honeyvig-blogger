# HoneyVig Blogger → GitHub Archive

Hourly automatic sync of public posts from https://honeyvig.blogspot.com/ into this repository.

## Schedule
GitHub Actions checks once per hour at minute 7 (UTC), approximately **:37 India Standard Time**. GitHub may delay scheduled starts during high load. The workflow can also be started manually from the Actions tab. Your Windows PC does not need to be running.

## What each post creates
For every Blogger post, the sync keeps the readable archive and creates one importable Python data module:

- `posts/YYYY/MM/POST_ID/` — README, metadata JSON and original article HTML
- `python_posts/POST_ID.py` — a Python module containing the post title, Blogger URL, publication/update dates, labels, HTML and Markdown content

Post IDs make filenames stable, even if a Blogger title changes. Repeated hourly checks do not create duplicate files or commits when content has not changed. If a post is edited, its existing Python module and archive are updated.

## Workflow
`.github/workflows/blogger-sync.yml` runs `scripts/sync_blogger.py`, validates it with `py_compile`, and commits changed archive and Python files using GitHub Actions' built-in token.

## First run / manual run
1. Open the repository **Actions** tab.
2. Select **Hourly HoneyVig Blogger Sync**.
3. Choose **Run workflow**.
4. Check the run summary, `posts/INDEX.md` and `python_posts/`.

## Run locally
Python 3.10+; no third-party packages are required.

```bash
python -m py_compile scripts/sync_blogger.py
python scripts/sync_blogger.py
```

Windows PowerShell:
```powershell
$env:BLOG_URL = "https://honeyvig.blogspot.com/"
python scripts/sync_blogger.py
```

In repository Settings → Actions → General, allow workflows to read and write repository contents. Scheduled workflows run from the default branch.

## Content rights
Archive only articles and media you own or are authorised to republish. The original Blogger URL remains attached to each archived post.
