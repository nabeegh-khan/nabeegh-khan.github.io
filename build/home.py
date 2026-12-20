"""Home page sections: hero, current research, work, experience, education."""
from render import project_card, chips
from content import CAIRO_CARD, WORK_CARDS, EARLIER_CARDS

HERO = """<section class="hero" aria-label="Introduction">
<img class="face" src="assets/site/headshot.jpg" width="200" height="200" alt="Nabeegh Khan">
<div><h1>Nabeegh Khan</h1>
<p class="lede">Research software engineer building LLM systems, conversational AI agents and full-stack
applications, and measuring them against human judgment.</p>
<p class="meta">Master of Engineering, Electrical and Computer Engineering, University of Toronto, expected April
2027. Nearly six years of professional engineering before that. Cambridge, Ontario.</p>
<div class="avail">Part time from January 2027 &middot; Full time from May 3, 2027</div>
<div class="links"><a class="btn primary" href="mailto:nabeegh.as.khan@gmail.com">Email</a>
<a class="btn" href="https://www.linkedin.com/in/nabeeghkhan">LinkedIn</a>
<a class="btn" href="https://github.com/nabeegh-khan">GitHub</a>
<a class="btn" href="assets/Nabeegh_Khan_Resume.pdf">Resume (PDF)</a></div></div></section>"""

AIM = """<article class="rcard"><h3>LLM evidence extraction from clinical interviews</h3>
<div class="role">Research Software Engineer, Artificial Intelligence for Mental Health (AI-M) Program, University of
Toronto, with Unity Health Toronto and University Health Network. September 2026 to present</div>
<ul><li>Building, with one other researcher under Dr. Bazen Teferra, an LLM pipeline that extracts evidence for
depression (PHQ-8), PTSD (PCL-C) and anxiety (GAD-7) items from clinical interview transcripts, toward publication.</li>
<li>Prompts quote the transcript exactly, checked in code, and abstain on unclear answers. Prompt v10 on the 17
validation sessions: recall 0.859 (below the 0.88 rule set in advance) and precision 0.546 against a
psychiatrist-annotated key, with the 28 test sessions untouched. A two-rater audit of one session found 22 of 22
entries correct.</li>
<li>Temperature scaling fitted on 46 tuning sessions cut expected calibration error from 0.24 to 0.05 on the
17 validation sessions.</li>
<li>Production practice: a hashed run configuration, retry with a fallback model, a run registry that bisects
prompt versions, synthetic interviews as regression tests, and over 300 tests as a required CI check.</li></ul>
{chips}<p class="note">Clinical data, so there are no screenshots, and the repository is private.</p></article>"""

ISTEP = """<article class="rcard"><h3>Engineering education research</h3>
<div class="role">Research Assistant, Institute for Studies in Transdisciplinary Engineering Education and Practice
(ISTEP), University of Toronto, with Dr. Qin Liu. May to August 2025, May to August 2026, and September 2026 to March
2027 (contract ends March 2027)</div>
<ul><li>Co-writing a full ASEE 2027 research paper (abstract accepted) comparing undeclared and direct-entry students
over 2024 to 2026 with Fisher's exact, Mann-Whitney U and equivalence tests.</li>
<li>Coded the themes of 142 open-ended comments, screened from 16,555 survey responses with an LLM.</li>
<li>Summer 2026: linked 723 student records across three Faculty surveys in Python and presented solo at the
University of Toronto Engineering Research Conference (UTERC) 2026.</li>
<li>Summer 2025: analysed generative AI adoption among 124 engineering students (82% had adopted ChatGPT) and
presented the poster solo at UTERC 2025.</li></ul>
{chips}</article>"""

