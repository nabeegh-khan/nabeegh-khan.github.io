"""Build the static site: python build/build.py (from the repo root or build/).
Writes index.html and projects/*.html. Assets are committed as-is; no build step runs on Pages."""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import json  # noqa: E402
from datetime import date  # noqa: E402

from render import page, project_page, flow, SITE, HEADSHOT  # noqa: E402
from content import PROJECT_PAGES, RAG, RAG_FLOW  # noqa: E402
from home import home_body  # noqa: E402
from allprojects import all_projects_page  # noqa: E402

ROOT = HERE.parent

HOME_TITLE = "Nabeegh Khan | Research software engineer"
HOME_DESC = ("Nabeegh Khan: research software engineer at the University of Toronto. AI and machine learning "
             "engineering, cloud and solutions architecture: LLM systems, conversational AI agents and full-stack "
             "applications.")
PERSON = {  # schema.org Person, so a search for his name can tie the site, GitHub and LinkedIn together
    "@context": "https://schema.org", "@type": "Person", "name": "Nabeegh Khan", "url": SITE, "image": HEADSHOT,
    "jobTitle": "Research Software Engineer",
    "alumniOf": {"@type": "CollegeOrUniversity", "name": "University of Toronto"},
    "sameAs": ["https://www.linkedin.com/in/nabeeghkhan", "https://github.com/nabeegh-khan"],
}


def json_ld(data):
    return ('<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
            + "</script>\n")


def robots():
    return f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n"


def sitemap(slugs, today):
    urls = [SITE] + [f"{SITE}projects/{s}.html" for s in slugs]
    body = "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n')


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    print("wrote", path.relative_to(ROOT))


def main():
    RAG["figs_extra"] = flow(RAG_FLOW)
    write(ROOT / "index.html", page(HOME_TITLE, HOME_DESC, home_body(), head_extra=json_ld(PERSON)))
    for p in PROJECT_PAGES:
        write(ROOT / "projects" / f'{p["slug"]}.html', project_page(p))
    write(ROOT / "projects" / "all.html", all_projects_page())
    write(ROOT / "robots.txt", robots())
    write(ROOT / "sitemap.xml", sitemap([p["slug"] for p in PROJECT_PAGES] + ["all"], date.today().isoformat()))


if __name__ == "__main__":
    main()
