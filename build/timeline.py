"""Experience as a vertical timeline with parallel lanes (research, projects, education) from 2023 on.

Each entry is a bar placed on a month grid: the newest month is the top row. On narrow screens the CSS drops
the grid and the same entries read as dated lists, one lane after another."""
from html import escape

TOP = (2027, 4)          # first row: April 2027
BOTTOM = (2023, 5)       # last row: May 2023
MIN_ROWS = 5             # short entries (one month) still get room for their label

# lane, column within the lane, title, detail, dates shown, start (y, m), end (y, m)
ENTRIES = [
    ("Research", 1, "cAIro, MEng project", "Research Software Engineer", "September 2026 to April 2027",
     (2026, 9), (2027, 4)),
    ("Research", 2, "AI-M Program", "Research Software Engineer", "September 2026 to present", (2026, 9), (2027, 4)),
    ("Research", 3, "ISTEP", "Research Assistant", "September 2026 to March 2027", (2026, 9), (2027, 3)),
    ("Research", 3, "ISTEP", "Research Assistant", "May to August 2026", (2026, 5), (2026, 8)),
    ("Research", 3, "ISTEP", "Research Assistant", "May to August 2025", (2025, 5), (2025, 8)),
    ("Projects", 1, "ContentCollab", "Kubernetes on DigitalOcean", "October to December 2026",
     (2026, 10), (2026, 12)),
    ("Projects", 2, "FitnessCoach", "Next.js on Vercel", "October to December 2026", (2026, 10), (2026, 12)),
    ("Projects", 3, "JurisEngine", "Vector FastLane shortlist", "November 2026", (2026, 11), (2026, 11)),
    ("Education", 1, "University of Toronto", "MEng, Electrical and Computer Engineering", "January 2025 to April 2027",
     (2025, 1), (2027, 4)),
    ("Education", 1, "University of Ottawa", "Master of Engineering Management", "May 2023 to December 2024",
     (2023, 5), (2024, 12)),
    ("Education", 2, "Stanford EE284A", "Introduction to IoT, A+", "Spring 2024", (2024, 4), (2024, 6)),
]
LANES = [("Research", 3), ("Projects", 3), ("Education", 2)]

ENGINEERING = [
    ("March 2022 to April 2024", "Design Engineer, Electrical and Instrumentation and Control, "
     "NPX (Nuclear Promise X)"),
    ("March 2020 to March 2022", "Project Engineering Lead, Electrical and Instrumentation and Control, Tetra Tech"),
]


def _row(ym):
    """Grid row for a month: row 2 is TOP (row 1 holds the lane headings)."""
    return (TOP[0] - ym[0]) * 12 + (TOP[1] - ym[1]) + 2


def _col(lane, sub):
    first = 2  # column 1 holds the year marks
    for name, width in LANES:
        if name == lane:
            return first + sub - 1
        first += width
    raise KeyError(lane)


def _years():
    return "".join(f'<span class="yr" style="grid-row:{_row((y, 1))}" aria-hidden="true">{y}</span>'
                   for y in range(TOP[0], BOTTOM[0], -1))


def timeline():
    heads = []
    first = 2
    for name, width in LANES:
        heads.append(f'<h3 class="lane-head head-{name.lower()}" style="grid-column:{first}/span {width}">{name}</h3>')
        first += width
    bars = []
    for lane, sub, title, detail, dates, start, end in ENTRIES:
        top, bottom = _row(end), _row(start) + 1
        span = max(bottom - top, MIN_ROWS)
        bars.append(f'<li class="bar-item lane-{lane.lower()}" style="grid-row:{top}/span {span};'
                    f'grid-column:{_col(lane, sub)}"><b>{escape(title)}</b><span>{escape(detail)}</span>'
                    f'<time>{escape(dates)}</time></li>')
    rows = _row(BOTTOM) - 1
    eng = "".join(f'<li><time>{w}</time><span>{escape(t)}</span></li>' for w, t in ENGINEERING)
    return (f'<div class="tl" style="--rows:{rows}">{"".join(heads)}{_years()}'
            f'<ol class="tl-items">{"".join(bars)}</ol></div>'
            f'<h3 class="eng-head">Professional engineering, before graduate school</h3>'
            f'<ul class="eng">{eng}</ul>')
