# HoneyVig Blogger Archive

Daily automatic archive of public posts from https://honeyvig.blogspot.com/ into this repository.

## Schedule
GitHub Actions runs every day at approximately **08:47 India Standard Time (03:17 UTC)** and can also be triggered manually from the Actions tab. GitHub may delay scheduled runs during periods of high load. Your Windows PC does not need to be running.

## Layout

```text
.github/workflows/blogger-sync.yml
scripts/sync_blogger.py
posts/INDEX.md
posts/YYYY/MM/BLOGGER_POST_ID/
  README.md
  metadata.json
  article.html
```

Each public post is archived in a stable folder based on its Blogger post ID. Changed articles are updated; unchanged articles do not create a commit. Archived folders are not deleted if a post later disappears from the public feed.

## First run
1. Open the repository **Actions** tab.
2. Select **Daily HoneyVig Blogger Sync**.
3. Choose **Run workflow**.
4. Check the workflow summary and the `posts/INDEX.md` file.
5. Daily sync then runs automatically.

The workflow uses its built-in GitHub Actions token and requires no Blogger API key or personal access token.

## Run locally
Python 3.10+; no third-party packages are required.

```bash
python scripts/sync_blogger.py
```

Windows PowerShell:
```powershell
$env:BLOG_URL = "https://honeyvig.blogspot.com/"
python scripts/sync_blogger.py
```

## Troubleshooting
- In repository Settings → Actions → General, allow workflows to read and write repository contents.
- Scheduled workflows run from the default branch.
- If the feed returns no posts, check that the blog is public and Blogger's public feed is enabled.
- The schedule is approximate; GitHub does not guarantee execution at the exact minute.
- This workflow only reads Blogger and writes to GitHub. It never edits, publishes or deletes Blogger posts.

## Content rights
Public accessibility does not itself grant republication rights. Archive only articles and media you own or are authorised to republish. See [CONTENT-LICENSE.md](CONTENT-LICENSE.md).
