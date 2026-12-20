"""HTML templates. Each function renders one piece of a page from plain data."""
from html import escape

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
        for anchor, label in (("research", "Research"), ("work", "Work"),
                              ("experience", "Experience"), ("education", "Education"))
    )
    return (f'<header class="bar"><div class="wrap"><a class="home" href="{root}index.html">Nabeegh Khan</a>'
            f'<nav aria-label="Sections">{nav}</nav>'
            f'<button class="theme" id="theme" type="button" aria-label="Switch theme">{SUN}{MOON}</button>'
            f'</div></header>')


def footer(root=""):
    return ('<footer class="wrap">Updated December 2026. '
            '<a href="mailto:nabeegh.as.khan@gmail.com">nabeegh.as.khan@gmail.com</a>, '
            '<a href="https://github.com/nabeegh-khan">GitHub</a>, '
            '<a href="https://www.linkedin.com/in/nabeeghkhan">LinkedIn</a>, '
            f'<a href="{root}assets/Nabeegh_Khan_Resume.pdf">Resume (PDF)</a></footer>')


def chips(items):
    return '<div class="chips">' + "".join(f"<span>{escape(i)}</span>" for i in items) + "</div>"


def card_media(card, root):
    if card.get("loop"):
        return (f'<video src="{root}{card["loop"]}" autoplay muted loop playsinline preload="metadata" '
                f'aria-label="{escape(card["alt"])}"></video>')
    cls = ' class="fit"' if card.get("fit") else ""
    return f'<img{cls} src="{root}{card["image"]}" alt="{escape(card["alt"])}" loading="lazy">'


def project_card(card, root=""):
    href = f'{root}projects/{card["slug"]}.html'
    metric = f'<div class="metric">{card["metric"]}</div>' if card.get("metric") else ""
    return (f'<article class="proj"><div class="media">{card_media(card, root)}</div>'
            f'<div class="text"><h3><a href="{href}">{card["title"]}</a></h3>'
            f'<div class="role">{card["role"]}</div><div>{card["summary"]}</div>{metric}'
            f'{chips(card["stack"])}<a class="more" href="{href}">Case study: {card["short"]}</a></div></article>')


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
    return (f'<section class="gallery"><h2>{heading}</h2>{lead}{extra}'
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
    links = "".join(f'<a class="btn" href="{u}">{t}</a>' for t, u in p.get("links", []))
    links_html = f'<div class="links">{links}</div>' if links else ""
    glance = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in p["glance"])
    body = (f'<p class="crumb"><a href="{root}index.html#{p["section"]}">Back to all work</a></p>'
            f'<div class="phead"><h1>{p["title"]}</h1><p class="one">{p["one"]}</p>'
            f'<div class="role">{p["role"]}</div></div>{links_html}'
            f'{p.get("callout", "")}<dl class="glance">{glance}</dl>{chips(p["stack"])}'
            + "".join(media_sections(p, root)))
    return page(f'{p["plain_title"]} | Nabeegh Khan', p["one_plain"], body, root)
