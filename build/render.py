"""HTML templates. Each function renders one piece of a page from plain data."""
from html import escape
from features import feature_grid
from icons import icon_links, CODE, PLAY, DOC
import hashlib as _h, pathlib as _p
_A = _p.Path(__file__).resolve().parent.parent / 'assets'
ASSET_V = _h.sha1((_A / 'site.js').read_bytes() + (_A / 'site.css').read_bytes()).hexdigest()[:8]  # cache-bust: browsers kept the old site.js

RESUME = "assets/Nabeegh_Khan_Resume.pdf"
SITE = "https://nabeeghkhan.com/"
HEADSHOT = SITE + "assets/site/headshot.jpg"
# GoatCounter: cookie-free visit counts (his ask, 21 Dec). Fails silently until his account exists.
ANALYTICS = ('<script data-goatcounter="https://nabeeghkhan.goatcounter.com/count" async '
             'src="//gc.zgo.at/count.js"></script>')

THEME_BOOT = (
    "<script>(function(){var t=null;try{t=localStorage.getItem('theme')}catch(e){}"
    "document.documentElement.dataset.theme=t||(matchMedia('(prefers-color-scheme: dark)')"
    ".matches?'dark':'light')})();</script>"
)

SUN = ('<svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
       'stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2'
       'M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"/></svg>')
MOON = ('<svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3'
        'a7 7 0 0 0 9.8 9.8z"/></svg>')


def social_head(title, description, url):
    """Canonical link, Open Graph and Twitter card tags; the headshot is the preview image."""
    t, d = escape(title), escape(description)
    return (f'<link rel="canonical" href="{url}">\n'
            f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="Nabeegh Khan">\n'
            f'<meta property="og:title" content="{t}">\n<meta property="og:description" content="{d}">\n'
            f'<meta property="og:url" content="{url}">\n<meta property="og:image" content="{HEADSHOT}">\n'
            f'<meta property="og:image:alt" content="Nabeegh Khan">\n'
            f'<meta name="twitter:card" content="summary">\n<meta name="twitter:title" content="{t}">\n'
            f'<meta name="twitter:description" content="{d}">\n<meta name="twitter:image" content="{HEADSHOT}">')


