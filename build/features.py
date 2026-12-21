"""Production features as a compact grid of icon chips, one short line each, with the number where sourced.

Brand marks come from Simple Icons (CC0, build/brand/, version 16.41.0, copied December 20, 2026). Generic marks
(CI/CD, rollback, autoscaling, backups, monitoring, tests, HTTPS, browser tests) are drawn here as line icons."""
import re
from html import escape
from pathlib import Path

BRAND_DIR = Path(__file__).parent / "brand"

_LINE = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true">{}</svg>')
GENERIC = {
    "cicd": _LINE.format('<path d="M21 12a9 9 0 0 1-15.5 6.2M3 12A9 9 0 0 1 18.5 5.8"/><path d="M18 2v4h-4M6 22v-4h4"/>'),
    "rollback": _LINE.format('<path d="M9 14 4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-3"/>'),
    "scale": _LINE.format('<path d="M3 21l7-7M21 3l-7 7M15 3h6v6M9 21H3v-6"/>'),
    "backup": _LINE.format('<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v6c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/>'
                           '<path d="M4 11v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/>'),
    "monitor": _LINE.format('<path d="M3 12h4l3 8 4-16 3 8h4"/>'),
    "tests": _LINE.format('<path d="M9 11l3 3 8-8"/><path d="M20 12v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h9"/>'),
    "lock": _LINE.format('<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>'),
    "browser": _LINE.format('<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/>'),
    "failover": _LINE.format('<path d="M7 7h10v10H7z"/><path d="M3 12h4M17 12h4M12 3v4M12 17v4"/>'),
    "ai": _LINE.format('<path d="M12 3v3M12 18v3M3 12h3M18 12h3"/><rect x="7" y="7" width="10" height="10" rx="2"/>'),
    "people": _LINE.format('<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><path d="M16 11a3 3 0 1 0 0-6M21 20a5 5 0 0 0-4-4.9"/>'),
}


def _brand(name):
    svg = (BRAND_DIR / f"{name}.svg").read_text(encoding="utf-8")
    svg = re.sub(r"<title>.*?</title>", "", svg)
    return svg.replace('role="img"', 'aria-hidden="true" fill="currentColor"')


def icon(key):
    return GENERIC[key] if key in GENERIC else _brand(key)


def feature_grid(items, heading="Advanced features and production evidence"):
    """items: list of (icon key, short label). Returns '' for an empty list."""
    if not items:
        return ""
    cells = "".join(f'<li>{icon(k)}<span>{escape(t)}</span></li>' for k, t in items)
    return f'<div class="feats"><h4>{heading}</h4><ul>{cells}</ul></div>'
