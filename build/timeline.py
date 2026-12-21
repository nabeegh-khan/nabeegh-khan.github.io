"""Experience as a two-sided vertical timeline: research and projects on the left of a centre line, education on
the right, newest first, each entry dated in full. On phones the two sides stack into one column."""
from html import escape

# title, detail, dates (full words, month first)
WORK = [
    ("iHPS Digital Pipeline, Victoria College", "Software developer and technical lead, University of Toronto",
     "January 2027 to June 2027"),
    ("cAIro, Master of Engineering project", "Research Software Engineer, University of Toronto",
     "September 2026 to April 2027"),
    ("AI-M Program", "Research Software Engineer, University of Toronto", "September 2026 to present"),
    ("ISTEP", "Research Assistant, engineering education research", "September 2026 to March 2027"),
    ("ContentCollab", "Team project: Kubernetes on DigitalOcean", "October 2026 to December 2026"),
    ("FitnessCoach", "Team project: Next.js on Vercel", "October 2026 to December 2026"),
    ("JurisEngine", "Solo build, Vector Institute FastLane shortlist", "November 2026"),
    ("ISTEP", "Research Assistant, engineering education research", "May 2026 to August 2026"),
    ("ISTEP", "Research Assistant, engineering education research", "May 2025 to August 2025"),
]
EDUCATION = [
    ("University of Toronto", "Master of Engineering, Electrical and Computer Engineering. Emphasis: Data Analytics "
     "and Machine Learning. GPA 3.94/4.0", "January 2025 to April 2027"),
    ("Stanford University", "EE284A Introduction to IoT, graduate course, A+", "Spring 2024"),
    ("University of Ottawa", "Master of Engineering Management. Focus: Data Analytics and Product Innovation. "
     "CGPA 9.4/10", "May 2023 to December 2024"),
    ("Toronto Metropolitan University", "Bachelor of Engineering, Electrical Engineering", "Completed April 2019"),
]
ENGINEERING = [
    ("March 2022 to April 2024", "Design Engineer, Electrical and Instrumentation and Control, "
     "NPX (Nuclear Promise X)"),
    ("March 2020 to March 2022", "Project Engineering Lead, Electrical and Instrumentation and Control, Tetra Tech"),
]


# One column: current roles first, then newest start first, so every row lines up in time and the engineering years fill the 2019 to 2024 gap.
# (kind, title, detail, dates, start as YYYY-MM for sorting)
ENTRIES = [
    ("Research", "iHPS Digital Pipeline, Victoria College", "Software developer and technical lead: PostgreSQL database, "
     "ingestion pipeline and LLM tools, University of Toronto", "January 2027 to June 2027", "9999-4"),
    ("Research", "cAIro, Master of Engineering project", "Research Software Engineer, University of Toronto",
     "September 2026 to April 2027", "9999-3"),
    ("Research", "AI-M Program", "Research Software Engineer, University of Toronto", "September 2026 to present",
     "9999-2"),
    ("Research", "ISTEP", "Research Assistant, engineering education research", "September 2026 to March 2027",
     "9999-1"),
    ("Project", "JurisEngine", "Proof of concept, solo. Vector Institute FastLane shortlist", "November 2026",
     "2026-11"),
    ("Project", "ContentCollab", "Team project: Kubernetes on DigitalOcean", "October 2026 to December 2026",
     "2026-10b"),
    ("Project", "FitnessCoach", "Team project: Next.js on Vercel", "October 2026 to December 2026", "2026-10a"),
    ("Research", "ISTEP", "Research Assistant, engineering education research", "May 2026 to August 2026",
     "2026-05"),
    ("Research", "ISTEP", "Research Assistant, engineering education research", "May 2025 to August 2025",
     "2025-05"),
    ("Education", "University of Toronto", EDUCATION[0][1], EDUCATION[0][2], "2025-01"),
    ("Education", "Stanford University", EDUCATION[1][1], EDUCATION[1][2], "2024-04"),
    ("Education", "University of Ottawa", EDUCATION[2][1], EDUCATION[2][2], "2023-05"),
    ("Engineering", "NPX (Nuclear Promise X)", "Design Engineer, Electrical and Instrumentation and Control",
     "March 2022 to April 2024", "2022-03"),
    ("Engineering", "S.i. Systems", "Business Analyst, Project Management (client: Toronto Hydro)",
     "September 2019 to February 2020", "2019-09"),
    ("Engineering", "Tetra Tech", "Project Engineering Lead, Electrical and Instrumentation and Control",
     "March 2020 to March 2022", "2020-03"),
    ("Education", "Toronto Metropolitan University", EDUCATION[3][1], EDUCATION[3][2], "2014-09"),
]


