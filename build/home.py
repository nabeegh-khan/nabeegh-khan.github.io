"""Home page: hero, how I build, current research, selected work, earlier projects, skills, experience,
education and credentials. Every figure comes from the master resume or a repository on origin/main."""
from html import escape

from render import project_card, chips, flow, loop_video, evidence, action_links, RESUME
from content import CAIRO_CARD, WORK_CARDS, EARLIER_CARDS
from timeline import timeline

AVAILABILITY = "Part time from January 2027 &middot; Full time from May 2027"

HERO = f"""<section class="hero" aria-label="Introduction">
<img class="face" src="assets/site/headshot.jpg" width="200" height="200" alt="Nabeegh Khan">
<div><h1>Nabeegh Khan</h1>
<p class="lede">Research software engineer. I am building <a href="projects/cairo.html">cAIro</a>, my Master of
Engineering project: a conversational agent that questions students about the C and C++ programs they wrote, deployed
live for a January 2027 pilot. At the AI-M Program I build an LLM pipeline that extracts depression, PTSD and anxiety
evidence from clinical interviews, with every quote checked in code. Shortlisted for the Vector Institute FastLane
program, I built <a href="projects/jurisengine.html">JurisEngine</a> in five days.</p>
<p class="meta">Master of Engineering, Electrical and Computer Engineering, University of Toronto, expected April 2027.
Nearly six years of professional engineering before that. Cambridge, Ontario.</p>
<p class="avail">{AVAILABILITY}</p>
<div class="links"><a class="btn primary" href="mailto:nabeegh.as.khan@gmail.com">Email me</a>
<a class="btn" href="{RESUME}">Resume</a></div></div></section>"""

# (what, how it shows) for the "How I build" strip
HOW = [
    ("Tested", "Over 10,000 tests on cAIro, over 300 as a required CI check on AI-M, and unit, integration and "
               "end-to-end suites in CI on FitnessCoach and ContentCollab."),
    ("Deployed", "ContentCollab on Kubernetes with automatic rollback, FitnessCoach on Vercel and Neon, and cAIro "
                 "live for its January 2027 pilot."),
    ("Measured against people", "AI-M against a psychiatrist-annotated key, with a two-rater audit; cAIro's "
                                "LLM judge is set up to be checked against two human co-raters with Gwet's AC1."),
    ("Accepted and presented", "Two ASEE 2027 abstracts accepted (cAIro and engineering education research), and talks at the "
                  "University of Toronto Engineering Research Conference in 2025 and 2026."),
]

AIM_FLOW = [("Pipeline", ["Interview transcript", "LLM extracts evidence per questionnaire item",
                          "Exact quote checked in code", "Abstains on unclear answers", "Calibrated confidence",
                          "Scored against a psychiatrist's key"])]
AIM_METRICS = ["Recall 0.859, prompt v10, 17 validation sessions", "Precision 0.546",
               "Calibration error 0.24 to 0.05 with temperature scaling (prompt v6)", "22 of 22 entries correct in a two-rater audit of one session",
               "28 test sessions untouched", "Over 300 tests, a required CI check"]
ISTEP_METRICS = ["ASEE 2027 research paper, abstract accepted", "142 comments coded, screened from 16,555 responses",
                 "723 student records linked across three surveys", "124 students surveyed: 82% had adopted ChatGPT",
                 "Presented solo at UTERC 2025 and 2026"]

SKILLS = [  # grouped from the master resume's skills rows only
    ("Languages", ["Python", "TypeScript", "JavaScript", "SQL"]),
    ("ML and LLMs", ["PyTorch", "Hugging Face Transformers", "PEFT and LoRA", "scikit-learn", "spaCy", "pandas",
                     "NumPy", "SciPy", "ONNX and INT8", "OpenAI and OpenRouter APIs", "Structured outputs",
                     "RAG", "ChromaDB", "RAGAS", "LLM-as-judge", "Temperature scaling", "Gwet's AC1"]),
    ("Data and MLOps", ["FastAPI", "Pydantic", "Celery and Redis", "Docker", "MLflow", "Weights & Biases",
                        "DuckDB", "dbt", "Spark SQL"]),
    ("Web and Cloud", ["Node.js", "Express", "Next.js", "React", "shadcn/ui", "PostgreSQL", "Supabase", "Prisma",
                       "Vercel", "Kubernetes", "Prometheus and Grafana", "Ubuntu Linux"]),
    ("Practice", ["GitHub Actions CI", "pytest", "Code review", "Runbooks and decision records",
                  "Held-out splits and ablations", "Error analysis", "Claude Code, test-first"]),
]

