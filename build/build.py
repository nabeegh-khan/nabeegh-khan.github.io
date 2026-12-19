"""Build the static site: python build/build.py (from the repo root or build/).
Writes index.html and projects/*.html. Assets are committed as-is; no build step runs on Pages."""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from render import page, project_page, flow  # noqa: E402
from content import PROJECT_PAGES, RAG, RAG_FLOW  # noqa: E402
from home import home_body  # noqa: E402

ROOT = HERE.parent


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    print("wrote", path.relative_to(ROOT))


def main():
    RAG["figs_extra"] = flow(RAG_FLOW)
    write(ROOT / "index.html", page(
        "Nabeegh Khan | Research software engineer",
        "Nabeegh Khan: research software engineer building LLM systems, conversational AI agents and "
        "full-stack applications.",
        home_body()))
    for p in PROJECT_PAGES:
        write(ROOT / "projects" / f'{p["slug"]}.html', project_page(p))


if __name__ == "__main__":
    main()
