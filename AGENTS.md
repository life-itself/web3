# AGENTS.md

Making Sense of Crypto and Web3: Life Itself's guide, claims analysis, concepts and library on crypto and web3. Live at https://web3.lifeitself.org.

## Publishing

- The site is Markdown published with [Flowershow](https://flowershow.app) (Premium). Flowershow syncs from this GitHub repo (`main`) on every push, so pushing to `main` publishes.
- Site config is in `config.json` (nav, analytics, exclusions, redirects). Docs: https://flowershow.app/docs/reference/config-file.md. Never guess config keys; check the docs.
- `contentExclude` keeps `journal/`, `templates/`, `dao/` and `sandbox/` unpublished.
- The homepage is `index.md` (HTML + Tailwind with `layout: plain`). Listing pages use ` ```list ` blocks: `/all`, `/concepts`, `/notes`.
- Flowershow URLs are case-sensitive and spaces become `+`. Link with the exact filename case. Prefer root-absolute links (`/concepts/dao`).
- `<script>` does not run in `.md` pages. YouTube embeds use `![](https://www.youtube.com/watch?v=ID)`.
- Look: theme `lessflowery`, light only, styled in `custom.css` after reasoncommons.com (paper, Literata, IBM Plex, one green). The homepage is a classic landing page: full-width bands, each with a short headline, one sentence and a picture, alternating sides (scoped `.mks-*` classes, not Tailwind); keep text short there. The hero claims map animates in with CSS only. Under it sit the Life Itself and Seeds of Renaissance logos (`img/brand/`) and a Share menu (`<details>`, no script); its image, `img/tree/claims-map.png`, is the map with both logos, made from a small HTML card in headless Chrome. Flowershow redirects files to another host, so `download` links do not download: link the image to open in a new tab. The lessflowery theme caps `.layout-inner` at 45rem (`--width-content`), which squeezes the changelog list to a 400px text column; `custom.css` lifts it to 66rem on `/changelog` and narrows the date column. Flowershow compiles UnoCSS from class names, so a class that reads as a utility (e.g. `w3` = `width: 0.75rem`) gets styled: pick prefixes that can't.
- The question tree (`img/tree/question-tree.md`, About) and the claims map (`img/tree/claims-tree.md`, homepage and /claims) are tree-render sources (`--style dendrogram --font plex`); the SVG is inlined into the pages, with a text-tree fallback on phones.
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
