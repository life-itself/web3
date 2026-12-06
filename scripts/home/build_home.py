# Builds index.md (the homepage) from the claims map SVG and the lists below. Run: python3 scripts/home/build_home.py
# Never hand-edit index.md: change this file and run it.
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sharemenu import G, sharemenu
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..') + '/'
svg = open(root + 'img/tree/claims-tree.svg').read()
svg = re.sub(r'<\?xml[^>]*>\s*', '', svg)
svg = re.sub(r'@font-face\{[^}]*\}', '', svg)  # page already loads IBM Plex Sans
svg = re.sub(r'\swidth="\d+(\.\d+)?" height="\d+(\.\d+)?"', ' ', svg, count=1)
svg = svg.replace('role="img" aria-label="What is claimed for crypto and web3?"', 'role="img" aria-label="Map of the claims made for and against crypto and web3, grouped by aspiration; each claim links to our analysis of it"', 1)
_n = [0]
def _idx(m):
    _n[0] += 1
    return f'<a class="tr-link" style="--i:{_n[0]}"'
svg = re.sub(r'<a class="tr-link"', _idx, svg)
svg = '\n'.join(l for l in svg.splitlines() if l.strip())

src = open(root + 'img/tree/claims-tree.md').read()
items = re.findall(r'^( *)- (.*)$', src, re.M)
def md(s):
    s = re.sub(r'\*\*\[(.*?)\]\((.*?)\)\*\*', r'<a href="\2"><b>\1</b></a>', s)
    s = re.sub(r'\[(.*?)\]\((.*?)\)', r'<a href="\2">\1</a>', s)
    s = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', s)
    return s.replace('https://web3.lifeitself.org', '')
