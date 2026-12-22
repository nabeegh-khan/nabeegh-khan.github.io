"""Experience: the four concurrent roles as cards with one shared timeline beneath them, then earlier experience
and education as dated lists, newest first. Facts from the master resume and his 21 Dec brief; projects are not
listed here (they have their own section)."""
from html import escape

# title, organisation, supervisor, dates, (start y, m), (end y, m), ongoing
CURRENT = [
    ("Software developer and technical lead",
     "iHPS Digital Pipeline, Victoria College, University of Toronto",
     "PostgreSQL database, ingestion pipeline and LLM tools", "Dr. Hakob Barseghyan",
     "January 2027 to June 2027", (2027, 1), (2027, 6), False),
    ("Research Software Engineer", "AI-M Program, University of Toronto",
     "LLM evidence extraction from clinical interviews", "Dr. Bazen Teferra",
     "September 2026 to present", (2026, 9), (2027, 6), True),
    ("Research Assistant", "ISTEP, University of Toronto", "Engineering education research", "Dr. Qin Liu",
     "September 2026 to March 2027", (2026, 9), (2027, 3), False),
    ("Research Software Engineer", "cAIro, Master of Engineering project, University of Toronto",
     "Conversational assessment of code understanding", "Dr. Salma Emara",
     "September 2026 to April 2027", (2026, 9), (2027, 4), False),
]
SHORT = {0: "iHPS", 1: "AI-M", 2: "ISTEP", 3: "cAIro"}

# dates, role, organisation (newest first)
EARLIER = [
    ("May 2026 to August 2026", "Research Assistant, engineering education research", "ISTEP, University of Toronto"),
    ("May 2025 to August 2025", "Research Assistant, engineering education research", "ISTEP, University of Toronto"),
    ("March 2022 to April 2024", "Design Engineer, Electrical and Instrumentation and Control",
     "NPX (Nuclear Promise X)"),
    ("March 2020 to March 2022", "Project Engineering Lead, Electrical and Instrumentation and Control",
     "Tetra Tech"),
    ("September 2019 to February 2020", "Business Analyst, Project Management (client: Toronto Hydro)",
     "S.i. Systems"),
]
EDUCATION = [
    ("January 2025 to April 2027", "University of Toronto", "Master of Engineering, Electrical and Computer "
     "Engineering. Emphasis: Data Analytics and Machine Learning. GPA 3.94/4.0"),
    ("Spring 2024", "Stanford University", "EE284A Introduction to IoT, graduate course, A+"),
    ("May 2023 to December 2024", "University of Ottawa", "Master of Engineering Management. Focus: Data Analytics "
     "and Product Innovation. CGPA 9.4/10"),
    ("Completed April 2019", "Toronto Metropolitan University", "Bachelor of Engineering, Electrical Engineering"),
]

AXIS_START, AXIS_MONTHS = (2026, 9), 10  # September 2026 to June 2027 inclusive
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def _idx(ym):
    """Months from the axis start: September 2026 is 0."""
    return (ym[0] - AXIS_START[0]) * 12 + ym[1] - AXIS_START[1]


def role_card(i, r):
    title, org, focus, sup, dates, _s, _e, ongoing = r
    badge = '<span class="now">Ongoing</span>' if ongoing else ""
    return (f'<article class="ccard c{i}"><p class="cdates"><time>{escape(dates)}</time>{badge}</p>'
            f'<h4>{escape(title)}</h4><p class="corg">{escape(org)}</p><p class="cfocus">{escape(focus)}</p>'
            f'<p class="csup">Supervisor: {escape(sup)}</p></article>')


CONF = {2, 3}  # ISTEP and cAIro papers presented at ASEE 2027 in June


def overlap_bars():
    """One thin bar per role on a shared September 2026 to June 2027 axis. Widths in percent of ten months."""
    unit = 100 / AXIS_MONTHS
    rows = ""
    for i, r in enumerate(CURRENT):
        a, b = _idx(r[5]), _idx(r[6]) + 1
        cls = f"obar c{i}" + (" ongoing" if r[7] else "")
        rows += (f'<div class="orow"><span class="olabel">{SHORT[i]}</span><div class="otrack">'
                 f'<span class="{cls}" style="left:{a * unit:.1f}%;width:{(b - a) * unit:.1f}%" '
                 f'title="{escape(r[1])}: {escape(r[4])}"></span>'
                 + (f'<span class="obar c{i} conf" style="left:{_idx((2027, 6)) * unit:.1f}%;width:{unit * .3:.1f}%" '
                    f'title="ASEE 2027 conference, June 2027"></span>' if i in CONF else '')
                 + '</div></div>')
    ticks = ""
    for k in range(AXIS_MONTHS):
        y, m = divmod(AXIS_START[1] - 1 + k, 12)
        label = MONTHS[m] + (f" {AXIS_START[0] + y}" if m in (0, 8) else "")
        ticks += f'<span style="left:{(k + .5) * unit:.1f}%">{label}</span>'
    return (f'<figure class="overlap"><div class="orows">{rows}'
            f'<div class="orow"><span class="olabel"></span><div class="oaxis">{ticks}</div></div></div>'
            f'<figcaption>The four roles run in parallel from September 2026. AI-M is ongoing. ISTEP and cAIro return for a week in June for the ASEE 2027 conference.'
            f'</figcaption></figure>')


def dated_list(rows):
    items = "".join(f'<li><time>{escape(d)}</time><div><b>{escape(t)}</b><span>{escape(x)}</span></div></li>'
                    for d, t, x in rows)
    return f'<ol class="dlist">{items}</ol>'


def timeline():
    cards = "".join(role_card(i, r) for i, r in enumerate(CURRENT))
    earlier = [(d, role, org) for d, role, org in EARLIER]
    return (f'<h3 class="subhead">Current roles</h3><div class="current">{cards}</div>{overlap_bars()}'
            f'<div class="exp-lists"><div><h3 class="subhead">Earlier experience</h3>{dated_list(earlier)}</div>'
            f'<div><h3 class="subhead">Education</h3>{dated_list(EDUCATION)}</div></div>')
