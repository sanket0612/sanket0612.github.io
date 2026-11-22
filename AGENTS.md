# AGENTS.md

Personal resume site with a small blog, published to GitHub Pages (https://sanket0612.github.io). `src/` is built into `dist/` by `scripts/build.py`.

## Map
- `src/`: everything you edit
  - `index.html`, `404.html`, `site.css`, `assets/`: the resume (Platform/Backend tabs via `data-view-content`)
  - `posts/YYYY-MM-DD-slug.md`: blog posts; front matter needs `title`, `date`, `standfirst`
  - `templates/`: `post.html`, `blog-index.html` (`{{placeholders}}` filled by the build)
  - `blog.css`, `blog.js`: article layout and the scroll tracker
- `scripts/build.py`: copies `src/` to `dist/` and renders posts to `dist/blog/`
- `.github/workflows/pages.yml`: builds and deploys on push to `main`
- `dist/`: generated and git-ignored; never edit

## Commands
- Build: `uv run scripts/build.py`
- Preview: `python3 -m http.server -d dist 8000`, then open http://localhost:8000/ (`?view=backend` opens the Backend tab)

## Rules
- Public wording only; no internal architecture or source links.
- Keep HTML/CSS/JS plain; the only build dependency is `markdown`.
- Default branch is `main`; use the `sanket0612` GitHub account.

## Response style
- Concise: 2-3 bullets, answer first.
- Offer more detail instead of volunteering it.