def page(title, description, body, root="", url=SITE, head_extra=""):
    """Wrap a body in the shared document shell. root is '' or '../'; url is the page's canonical https URL."""
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="data:,">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
{social_head(title, description, url)}
{head_extra}{THEME_BOOT}
<link rel="stylesheet" href="{root}assets/site.css?v={ASSET_V}">
</head><body>
<a class="skip" href="#main">Skip to content</a>
{top_bar(root)}
<main id="main" class="wrap">
{body}
</main>
{footer(root)}
<script src="{root}assets/site.js?v={ASSET_V}" defer></script>
{ANALYTICS}
</body></html>
"""


def top_bar(root):
    nav = "".join(
        f'<a href="{root}index.html#{anchor}">{label}</a>'
        for anchor, label in (("research", "Research"), ("work", "Work"), ("skills", "Skills"),
                              ("experience", "Experience"), ("credentials", "Credentials"))
    )
    return (f'<header class="bar"><div class="wrap"><a class="home" href="{root}index.html">Nabeegh Khan</a>'
            f'<nav aria-label="Sections">{nav}</nav>{icon_links()}'
            f'<a class="btn resume" href="{root}{RESUME}">Resume</a>'
            f'<button class="theme" id="theme" type="button" aria-label="Switch theme">{SUN}{MOON}</button>'
            f'</div></header>')


def footer(root=""):
    return (f'<footer><div class="wrap"><span>Nabeegh Khan. Updated December 2026.</span>{icon_links()}'
            f'<a href="{root}{RESUME}">Resume</a>'
            f'<span class="foot-note">This site counts visits without cookies (GoatCounter).</span></div></footer>')


def chips(items):
    return '<div class="chips">' + "".join(f"<span>{escape(i)}</span>" for i in items) + "</div>"


def loop_video(src, poster, alt, root="", eager=False):
    """A muted preview loop with no player controls. It starts on load; site.js pauses it off screen and keeps
    it on its poster frame under reduced motion."""
    # Only the first loop on a page autoplays from the markup; the rest start the moment they scroll into view
    # (site.js), so the page does not download every clip before it is useful.
    start = 'autoplay preload="auto"' if eager else 'autoplay preload="metadata"'
    return (f'<video src="{root}{src}" poster="{root}{poster}" {start} muted loop playsinline '
            f'disablepictureinpicture controlslist="nodownload nofullscreen noremoteplayback" '
            f'data-loop aria-label="{escape(alt)}"></video>')


def card_media(card, root):
    if card.get("loop"):
        return loop_video(card["loop"], card["poster"], card["alt"], root)
    cls = ' class="fit"' if card.get("fit") else ""
    return f'<img{cls} src="{root}{card["image"]}" alt="{escape(card["alt"])}" loading="lazy">'


def action_links(links):
    """links: list of (kind, label, url); kind is code, demo or doc."""
    icon = {"code": CODE, "demo": PLAY, "doc": DOC}
    return ('<div class="acts">' + "".join(
        f'<a href="{u}">{icon[k]}<span>{escape(t)}</span></a>' for k, t, u in links) + "</div>") if links else ""


def evidence(items, heading="Advanced features and production evidence"):
    """items: list of (claim html, evidence label, url or '')."""
    if not items:
        return ""
    rows = "".join(f'<li>{c}' + (f' <a href="{u}">{escape(lbl)}</a>' if u else
                                  (f' <span class="src">{escape(lbl)}</span>' if lbl else "")) + "</li>"
                   for c, lbl, u in items)
    return f'<div class="evidence"><h4>{heading}</h4><ul>{rows}</ul></div>'


def details(items):
    """The full evidence list, collapsed under the feature grid on a project page."""
    if not items:
        return ""
    return f'<details class="more-ev"><summary>Details</summary>{evidence(items, "Evidence")}</details>'


def project_card(card, root=""):
    href = f'{root}projects/{card["slug"]}.html'
    metric = f'<div class="metric">{card["metric"]}</div>' if card.get("metric") else ""
    label = f'<div class="media-note">{card["media_note"]}</div>' if card.get("media_note") else ""
    ev = feature_grid(card.get("features", []), "Production features") if card.get("features") else ""
    return (f'<article class="proj"><div class="media">{card_media(card, root)}{label}</div>'
            f'<div class="text"><h3><a href="{href}">{card["title"]}</a></h3>'
            f'<div class="role">{card["role"]}</div><p>{card["summary"]}</p>{metric}{ev}'
            f'{chips(card["stack"])}'
            f'{action_links(card.get("acts", []) + [("doc", "Case study", href)])}</div></article>')


def figure(item, root):
    """item: dict(src, caption, kind in image|video, light)."""
    src = f'{root}{item["src"]}'
    cls = ' class="light"' if item.get("light") else ""
    if item.get("kind") == "loop":
        media = loop_video(item["src"], item["poster"], item["caption"], root)
    elif item.get("kind") == "video":
        poster = f' poster="{root}{item["poster"]}"' if item.get("poster") else ""
        media = (f'<video src="{src}"{poster} controls muted playsinline preload="metadata" '
                 f'aria-label="{escape(item["caption"])}"></video>')
    else:
        media = (f'<a class="zoom" href="{src}" target="_blank" rel="noopener" '
                 f'title="Open full size"><img src="{src}" alt="{escape(item["caption"])}" loading="lazy"></a>')
    return f'<figure{cls}>{media}<figcaption>{item["caption"]}</figcaption></figure>'


def gallery(heading, intro, items, root, extra=""):
    if not items and not extra:
        return ""
    lead = f'<p class="intro">{intro}</p>' if intro else ""
    sid = heading.split()[0].lower()
    return (f'<section class="gallery" id="{sid}"><h2>{heading}</h2>{lead}{extra}'
            + "".join(figure(i, root) for i in items) + "</section>")


def flow(lanes):
    """lanes: list of (title, [steps]). Drawn as HTML boxes and arrows."""
    out = ['<div class="flow" role="img" aria-label="Architecture">']
    for title, steps in lanes:
        parts = []
        for n, s in enumerate(steps):
            if n:
                parts.append('<li class="arr" aria-hidden="true">&rarr;</li>')
            parts.append(f"<li>{s}</li>")
        out.append(f'<div class="lane"><b>{title}</b><ol>{"".join(parts)}</ol></div>')
    out.append("</div>")
    return "".join(out)


def media_sections(p, root):
    """Demo, Screenshots, Figures and diagrams; figures lead on pages without a demo when figs_first."""
    demo = gallery("Demo", p.get("demo_intro", ""), p.get("demo", []), root)
    shots = gallery("Screenshots", p.get("shots_intro", "Real captures of the running application."),
                    p.get("shots", []), root)
    figs = gallery("Figures and diagrams", p.get("figs_intro", ""), p.get("figs", []), root,
                   extra=p.get("figs_extra", ""))
    return [demo, figs, shots] if p.get("figs_first") else [demo, shots, figs]


def project_page(p):
    root = "../"
    links_html = action_links([("demo" if "Demo" in t or "demo" in t else "code", t, u)
                               for t, u in p.get("links", [])])
    glance = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in p["glance"])
    card = p.get("card") or {}
    note = f'<div class="media-note">{card["media_note"]}</div>' if card.get("media_note") else ""
    # When the demo is the same clip as the card loop, show it once, as a loop in the Demo section.
    for d in p.get("demo", []):
        if card.get("loop") and d.get("src") == card["loop"]:
            d.update(kind="loop", poster=d.get("poster") or card["poster"])
    dup = any(d.get("src") == card.get("loop") for d in p.get("demo", []))
    preview = (f'<div class="preview">{loop_video(card["loop"], card["poster"], card["alt"], root)}{note}</div>'
               if card.get("loop") and not dup else "")
    body = (f'<p class="crumb"><a href="{root}index.html#{p["section"]}">Back to all work</a></p>'
            f'<div class="phead"><h1>{p["title"]}</h1><p class="one">{p["one"]}</p>'
            f'<div class="role">{p["role"]}</div></div>{links_html}'
            f'{p.get("callout", "")}{preview}<dl class="glance">{glance}</dl>{chips(p["stack"])}'
            f'{feature_grid(p.get("features", []))}{details(p.get("evidence", []))}'
            + "".join(media_sections(p, root)))
    return page(f'{p["plain_title"]} | Nabeegh Khan', p["one_plain"], body, root,
                url=f'{SITE}projects/{p["slug"]}.html')
