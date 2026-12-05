# AGENTS.md

Making Sense of Crypto and Web3: Life Itself's guide, claims analysis, concepts and library on crypto and web3. Live at https://web3.lifeitself.org.

## Publishing

- The site is Markdown published with [Flowershow](https://flowershow.app) (Premium). Flowershow syncs from this GitHub repo (`main`) on every push, so pushing to `main` publishes.
- Site config is in `config.json` (nav, analytics, exclusions, redirects). Docs: https://flowershow.app/docs/reference/config-file.md. Never guess config keys; check the docs.
- `contentExclude` keeps `journal/`, `templates/`, `dao/` and `sandbox/` unpublished.
- The homepage is `index.md` (HTML + Tailwind with `layout: plain`). Listing pages use ` ```list ` blocks: `/all`, `/concepts`, `/notes`.
- Flowershow URLs are case-sensitive and spaces become `+`. Link with the exact filename case. Prefer root-absolute links (`/concepts/dao`).
- `<script>` does not run in `.md` pages. YouTube embeds use `![](https://www.youtube.com/watch?v=ID)`.
- Images live in `img/` (homepage, thumbnails), `assets/` (pasted images, PDFs) and `excalidraw/`. Files are stored in plain git (no Git LFS).
- Analytics: GA4 (`G-9DL50W4DN9`) and Umami (`umami.lifeitself.org`, Life Itself team).

## Git

Work on `main` and push when done; routine content changes need no branch or PR.

## Project tracking

The migration to Flowershow is the ops project `2633-web3-site-migration` (epic `ops-00o` in the `life-itself/ops` repo's Beads).

## Beads

Use Beads (`bd`) for issue tracking. Run `bd dolt pull` and `bd ready` at the start of a session. `git push` also pushes Beads through the pre-push hook; `bd dolt push` is the manual fallback. Run `bd dolt pull` after `git pull`.

## Changelog

At session end, only log new features or significant reader-facing changes
(behaviour, fixes to materially broken functionality, or public content).
Skip polish, tidying, and small fixes as standalone entries; include them only
as supporting detail in a larger feature or release announcement that qualifies
on its own. Planning/research/design must itself be a significant public
deliverable. When unsure, skip.

Use `changelog/YYYY-MM-DD-slug.md` with `date`/`title`/`promote` frontmatter:
a plain-text title, one or two reader-facing sentences, a live link where
available, and consider a screenshot for visual work. Substantial announcements
can use paragraphs or bullets. Omit internal implementation detail. For the
first entry or when the format is unclear, fetch and follow
https://raw.githubusercontent.com/life-itself/changelog/main/CONVENTION.md
