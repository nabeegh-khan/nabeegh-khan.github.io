"""Fail if any built page lacks its canonical link, social tags or the GoatCounter snippet, carries noindex, or
is missing from sitemap.xml. Run after build.py: python build/check_seo.py [site root]."""
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent
SITE = "https://nabeeghkhan.com/"
NEEDED = ['<link rel="canonical"', 'property="og:image"', 'name="twitter:card"',
          'data-goatcounter="https://nabeeghkhan.goatcounter.com/count"',
          "This site counts visits without cookies (GoatCounter)."]


def problems():
    out = []
    sm_path = ROOT / "sitemap.xml"
    sitemap = sm_path.read_text(encoding="utf-8") if sm_path.exists() else ""
    if "Sitemap: " + SITE + "sitemap.xml" not in (ROOT / "robots.txt").read_text(encoding="utf-8") \
            if (ROOT / "robots.txt").exists() else True:
        out.append("robots.txt: missing or no Sitemap line")
    pages = [ROOT / "index.html"] + sorted((ROOT / "projects").glob("*.html"))
    for p in pages:
        html = p.read_text(encoding="utf-8")
        rel = p.relative_to(ROOT).as_posix()
        url = SITE if rel == "index.html" else SITE + rel
        out += [f"{rel}: missing {n}" for n in NEEDED if n not in html]
        if re.search(r"noindex", html, re.I):
            out.append(f"{rel}: noindex")
        if f'<link rel="canonical" href="{url}">' not in html:
            out.append(f"{rel}: canonical is not {url}")
        if f"<loc>{url}</loc>" not in sitemap:
            out.append(f"{rel}: not in sitemap.xml")
    if 'application/ld+json' not in (ROOT / "index.html").read_text(encoding="utf-8"):
        out.append("index.html: no JSON-LD")
    return out


if __name__ == "__main__":
    bad = problems()
    print("\n".join(bad) or "SEO check: all pages pass")
    sys.exit(1 if bad else 0)
