# web3.lifeitself.org: what to improve

Analysis by Claude (Fable), 2026-12-05, after the move to Flowershow. Evidence: GA4 + Search Console (search data only from Mar 2026), the repo, the live pages, and a test render with tree-render. Tasks are in this repo's Beads (epic "Site improvements after Flowershow move").

## 1. What the site is for now

It is a finished 2022 reference work, not a live project. Real traffic is about 150–300 sessions a month, and most real readers arrive from Google on a single concept or note page (technolibertarianism, endowment effect, AMM, deconstructing decentralization), not on the homepage, whose numbers are mostly bots. Search shows 6k–15k impressions a month but only 14–33 clicks, so the site is seen far more than it is visited. Those readers want a quick, trustworthy definition and then, at best, one good reason to read on. The second audience is Rufus himself and people he sends: they arrive at the homepage, About or guide wanting the map of the argument and the verdicts. So the site has two jobs: turn search visitors on a concept page into readers of the guide and claims, and give referred visitors the tree and the verdicts within one screen.

Spend should match the traffic: about two days of work in total, not a redesign.

## 2. Recommendations

### Do now

| # | What | Why (evidence) | Effort | Impact | How |
| --- | --- | --- | --- | --- | --- |
| 1 | Verdict table at the top of the guide, reused on the homepage | The verdicts ("False, high confidence") are the most distinctive thing on the site and sit 50+ lines down a 3,665-word page. /guide is the top real landing page (205 in 12 months). | S | H | A Markdown table in `guide/index.md`: claim, verdict, confidence, link to the section. Ten rows (5 full analyses, 5 deep dives). |
| 2 | "Written in 2022" framing, and fix stale copy | Home says "Latest releases"; About says "We're launching" and "currently $2.6 trillion". An undated crypto site reads as abandoned or wrong. | S | H | One line under the hero and on About: "Researched and written in 2022; kept online as a reference." Rename "Latest releases" to "Dialogues and essays". Keep "Get updates" only once the web3 newsletter form exists (crm-sqc); until then use "See the claims". |
| 3 | Give search visitors a next step on concept and note pages | Concept pages end in references and backlinks; nothing points to the guide. These are the main entry pages. | S–M | H | One scripted pass appending a short "Where next" line to the 180 concept files (guide, claims, concepts A–Z). For the top 15 search pages write it by hand, linking the specific claim (for example zero-sum game → `/claims/is-negative-sum`). |
| 4 | Rewrite titles and descriptions, and thicken, the top search pages | See section 5. | M | M | Frontmatter `title` and `description` on about 12 pages; expand the five thinnest. |
| 5 | Redraw the question tree, static, with links | See section 3. | M | H for referred readers | tree-render, SVG, on About, guide and homepage. |
| 6 | Rebuild the homepage around the tree, verdicts and concepts | See section 4. Currently three stock-illustration cards, a three-column "why" and two "get involved" boxes: much scroll, little material. | M | M | `index.md`, same `layout: plain` approach. |
| 7 | Fix nav | Seven items, yet Notes, where many readers land, is missing. Index and Contribute are low value (Contribute: the project is closed). | S | M | `config.json` nav: Guide, Claims, Concepts, Notes, Library, About. Move Index and Contribute to the footer or About. |
| 8 | Make the analytics answer "where do people go" | GA4 stream is still on the old domain and swamped by Singapore/China bots. Umami is already loaded. | S | M | Use Umami as the source of truth. Add `data-umami-event="home-tree"`, `home-verdict`, `concept-next` attributes to the new links (attributes need no page script). Fix the GA4 stream URL. Review after 6–8 weeks. |
| 9 | Default to light mode | Site defaults to dark; the Coggle trees, the three-layer diagram and most thumbnails are white-background images that glare on dark. | S | L–M | `theme.defaultMode: "light"`, keep the switch. |

### Later

