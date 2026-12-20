"""HTML templates. Each function renders one piece of a page from plain data."""
from html import escape
from icons import icon_links, CODE, PLAY, DOC

RESUME = "assets/Nabeegh_Khan_Resume.pdf"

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


def page(title, description, body, root=""):
    """Wrap a body in the shared document shell. root is '' or '../'."""
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="data:,">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
{THEME_BOOT}
<link rel="stylesheet" href="{root}assets/site.css">
</head><body>
<a class="skip" href="#main">Skip to content</a>
{top_bar(root)}
<main id="main" class="wrap">
{body}
</main>
{footer(root)}
<script src="{root}assets/site.js" defer></script>
</body></html>
"""


def top_bar(root):
    nav = "".join(
        f'<a href="{root}index.html#{anchor}">{label}</a>'
        for anchor, label in (("research", "Research"), ("work", "Work"), ("skills", "Skills"),
                              ("experience", "Experience"), ("education", "Education"))
    )
    return (f'<header class="bar"><div class="wrap"><a class="home" href="{root}index.html">Nabeegh Khan</a>'
            f'<nav aria-label="Sections">{nav}</nav>{icon_links()}'
            f'<a class="btn resume" href="{root}{RESUME}">Resume</a>'
            f'<button class="theme" id="theme" type="button" aria-label="Switch theme">{SUN}{MOON}</button>'
            f'</div></header>')


def footer(root=""):
    return (f'<footer><div class="wrap"><span>Nabeegh Khan. Updated December 2026.</span>{icon_links()}'
            f'<a href="{root}{RESUME}">Resume</a></div></footer>')


def chips(items):
    return '<div class="chips">' + "".join(f"<span>{escape(i)}</span>" for i in items) + "</div>"


def loop_video(src, poster, alt, root=""):
    """A muted preview loop. site.js plays it only while it is on screen and never under reduced motion."""
    return (f'<video src="{root}{src}" poster="{root}{poster}" muted loop playsinline preload="none" '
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


def project_card(card, root=""):
    href = f'{root}projects/{card["slug"]}.html'
    metric = f'<div class="metric">{card["metric"]}</div>' if card.get("metric") else ""
    label = f'<div class="media-note">{card["media_note"]}</div>' if card.get("media_note") else ""
    ev = evidence(card.get("evidence", [])[:4], "Production evidence") if card.get("evidence") else ""
    return (f'<article class="proj"><div class="media">{card_media(card, root)}{label}</div>'
            f'<div class="text"><h3><a href="{href}">{card["title"]}</a></h3>'
            f'<div class="role">{card["role"]}</div><p>{card["summary"]}</p>{metric}{ev}'
            f'{chips(card["stack"])}'
            f'{action_links(card.get("acts", []) + [("doc", "Case study", href)])}</div></article>')


def figure(item, root):
    """item: dict(src, caption, kind in image|video, light)."""
    src = f'{root}{item["src"]}'
    cls = ' class="light"' if item.get("light") else ""
    if item.get("kind") == "video":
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
    preview = (f'<div class="preview">{loop_video(card["loop"], card["poster"], card["alt"], root)}{note}</div>'
               if card.get("loop") else "")
    body = (f'<p class="crumb"><a href="{root}index.html#{p["section"]}">Back to all work</a></p>'
            f'<div class="phead"><h1>{p["title"]}</h1><p class="one">{p["one"]}</p>'
            f'<div class="role">{p["role"]}</div></div>{links_html}'
            f'{p.get("callout", "")}{preview}<dl class="glance">{glance}</dl>{chips(p["stack"])}'
            f'{evidence(p.get("evidence", []))}'
            + "".join(media_sections(p, root)))
    return page(f'{p["plain_title"]} | Nabeegh Khan', p["one_plain"], body, root)
