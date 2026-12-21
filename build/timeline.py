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


def _side(name, entries):
    items = "".join(f'<li><time>{escape(d)}</time><b>{escape(t)}</b><span>{escape(x)}</span></li>'
                    for t, x, d in entries)
    return f'<div class="tl-side"><h3>{name}</h3><ol>{items}</ol></div>'


def timeline():
    eng = "".join(f'<li><time>{w}</time><span>{escape(t)}</span></li>' for w, t in ENGINEERING)
    return (f'<div class="tl2">{_side("Research and projects", WORK)}{_side("Education", EDUCATION)}</div>'
            f'<h3 class="eng-head">Earlier professional engineering</h3>'
            f'<ul class="eng">{eng}</ul>')
