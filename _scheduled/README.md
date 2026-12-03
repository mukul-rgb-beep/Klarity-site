# Queued blog posts

Each folder here is one approved post waiting for its date: `YYYY-MM-DD-<slug>/` with
`package.json`, `post.html`, `card.html` and optional `assets/`. This folder is not deployed
(`.assetsignore`), so drafts are readable on GitHub but 404 on www.klaritydisk.com.

The "Publish scheduled posts" workflow runs daily at 09:00 IST and publishes anything due. It runs again at 12:17 and 15:47 IST, because GitHub can start a scheduled run hours late or skip it; a run with nothing due changes nothing.
Validate locally before pushing: `python3 .github/scripts/publish.py check`.
Preview a publish: `python3 .github/scripts/publish.py publish --date YYYY-MM-DD --dry-run`.
Store links in a post go through the counted forwarding links in `_redirects` (`/go/nav` in the nav,
`/go/post` in the article, `/go/blog` in a post that has the product card), each with `rel="nofollow"`;
`publish.py check` refuses a direct App Store link.
Publishing also rewrites the homepage's "Latest from the blog" row (the three newest posts, between the
LATEST-POSTS markers in `index.html`); do not edit those lines by hand or aim an inbound link at them.
After an edit to the blog index, run `python3 .github/scripts/latest.py`.
Design: Klarity repo, docs/superpowers/specs/2026-09-29-scheduled-blog-publishing-design.md.

Optional in package.json: `"x_post": "text"`, the post for X, approved with the article. The link is
added automatically, so leave it out of the text (limit 256 by X's count). On publish day the
"Published" issue carries a one-click Share on X link with this text (or the headline). If the
X_API_KEY / X_API_SECRET / X_ACCESS_TOKEN / X_ACCESS_SECRET secrets are ever set, the workflow
posts it through the X API instead (pay-per-use). Every post also gets the reader share bar
(blogpub/share.py) when it is published.
