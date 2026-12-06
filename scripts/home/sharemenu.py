from urllib.parse import quote
from paths import PATHS

# Geometry of the claims map (measured in Chrome from claims-tree.svg): left edge of the root label, baseline of the last line.
G_RAW = dict(vbw=1189, vbh=1150, root_left=40.0, baseline=1105.53)
LOGO_H = 44  # both logos this tall, in map units
_avail = G_RAW['vbw'] - G_RAW['root_left']
G = dict(vbw=G_RAW['vbw'], vbh=G_RAW['vbh'],
         left=round(G_RAW['root_left'] / G_RAW['vbw'] * 100, 3),
         bottom=round((G_RAW['vbh'] - G_RAW['baseline']) / G_RAW['vbh'] * 100, 3),
         wli=round(LOGO_H * 300 / 119 / _avail * 100, 3),
         wsor=round(LOGO_H * 640 / 113 / _avail * 100, 3),
         gap=round(30 / _avail * 100, 3))

# Copied from Substack's share menu (measured 2026-12-06): Lucide line icons (ISC) at 16px, stroke 2, each in a 24px box;
# brand marks at 16px; the trigger is Lucide 'share' at 14px.
def stroke(d, w=16):
    return f'<svg viewBox="0 0 24 24" width="{w}" height="{w}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'

def fill(d):
    return f'<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="currentColor"><path d="{d}"/></svg>'

def ico(svg):
    return f'<i class="mks-ico">{svg}</i>'

ICON_SHARE = '<path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"/><polyline points="16 6 12 2 8 6"/><line x1="12" x2="12" y1="2" y2="15"/>'
ICON_LINK = '<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>'
ICON_IMAGE = '<rect width="18" height="18" x="3" y="3" rx="2" ry="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/>'
ICON_DOWN = '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/>'
ICON_MAIL = '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>'

def sharemenu_html(url, img, name, title, text):
    u = quote(url, safe='')
    links = [
        ('LinkedIn', 'https://www.linkedin.com/sharing/share-offsite/?url=' + u, fill(PATHS['linkedin'])),
        ('Bluesky', 'https://bsky.app/intent/compose?text=' + quote(text + ' ' + url), fill(PATHS['bluesky'])),
        ('X', 'https://twitter.com/intent/tweet?text=' + quote(text) + '&amp;url=' + u, fill(PATHS['x'])),
        ('Facebook', 'https://www.facebook.com/sharer/sharer.php?u=' + u, fill(PATHS['facebook'])),
        ('WhatsApp', 'https://wa.me/?text=' + quote(text + ' ' + url), fill(PATHS['whatsapp'])),
    ]
    rows = [
        f'<button type="button" class="mks-js-native" data-act="native">{ico(stroke(ICON_SHARE))}<span>Share…</span></button>',
        f'<button type="button" class="mks-js-only" data-act="copy-link">{ico(stroke(ICON_LINK))}<span>Copy link</span></button>',
        f'<button type="button" class="mks-js-only" data-act="copy-image">{ico(stroke(ICON_IMAGE))}<span>Copy image</span></button>',
        f'<button type="button" class="mks-js-only" data-act="download">{ico(stroke(ICON_DOWN))}<span>Download image</span></button>',
        '<hr class="mks-js-only" />',
    ]
    rows += [f'<a href="{h}" target="_blank" rel="noopener" data-umami-event="map-share-{n.lower()}">{ico(ic)}<span>Share to {n}</span></a>' for n, h, ic in links]
    rows.append(f'<a href="mailto:?subject={quote(title)}&amp;body={quote(text + chr(10) + chr(10) + url)}" data-umami-event="map-share-email">{ico(stroke(ICON_MAIL))}<span>Email</span></a>')
    body = '\n'.join(rows)
    return (f'<details class="mks-share" data-url="{url}" data-img="{img}" data-name="{name}" data-title="{title}" data-text="{text}">\n'
            f'<summary aria-label="Share this map" title="Share this map">{stroke(ICON_SHARE, 14)}</summary>\n'
            f'<div class="mks-share-menu">\n{body}\n</div>\n</details>')

sharemenu = sharemenu_html('https://web3.lifeitself.org/', '/img/tree/claims-map.png', 'crypto-web3-claims-map.png',
                           'A map of the claims made for crypto and web3',
                           'What is claimed for crypto and web3? A map of the big claims, and the case against, each linked to the evidence.')