# (when, title and organisation, description)
EXPERIENCE = [
    ("September 2026 to present", "Research Software Engineer, AI-M Program, University of Toronto",
     "LLM evidence extraction from clinical interview transcripts, with calibration and a required CI check."),
    ("September 2026 to April 2027", "Research Software Engineer, Master of Engineering project, University of Toronto",
     "cAIro, a conversational agent that checks students' understanding of the code they wrote."),
    ("May to August 2025, May to August 2026, September 2026 to March 2027",
     "Research Assistant, Engineering Education Research, ISTEP, University of Toronto",
     "Survey analysis and an ASEE 2027 paper with Dr. Qin Liu."),
    ("March 2022 to April 2024", "Design Engineer, Electrical and Instrumentation and Control, NPX (Nuclear Promise X)",
     "Led client projects as engineering lead and client point of contact, writing specifications and technical "
     "evaluations under CSA N299.1 and N286."),
    ("March 2020 to March 2022", "Project Engineering Lead, Electrical and Instrumentation and Control, Tetra Tech",
     "Held technical ownership as single point of contact across nine concurrent client projects, reporting daily "
     "and weekly."),
    ("September 2019 to February 2020", "Business Analyst, Project Management, S.i. Systems",
     "Client: Toronto Hydro."),
    ("May 2018 to August 2018", "Senior Technical Student, Design and Construction West, Toronto Hydro",
     "Etobicoke office."),
    ("May 2017 to May 2018", "Senior Technical Student, Distribution Grid Operations, Toronto Hydro",
     "Downtown head office."),
]

EDUCATION = """<div class="two"><article class="rcard"><h3>Education</h3><ul>
<li>Master of Engineering, Electrical and Computer Engineering, University of Toronto. Emphasis in Data Analytics and
Machine Learning. GPA 3.94/4.0. Expected April 2027</li>
<li>Master of Engineering Management, University of Ottawa. Focus in Data Analytics and Product Innovation. CGPA
9.4/10. December 2024</li>
<li>EE284A Introduction to Internet of Things, Stanford University (graduate, online, Spring 2024). Grade A+. One of
10 people admitted globally to take the course online that quarter. Wrote a 37-page survey of wireless technologies
for IoT, from Wi-Fi HaLow to 6G, alone, and defended it alone in an independent 20-minute presentation with questions</li>
<li>Bachelor of Engineering, Electrical Engineering, Toronto Metropolitan University. April 2019</li></ul></article>
<article class="rcard"><h3>Certificates and licences</h3><ul>
<li>Machine Learning Summer School 2026, Cohere Labs Open Science Community</li>
<li>Supervised Machine Learning, and Python for Machine Learning, WatSPEED, University of Waterloo</li>
<li>Professional Engineer (P.Eng), Professional Engineers Ontario</li>
<li>Project Management Professional (PMP), Project Management Institute</li></ul></article></div>"""


def timeline():
    items = "".join(f'<li><span class="when">{w}</span><span class="what">{t}</span>'
                    f'<span class="desc">{d}</span></li>' for w, t, d in EXPERIENCE)
    return f'<ol class="timeline" reversed>{items}</ol>'


def home_body():
    research = (project_card(CAIRO_CARD)
                + AIM.format(chips=chips(["LLM APIs", "Calibration", "pytest", "GitHub Actions"]))
                + ISTEP.format(chips=chips(["pandas", "SciPy", "Equivalence testing", "Qualitative coding"])))
    return (HERO
            + '<section class="block" id="research"><h2>Current research</h2>'
              '<p class="intro">Three research roles at the University of Toronto.</p>'
              f'<div class="research">{research}</div></section>'
            + '<section class="block" id="work"><h2>Selected work</h2>'
              '<p class="intro">Each clip is a muted cut of the real system answering. Open a project for the '
              'problem, approach, result and my part, with the demo, screenshots and figures.</p>'
              '<div class="work">' + "".join(project_card(c) for c in WORK_CARDS) + "</div></section>"
            + '<section class="block" id="earlier"><h2>Earlier machine learning projects</h2>'
              '<p class="intro">Personal projects, 2026.</p>'
              '<div class="small-grid">' + "".join(project_card(c) for c in EARLIER_CARDS) + "</div></section>"
            + f'<section class="block" id="experience"><h2>Experience</h2>{timeline()}</section>'
            + f'<section class="block" id="education"><h2>Education and credentials</h2>{EDUCATION}</section>')
