"""Experience as a two-sided vertical timeline: research and projects on the left of a centre line, education on
the right, newest first, each entry dated in full. On phones the two sides stack into one column."""
from html import escape

# title, detail, dates (full words, month first)
WORK = [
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
    ("Engineering", "Tetra Tech", "Project Engineering Lead, Electrical and Instrumentation and Control",
     "March 2020 to March 2022", "2020-03"),
    ("Education", "Toronto Metropolitan University", EDUCATION[3][1], EDUCATION[3][2], "2014-09"),
]


def timeline():
    rows = sorted(ENTRIES, key=lambda e: e[4], reverse=True)
    items = "".join(f'<li><time>{escape(d)}</time><b>{escape(t)} <em class="kind">{escape(k)}</em></b>'
                    f'<span>{escape(x)}</span></li>' for k, t, x, d, _ in rows)
    return f'<div class="tl-side tl-one"><ol>{items}</ol></div>'
