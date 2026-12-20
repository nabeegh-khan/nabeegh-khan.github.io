"""Fail if any local src/href in the generated pages points at a file that does not exist.
usage: python build/check_refs.py [root]"""
import pathlib, re, sys
from urllib.parse import unquote, urlparse

REF = re.compile(r'(?:src|href|poster)="([^"]+)"')


def missing_refs(root: pathlib.Path):
    """Yield (page, ref) for every relative reference whose target is not a file under root."""
    for page in sorted(root.glob("*.html")) + sorted(root.glob("projects/*.html")):
        for ref in REF.findall(page.read_text(encoding="utf-8")):
            u = urlparse(ref)
            if u.scheme or ref.startswith(("#", "mailto:", "//")):
                continue
            target = (page.parent / unquote(u.path)).resolve() if u.path else page
            if not target.is_file():
                yield page.relative_to(root).as_posix(), ref


if __name__ == "__main__":
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    bad = list(missing_refs(root))
    for page, ref in bad:
        print("MISSING", page, ref)
    print(f"{len(bad)} missing reference(s)")
    sys.exit(1 if bad else 0)