- 10. Align the two claim structures. The six categories on `/claims` (Better Economy, Financial Liberty, Creative Destruction…) are not the six branches of the taxonomy tree (stable economy, opportunity for gain, freedom, wicked problems, transformed society, negatives). Pick the tree's and regroup `/claims` to match when the taxonomy tree is redrawn. M / M.
- 11. Redraw the taxonomy tree as the map on `/claims`, every leaf linked. M / M. Do it after the question tree proves the method.
- 12. A short "What happened next" note (FTX, Terra, how the 2022 verdicts held up). The material is half there (`notes/post-ftx-collapse`, `terra-crash-may-2022`). It is the only thing that would give the site news value and a reason to share it. M / M, and only if Rufus wants to write it.

### Don't bother

- A new theme or visual redesign. Letterpress reads well; the weak points are the homepage and the images, covered above. "Design could be better" is true but is not what holds the site back.
- An interactive (fold/unfold, JS) tree. See section 3.
- The Contribute and "Give us feedback" sections, the library page, and the 60-odd low-traffic notes.
- Chasing the duplicate page title on concept pages (the theme's title plus the Markdown H1 both render as `<h1>`) unless Flowershow has a one-line setting for it; check the docs, don't hand-edit 180 files.
- `/web3.html` (a raw Zotero report of the library, also public on the old site): link it from the library page.

## 3. Verdict on the tree

**Do it, static, with links. Not interactive.**

- **Why static.** The question tree is small: a root, 4 branches, 15 leaves. Nothing needs folding. tree-render's interactive view is parked (`--html` exists only in the legacy engine, and SKILL.md says not to use it). JS would force a standalone `.html` page with no site nav. Links give 90% of the value of "interactive".
- **Which tree.** The question tree ("What is the evaluation…") is the one to redraw first: it is the map of the whole site and fits tree-render's limits (3–5 branches, 2–4 leaves; one branch has 5, acceptable or merge two). The taxonomy tree has 6 branches and up to 11 leaves each: too big for the homepage; later, on `/claims` (item 11), probably `lanes` style or one tree per branch.
- **Content work needed.** The root is about 60 words; tree-render wants 8. Suggested: "What should we make of crypto and web3?" with the long version as caption. Each branch needs a bold lead (Aspirations, Evaluation, Background ideas, Wider sensemaking). This rewording is Rufus's call.
- **Where.** Full tree on About (replacing the Coggle PNG) and at the top of the guide. Homepage gets the same image as the second section. Add a `/tree` redirect to the About anchor so Rufus has one short URL to cite.
- **Build.** tree-render writes an SVG with real `<text>` elements (checked: 42 text nodes, embedded font, about 100 KB), but it has no link support: Markdown links are reduced to plain text. Two routes: (a) a small post-process script wrapping each `<text>` in `<a href>` from a mapping file; (b) better, add an optional `url` node field to tree-render (small feature, reusable for every Reason Commons tree). Then embed: first try the SVG inline in the `.md` page (raw HTML is allowed; test whether Flowershow keeps the SVG's `<style>` and `<a>`). If it is stripped, fall back to `<object data="/img/question-tree.svg">` with `target="_top"` on the links, or a plain `<img>` plus the mapping repeated as a linked list beneath. Keep the linked list anyway: it serves phones and search engines. Put the tree on a white card so it works in dark mode. Keep a PNG for the social card (`image:` frontmatter).

Sample mapping (all pages exist):

| Branch | Leaf | Link |
| --- | --- | --- |
| Aspirations: what problems and hopes does the movement talk to? | Inventory of aspirations | `/claims` (taxonomy) |
| | Political ideologies | `/concepts/technolibertarianism`, `/notes/post-state-technocracy`, `/notes/market-fundamentalism` |
| Evaluation: how would web3 address them, how else, what risks? | Matrix of claims | `/claims` |
| | Evaluation of the claims | `/guide` (verdict table) |
| | Non-web3 alternatives | `/notes/on-worker-cooperatives`, `/notes/ostrom-eight-principles-for-commons` |
| | Risks | `/claims/is-systemic-risk`, `/claims/is-predatory`, `/claims/is-environmental-footprint` |
| Background ideas | Key terms | `/concepts` (or `/concepts/web3`) |
| | Political theory | `/concepts/libertarianism`, `/concepts/decentralization` |
| | Economics and game theory | `/concepts/public-goods-problem`, `/concepts/zero-sum-game` |
| | Macroeconomics | `/notes/a-macroeconomics-perspective-on-cryptocurrencies`, `/concepts/money` |
| | Computer science | `/concepts/blockchain` |
| Wider sensemaking | Why the narrative is attractive | `/claims/is-narrative-economics`, `/notes/culture-of-crypto` |
| | Framework and method | `/guide/method`, `/about` |
| | Sharing, involving others | `/about` (drop `/contribute`) |

## 4. Homepage proposal

1. **Hero** (shorter). Title, one sentence, "A 2022 sensemaking project by Life Itself". Buttons: "Read the guide", "See the claims". Drop the stock illustration.
2. **The map.** The redrawn question tree, linked, with a one-line caption: "The questions we asked. Click any branch."
3. **What we found.** The verdict table, 5 full analyses plus a link to the 5 deep dives: claim, verdict, confidence.
4. **Start with a concept.** 12–16 linked chips: the eight foundational concepts from the guide plus the pages Google already sends people to (technolibertarianism, ponzinomics, AMM, MLM, artificial scarcity). Link to all 180.
5. **Dialogues and essays.** The existing featured grid, cut from 16 to 6, with "All notes".
6. **Claims by aspiration.** Six short cards, one per taxonomy branch, each naming 2–3 claims. Later replaced by the taxonomy tree.
7. **About, in three lines**, with links to About, method and the library. Replaces the three-column "Why this project" and both "get involved" boxes.

Rufus's "surface more material" is right: this goes from 4 real destinations to about 40 on one page, with less scroll.

## 5. Quick SEO wins

The pattern: positions 5–12 but click rates of 0.05–0.2%, far below normal for those positions. Google is showing these pages for definition queries and answering them itself, and the pages are thin (productive-asset 116 words, endowment-effect 136, zero-sum-game 179). Expect tens of extra clicks a month, not hundreds.

- **Technolibertarianism** (9,235 impressions, position 5.4, 17 clicks): the one real prize. Expand to 600–800 words (origins, cypherpunks, key figures, critiques, link to crypto) and title it "Technolibertarianism: meaning, history and critique".
- **Titles that promise the crypto angle**, which is what a general dictionary can't offer: "Productive vs non-productive assets: is crypto a productive asset?", "Artificial scarcity: NFTs, crypto and manufactured rarity", "Is crypto a multi-level marketing scheme?", "Is crypto a zero-sum game?", "Bonding curves in crypto, explained".
- **Descriptions**: write them by hand for the top 12 pages; the auto ones are the first sentence ("Crypto assets are a bubble.").
- **Thicken the five thinnest** to 300+ words with one worked example each, and add the "Where next" link (item 3).
- **Bonding curves** (5,989 impressions): it is raw notes. Add a 150-word plain summary at the top.
- **Leave AMM alone**: Binance and Uniswap own it.
- Check redirects from the old site's URLs are all in place (case-sensitive paths), since the rankings rest on them.

## 6. Open questions for Rufus

1. Is this an archive to polish once, or do you want to add a "what happened next" piece? That decides whether items 10–12 are worth doing.
2. Are you happy to reword the tree (8-word root, bold leads), or must it keep the 2022 wording?
3. Link support in tree-render: add a `url` field to the tool (my recommendation, reusable) or a one-off script for this site?
4. Is it right to retire Contribute and the "get involved" calls, given no one is maintaining the project?