# Desktop: a lane chart (one lane per kind, bars spanning their dates, overlaps stacked). 2025 on is drawn four
# times wider than 2019 to 2024 so the dense recent work stays readable. Phones get the dated list instead.
SPANS = {  # title -> (start (y, m), end (y, m)) for the lane chart
    "iHPS Digital Pipeline, Victoria College": ((2027, 1), (2027, 6)),
    "cAIro, Master of Engineering project": ((2026, 9), (2027, 4)),
    "AI-M Program": ((2026, 9), (2027, 4)),
    "ISTEP|2026-09": ((2026, 9), (2027, 3)),
    "JurisEngine": ((2026, 11), (2026, 12)),
    "ContentCollab": ((2026, 10), (2026, 12)),
    "FitnessCoach": ((2026, 10), (2026, 12)),
    "ISTEP|2026-05": ((2026, 5), (2026, 8)),
    "ISTEP|2025-05": ((2025, 5), (2025, 8)),
    "University of Toronto": ((2025, 1), (2027, 4)),
    "Stanford University": ((2024, 4), (2024, 9)),  # drawn wider than the term so the label reads; tooltip has the dates
    "University of Ottawa": ((2023, 5), (2024, 12)),
    "NPX (Nuclear Promise X)": ((2022, 3), (2024, 4)),
    "Tetra Tech": ((2020, 3), (2022, 2)),
    "S.i. Systems": ((2019, 9), (2020, 2)),
    "Toronto Metropolitan University": ((2019, 1), (2019, 4)),
}
LANES = ["Research", "Project", "Education", "Engineering"]
LANE_NAMES = {"Research": "Roles", "Project": "Projects", "Education": "Education", "Engineering": "Engineering"}


def _m(y, mo):
    """Months from January 2019, with 2025 onward weighted four times."""
    k = (y - 2019) * 12 + (mo - 1)
    return k if k < 72 else 72 + (k - 72) * 4


_TOTAL = _m(2027, 7)


def _key(t, start):
    return f"{t}|{start}" if t == "ISTEP" else t


def gantt():
    lanes = ""
    for lane in LANES:
        rows = []  # list of end positions per sub-row
        bars = ""
        items = []
        for k, t, x, d, start in ENTRIES:
            if k == lane:
                items.append((SPANS[_key(t, {"9999-1": "2026-09"}.get(start, start))], t, x, d))
        for ((sy, sm), (ey, em)), t, x, d in sorted(items, key=lambda e: (e[0][0], e[1] != "cAIro, Master of Engineering project")):
            a, b = _m(sy, sm), _m(ey, em) + (4 if ey >= 2025 else 1)
            r = next((i for i, end in enumerate(rows) if end <= a), None)
            if r is None:
                rows.append(b); r = len(rows) - 1
            else:
                rows[r] = b
            short = t.split(",")[0].replace(" (Nuclear Promise X)", "").replace("University of ", "U of ")
            short = {"Toronto Metropolitan University": "TMU", "Stanford University": "Stanford",
                     "U of Toronto": "U of T MEng", "U of Ottawa": "uOttawa MEM", "AI-M Program": "AI-M"}.get(short, short)
            bars += (f'<div class="gbar g-{lane.lower()}" style="left:{a / _TOTAL * 100:.2f}%;'
                     f'width:{(b - a) / _TOTAL * 100:.2f}%;top:{r * 30}px" title="{escape(t)}: {escape(x)}. {escape(d)}">'
                     f'<span>{escape(short)}</span></div>')
        lanes += (f'<div class="glane"><div class="glabel">{LANE_NAMES[lane]}</div>'
                  f'<div class="gtrack" style="height:{max(1, len(rows)) * 30}px">{bars}</div></div>')
    ticks = "".join(f'<span style="left:{_m(y, 1) / _TOTAL * 100:.2f}%">{y}</span>' for y in range(2019, 2028))
    return (f'<div class="gantt" aria-hidden="true">{lanes}<div class="glane"><div class="glabel"></div>'
            f'<div class="gaxis">{ticks}</div></div></div>')


def timeline():
    rows = sorted(ENTRIES, key=lambda e: e[4], reverse=True)
    items = "".join(f'<li><time>{escape(d)}</time><b>{escape(t)} <em class="kind">{escape(k)}</em></b>'
                    f'<span>{escape(x)}</span></li>' for k, t, x, d, _ in rows)
    return gantt() + f'<div class="tl-side tl-one"><ol>{items}</ol></div>'