rows = []
lvl = [len(i[0]) // 2 for i in items]
for k, (ind, text) in enumerate(items):
    d = lvl[k]
    if d == 0:
        rows.append(f'<div class="q">{md(text)}</div>'); continue
    last = True
    for j in range(k + 1, len(items)):
        if lvl[j] < d: break
        if lvl[j] == d: last = False; break
    branch = '└─ ' if last else '├─ '
    prefix = ''
    if d == 2:
        p = max(j for j in range(k) if lvl[j] == 1)
        plast = all(lvl[j] != 1 for j in range(p + 1, len(items)))
        prefix = '   ' if plast else '│  '
    rows.append(f'<div>{prefix}{branch}{md(text)}</div>')
texttree = '\n'.join(rows)

verdicts = [
 ('claim-bitcoin-will-and-should-become-the-new-gold-standard', 'Bitcoin will (and should) become the new gold standard', 'False', 'High'),
 ('claim-crypto-will-provide-better-payment-and-remittance-services', 'Crypto will provide better payment and remittance services', 'Largely false', 'High'),
 ('claim-crypto-can-help-solve-the-public-goods-problem', 'Crypto can help solve the public goods problem', 'False', 'High'),
 ('claim-web3-can-help-revolutionize-cooperation', 'Web3 can help revolutionize cooperation', 'Largely false', 'Medium-high'),
 ('claim-crypto-can-provide-better-means-of-financializing-non-financial-value', 'Crypto can provide better means of financializing non-financial value', 'Largely false', 'Medium-high'),
]
vrows = '\n'.join(f'<tr><td class="mks-claim"><a href="/guide#{a}" data-umami-event="home-verdict">{t}</a></td><td class="mks-verdict">{v}</td><td class="mks-conf">{c}</td></tr>' for a, t, v, c in verdicts)

concepts = [('web3','Web3'),('blockchain','Blockchain'),('bitcoin','Bitcoin'),('ethereum','Ethereum'),('nft','NFT'),('dao','DAO'),('defi','DeFi'),('stablecoin','Stablecoin'),('cryptoasset','Cryptoasset'),('mining','Mining'),('decentralization','Decentralization'),('technolibertarianism','Technolibertarianism'),('ponzinomics','Ponzinomics'),('mlm','MLM'),('artificial-scarcity','Artificial scarcity'),('zero-sum-game','Zero-sum game'),('public-goods-problem','Public goods problem'),('amm','AMM')]
crows = '\n'.join(f'<li><a href="/concepts/{s}" data-umami-event="home-concept">{n}</a></li>' for s, n in concepts)

dialogues = [
 ('post-ftx-collapse', 'Post FTX collapse reflections on crypto', 'Stephen Diehl · Nov 2022', '/img/ftx_image.jpeg'),
 ('cory-doctorow-on-blockchain', 'Cory Doctorow on blockchain, crypto and web3', 'Cory Doctorow · Apr 2022', '/img/cory-doctorow-on-blockchain-thumbnail.jpg'),
 ('samer-hassan', 'Decentralization, platform monopolies and web3', 'Samer Hassan · Jul 2022', '/img/decentralization-monopolies-thumbnail.jpg'),
 ('in-conversation-with-hypha', 'Hypha DAO and Life Itself in conversation', 'Hypha DAO · Jul 2022', '/img/in-conversation-with-hypha.jpg'),
 ('jeff-emmett-on-regenerative-finance', 'Regenerative finance and web3 for public goods', 'Jeff Emmett · Jul 2022', '/img/regenerative-finance.jpg'),
 ('pia-mancini-open-collective-dialogue', 'Open Collective, steward ownership and exit to community', 'Pia Mancini · Apr 2022', '/img/Pia%20Mancini%20Thumbnail.jpg'),
 ('on-the-potential-of-DAOs-and-Web3', 'On the potential of DAOs and web3', 'Jordan Hall · Mar 2022', '/img/Potential_of_DAOs_Thumb_ko4vpa.png'),
 ('on-worker-cooperatives', 'Worker cooperatives and DAOs', 'Stephen Reid · Jun 2022', '/img/on-worker-cooperatives.png'),
]
drows = '\n'.join(f'<a class="mks-card" href="/notes/{s}"><img src="{im}" alt="" loading="lazy" /><span class="mks-label">{m}</span><span class="mks-card-title">{t}</span></a>' for s, t, m, im in dialogues[:4])

shelf = [
 ('The Libertarian Fantasies of Cryptocurrencies', 'Martin Wolf · Financial Times, 2019'),
 ('On Blockchain and Trust', 'Bruce Schneier · 2019'),
 ('The Old Allure of New Money', 'Robert Shiller · 2018'),
 ('The Encrypted Threat: Bitcoin’s Social Cost and Regulatory Responses', 'Bindseil, Papsdorf and Schaaf · 2022'),
 ('Cyberlibertarianism: The Extremist Foundations of “Digital Freedom”', 'David Golumbia · 2013'),
]
srows = '\n'.join(f'<li><span class="mks-shelf-title">{t}</span><span class="mks-label">{m}</span></li>' for t, m in shelf)

page = f'''---
title: Making Sense of Crypto and Web3
description: "Life Itself's guide to crypto and web3: the big claims made for it, our verdicts on each, and plain introductions to 180 key concepts."
image: /img/social-preview.png
layout: plain
showToc: false
---

<div class="mks">
<section class="mks-band mks-hero">
<div class="mks-in mks-split mks-split-hero">
<div class="mks-hero-text">
<p class="mks-label mks-byline"><img src="/img/life-itself-logo.svg" alt="" width="22" height="22" /> A project of <a href="https://lifeitself.org/">Life Itself</a></p>
<h1 class="mks-h1">Making sense of crypto and web3</h1>
<p class="mks-lede">We took the biggest claims made for crypto, built the strongest case for each with experts on both sides, and evaluated them.</p>
<p class="mks-cta"><a class="mks-btn" href="/guide" data-umami-event="home-cta-guide">Read the guide</a> <a class="mks-btn mks-btn-2" href="/claims" data-umami-event="home-cta-claims">Explore the claims</a></p>
<p class="mks-label mks-hint">The map of claims. Click any one to read what we found.</p>
</div>
<div class="mks-hero-map">
<div class="mks-tree-text">
{texttree}
</div>
<div class="mks-tree mks-tree-svg" style="--mks-ar:{G['vbw']}/{G['vbh']}">
{svg}
<div class="mks-map-foot" style="left:{G['left']}%;bottom:{G['bottom']}%">
<a class="mks-map-logo" href="https://lifeitself.org/" style="width:{G['wli']}%"><img src="/img/brand/life-itself-logotype.png" alt="Life Itself" width="300" height="119" /></a>
<a class="mks-map-logo" href="https://seedsofrenaissance.org/" style="width:{G['wsor']}%;margin-left:{G['gap']}%"><img src="/img/brand/seeds-of-renaissance-logo.png" alt="Seeds of Renaissance" width="640" height="113" /></a>
{sharemenu}
</div>
</div>
</div>
</div>
</section>
<section class="mks-band mks-stats">
<div class="mks-in mks-statrow">
<a href="/guide"><b>10</b><span>major claims evaluated in depth</span></a>
<a href="/claims"><b>39</b><span>questions answered with evidence</span></a>
<a href="/concepts"><b>180</b><span>concepts plainly explained</span></a>
<a href="/notes"><b>20+</b><span>dialogues with experts and critics</span></a>
</div>
</section>
<section class="mks-band">
<div class="mks-in mks-split">
<div class="mks-text">
<p class="mks-label">The guide</p>
<h2 class="mks-h2">Clear verdicts on the boldest claims</h2>
<p class="mks-body">Each claim is broken into the parts it rests on, then judged, with full references.</p>
<p class="mks-cta"><a class="mks-btn mks-btn-2" href="/guide">Read the guide</a></p>
</div>
<div class="mks-wide mks-panel">
<table class="mks-verdicts">
<thead><tr><th>Claim</th><th>Verdict</th><th>Confidence</th></tr></thead>
<tbody>
{vrows}
</tbody>
</table>
</div>
</div>
</section>
<section class="mks-band mks-tint">
<div class="mks-in mks-split mks-split-flip">
<div class="mks-wide">
<ul class="mks-concepts">
{crows}
</ul>
</div>
<div class="mks-text">
<p class="mks-label">Concepts</p>
<h2 class="mks-h2">180 ideas, plainly explained</h2>
<p class="mks-body">From blockchain and DAOs to public goods and the nature of money. Short, neutral and referenced.</p>
<p class="mks-cta"><a class="mks-btn mks-btn-2" href="/concepts">Browse the concepts</a></p>
</div>
</div>
</section>
<section class="mks-band">
<div class="mks-in mks-split">
<div class="mks-text">
<p class="mks-label">Dialogues</p>
<h2 class="mks-h2">Conversations with people who know</h2>
<p class="mks-body">Technologists, economists, founders and critics, in their own words.</p>
<p class="mks-cta"><a class="mks-btn mks-btn-2" href="/notes">See all dialogues</a></p>
</div>
<div class="mks-wide mks-cards">
{drows}
</div>
</div>
</section>
<section class="mks-band mks-tint">
<div class="mks-in mks-split mks-split-flip">
<div class="mks-wide">
<ul class="mks-shelf">
{srows}
</ul>
</div>
<div class="mks-text">
<p class="mks-label">The library</p>
<h2 class="mks-h2">The best sources, in one place</h2>
<p class="mks-body">The articles, papers and books behind the work, collected in an open library.</p>
<p class="mks-cta"><a class="mks-btn mks-btn-2" href="/library">Open the library</a></p>
</div>
</div>
</section>
<section class="mks-band">
<div class="mks-in mks-split">
<div class="mks-text">
<p class="mks-label">Our approach</p>
<h2 class="mks-h2">Beneath the daily noise</h2>
<p class="mks-body">We worked a layer down from the news: the claims, the hopes behind them, and the ideas they depend on.</p>
<p class="mks-cta"><a class="mks-btn mks-btn-2" href="/about">About the project</a> <a class="mks-btn mks-btn-3" href="/guide/method">Our method →</a></p>
</div>
<div class="mks-wide mks-figure">
<a href="/about"><img src="/excalidraw/sensemaking-3-layers-2022-03-04.excalidraw.svg" alt="Sketch of three layers: the everyday infosphere, the claims beneath it, and the concepts beneath those" loading="lazy" /></a>
</div>
</div>
</section>
<section class="mks-band mks-close">
<div class="mks-in">
<h2 class="mks-h2">Start with the guide</h2>
<p class="mks-cta"><a class="mks-btn" href="/guide">Read the guide</a> <a class="mks-btn mks-btn-2" href="/claims">Explore the claims</a></p>
<p class="mks-label mks-byline"><img src="/img/life-itself-logo.svg" alt="" width="22" height="22" /> A project of <a href="https://lifeitself.org/">Life Itself</a></p>
</div>
</section>
</div>
'''
open(root + 'index.md', 'w').write(page)
print(len(page))
