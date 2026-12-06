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

def stroke(d, w=16, sw=1.8):
    return f'<svg viewBox="0 0 24 24" width="{w}" height="{w}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'

def fill(d):
    return f'<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="currentColor"><path d="{d}"/></svg>'

# Lucide 'share' (ISC), the icon Substack uses
ICON_SHARE = '<path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"/><path d="M16 6l-4-4-4 4"/><path d="M12 2v13"/>'
ICON_LINK = '<path d="M10 14a4 4 0 0 0 5.66 0l3-3a4 4 0 0 0-5.66-5.66l-1 1"/><path d="M14 10a4 4 0 0 0-5.66 0l-3 3a4 4 0 0 0 5.66 5.66l1-1"/>'
ICON_IMAGE = '<rect x="3.5" y="4.5" width="17" height="15" rx="2"/><circle cx="9" cy="10" r="1.6"/><path d="m4.5 18 4.5-4.5 4 4 2.5-2.5 4 4"/>'
ICON_DOWN = '<path d="M12 4v11"/><path d="m7.5 10.5 4.5 4.5 4.5-4.5"/><path d="M5 19.5h14"/>'
ICON_MAIL = '<rect x="3.5" y="5.5" width="17" height="13" rx="2"/><path d="m4 7 8 6 8-6"/>'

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
        f'<button type="button" class="mks-js-native" data-act="native">{stroke(ICON_SHARE)}<span>Share…</span></button>',
        f'<button type="button" class="mks-js-only" data-act="copy-link">{stroke(ICON_LINK)}<span>Copy link</span></button>',
        f'<button type="button" class="mks-js-only" data-act="copy-image">{stroke(ICON_IMAGE)}<span>Copy image</span></button>',
        f'<button type="button" class="mks-js-only" data-act="download">{stroke(ICON_DOWN)}<span>Download image</span></button>',
        '<hr class="mks-js-only" />',
    ]
    rows += [f'<a href="{h}" target="_blank" rel="noopener" data-umami-event="map-share-{n.lower()}">{ic}<span>Share to {n}</span></a>' for n, h, ic in links]
    rows.append(f'<a href="mailto:?subject={quote(title)}&amp;body={quote(text + chr(10) + chr(10) + url)}" data-umami-event="map-share-email">{stroke(ICON_MAIL)}<span>Email</span></a>')
    body = '\n'.join(rows)
    return (f'<details class="mks-share" data-url="{url}" data-img="{img}" data-name="{name}" data-title="{title}" data-text="{text}">\n'
            f'<summary aria-label="Share this map" title="Share this map">{stroke(ICON_SHARE, 15, 2)}</summary>\n'
            f'<div class="mks-share-menu">\n{body}\n</div>\n</details>')

sharemenu = sharemenu_html('https://web3.lifeitself.org/', '/img/tree/claims-map.png', 'crypto-web3-claims-map.png',
                           'A map of the claims made for crypto and web3',
                           'What is claimed for crypto and web3? A map of the big claims, and the case against, each linked to the evidence.')