EDUCATION = [
    ("Master of Engineering, Electrical and Computer Engineering, University of Toronto",
     "GPA 3.94/4.0. Expected April 2027"),
    ("Master of Engineering Management, University of Ottawa", "CGPA 9.4/10. December 2024"),
    ("Bachelor of Engineering, Electrical Engineering, Toronto Metropolitan University", "April 2019"),
]
CREDENTIALS = [
    "EE284A Introduction to IoT, Stanford (graduate, Spring 2024), A+. One of 10 admitted globally to "
    "Dr. Fouad Tobagi's class.",
    "Professional Engineer (P.Eng), Professional Engineers Ontario.",
    "Project Management Professional (PMP), Project Management Institute.",
    "Machine Learning Summer School 2026, Cohere Labs Open Science Community.",
    "Supervised Machine Learning, and Python for Machine Learning, WatSPEED, University of Waterloo.",
]


def how_strip():
    items = "".join(f"<li><b>{w}</b><span>{d}</span></li>" for w, d in HOW)
    return f'<section class="how" aria-label="How I build"><h2>How I build</h2><ul>{items}</ul></section>'


def research_card(role, project, org, dates, body, media="", extra=""):
    return (f'<article class="rcard">{media}<div class="rtext"><h3>{role}</h3>'
            f'<p class="rproj">{project}</p><p class="role">{org}. {dates}</p>{body}{extra}</div></article>')


def research():
    cairo = research_card(
        "Research Software Engineer", '<a href="projects/cairo.html">cAIro</a>, Master of Engineering project',
        "University of Toronto, with Dr. Salma Emara", "September 2026 to April 2027",
        f'<p>{CAIRO_CARD["summary"]}</p><div class="metric">{CAIRO_CARD["metric"]}</div>',
        media=f'<div class="rmedia">{loop_video(CAIRO_CARD["loop"], CAIRO_CARD["poster"], CAIRO_CARD["alt"])}</div>',
        extra=evidence(CAIRO_CARD["evidence"][:4], "Production evidence")
        + chips(["Python", "FastAPI", "Celery and Redis", "PostgreSQL", "React", "Playwright", "Docker"])
        + action_links(CAIRO_CARD["acts"] + [("doc", "Case study", "projects/cairo.html")]))
    aim = research_card(
        "Research Software Engineer", "LLM evidence extraction from clinical interviews",
        "AI-M Program, University of Toronto, with Unity Health Toronto and University Health Network",
        "September 2026 to present",
        "<p>Built with one other researcher under Dr. Bazen Teferra, toward publication. Clinical data, so the "
        "repository is private and the picture is the pipeline, not the data.</p>",
        media=f'<div class="rmedia diagram">{flow(AIM_FLOW)}</div>',
        extra=f'<ul class="mchips">{"".join(f"<li>{escape(m)}</li>" for m in AIM_METRICS)}</ul>'
        + chips(["Python", "LLM APIs", "Pydantic", "Calibration", "pytest", "GitHub Actions"]))
    istep = research_card(
        "Research Assistant", "Engineering education research",
        "ISTEP, University of Toronto, with Dr. Qin Liu",
        "May to August 2025, May to August 2026, and September 2026 to March 2027",
        "<p>Survey analysis comparing undeclared and direct-entry engineering students with Fisher's exact, "
        "Mann-Whitney U and equivalence tests.</p>",
        extra=f'<ul class="mchips">{"".join(f"<li>{escape(m)}</li>" for m in ISTEP_METRICS)}</ul>'
        + chips(["Python", "pandas", "SciPy", "Equivalence testing", "Qualitative coding"]))
    return cairo + aim + istep


def skills():
    groups = "".join(f'<div class="sgroup"><h3>{g}</h3>{chips(items)}</div>' for g, items in SKILLS)
    return f'<div class="skills">{groups}</div>'


def education():
    edu = "".join(f"<li><b>{escape(t)}</b> <span>{escape(d)}</span></li>" for t, d in EDUCATION)
    cred = "".join(f"<li>{escape(c)}</li>" for c in CREDENTIALS)
    return (f'<div class="two"><div><h2 id="education">Education</h2><ul class="plain">{edu}</ul></div>'
            f'<div><h2 id="credentials">Credentials</h2><ul class="plain">{cred}</ul></div></div>')


def home_body():
    return (HERO + how_strip()
            + '<section class="block" id="research"><h2>Current research</h2>'
              '<p class="intro">Three research roles at the University of Toronto.</p>'
              f'<div class="research">{research()}</div></section>'
            + '<section class="block" id="work"><h2>Selected work</h2>'
              '<p class="intro">Production-ready, with the evidence linked. Each clip is a muted cut of the real '
              'system; open a case study for the problem, approach, result and my part.</p>'
              '<div class="work">' + "".join(project_card(c) for c in WORK_CARDS) + "</div></section>"
            + '<section class="block" id="earlier"><h2>Earlier machine learning projects</h2>'
              '<p class="intro">Personal projects, 2026.</p>'
              '<div class="small-grid">' + "".join(project_card(c) for c in EARLIER_CARDS) + "</div></section>"
            + f'<section class="block" id="skills"><h2>Skills and technologies</h2>{skills()}</section>'
            + f'<section class="block" id="experience"><h2>Experience</h2>{timeline()}</section>'
            + f'<section class="block">{education()}</section>')
