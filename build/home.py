"""Home page: hero, how I build, current research, selected work, earlier projects, skills, experience,
education and credentials. Every figure comes from the master resume or a repository on origin/main."""
from html import escape

from render import project_card, chips, loop_video, action_links, RESUME
from features import feature_grid
from content import CAIRO_CARD, WORK_CARDS, PROTO_CARDS, EARLIER_CARDS
from timeline import timeline
from diagrams import ISTEP_ACTIVITIES
from icons import COPY, TICK

AVAILABILITY = "Open to AI, software, cloud and data engineering roles &middot; Full time from May 2027"

COPY_BTN = ('<button type="button" class="btn copy" id="copy-email" data-copy="nabeegh.as.khan@gmail.com" '
            f'aria-label="Copy email address" title="Copy email address">{COPY}{TICK}</button>')

HERO = f"""<section class="hero" aria-label="Introduction">
<img class="face" src="assets/site/headshot.jpg" width="260" height="260" alt="Nabeegh Khan">
<div><h1>Nabeegh Khan</h1>
<p class="lede">Research software engineer. I am building <a href="projects/cairo.html">cAIro</a> (conversational
assessment of code understanding), my Master of Engineering project: students write code, an agent questions them about
the code they wrote, and each student gets an assessment and a conceptual feedback report. At the University of
Toronto's Artificial Intelligence for Mental Health (AI-M) Program, I build an LLM pipeline that extracts evidence of
mental health symptoms from clinical interviews. I learn fast: I built <a href="projects/jurisengine.html">JurisEngine</a>,
a legal research prototype, in five days.</p>
<p class="meta">Master of Engineering, Electrical and Computer Engineering, University of Toronto, expected April 2027.
Nearly six years of professional engineering experience.</p>
<p class="meta loc"><svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" style="vertical-align:-2px;margin-right:4px"><path fill="currentColor" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>Cambridge, Ontario</p>
<p class="avail">{AVAILABILITY}</p>
<div class="links"><span class="mail"><a class="btn primary" href="mailto:nabeegh.as.khan@gmail.com" title="nabeegh.as.khan@gmail.com">Email me</a>{COPY_BTN}</span>
<a class="btn" href="{RESUME}">Resume</a></div></div></section>"""

# (what, how it shows) for the "How I build" strip
HOW = [
    ("Scope first", "Each build starts from a written design decision checked against the literature or the source: "
                    "cAIro was designed from over 380 papers."),
    ("Tested in CI", "Over 10,000 tests on cAIro, over 300 as a required CI check on AI-M, and unit, integration and "
                     "end-to-end suites in CI on FitnessCoach and ContentCollab."),
    ("Deployed", "ContentCollab on Kubernetes with automatic rollback, FitnessCoach on Vercel and Neon, and cAIro "
                 "on DigitalOcean."),
    ("Evaluated", "AI-M scored against psychiatrists' evidence annotations, with a two-rater audit; cAIro's LLM judge "
                  "is set up to be checked against two human raters."),
]

# (stage kind, step): the kind colours the box (input, model, check, output)
AIM_FLOW = [("in", "Interview transcript"), ("model", "LLM extracts evidence per questionnaire item"),
            ("check", "Exact quote checked in code"), ("check", "Abstains on unclear answers"),
            ("model", "Calibrated confidence"), ("out", "Scored against psychiatrists' annotations")]
AIM_METRICS = ["Recall 0.859, prompt v10, 17 validation sessions", "Precision 0.546",
               "Calibration error 0.24 to 0.05 with temperature scaling (prompt v6)", "22 of 22 entries correct in a two-rater audit of one session",
               "28 test sessions untouched", "Over 300 tests, a required CI check"]
BRIEF = "https://hdl.handle.net/1807/154569"  # public research brief on TSpace, CC BY-NC 4.0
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

# Machine learning first, then research ethics, Stanford, and the professional licences last (his order, Dec 20).
CREDENTIALS = [
    "Machine Learning Summer School 2026, Cohere Labs Open Science Community.",
    "Supervised Machine Learning, and Python for Machine Learning, WatSPEED, University of Waterloo.",
    "TCPS 2: CORE 2022, Course on Research Ethics, Panel on Research Ethics, Government of Canada. May 2026.",
    "EE284A Introduction to IoT, Stanford (graduate, Spring 2024), A+. One of 10 admitted globally to "
    "Dr. Fouad Tobagi's class.",
    "Professional Engineer (P.Eng), Professional Engineers Ontario.",
    "Project Management Professional (PMP), Project Management Institute.",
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
        media=f'<div class="rmedia">{loop_video(CAIRO_CARD["loop"], CAIRO_CARD["poster"], CAIRO_CARD["alt"], eager=True)}</div>',
        extra=feature_grid(CAIRO_CARD["features"], "Production features")
        + chips(["Python", "FastAPI", "Celery and Redis", "PostgreSQL", "React", "Playwright", "Docker"])
        + action_links(CAIRO_CARD["acts"] + [("doc", "Case study", "projects/cairo.html")]))
    aim = research_card(
        "Research Software Engineer", "LLM evidence extraction from clinical interviews",
        "Artificial Intelligence for Mental Health (AI-M) Program, University of Toronto, with Unity Health Toronto and University Health Network",
        "September 2026 to present",
        "<p>Built with one other researcher under Dr. Bazen Teferra, toward publication. Clinical data, so the "
        "repository is private and the picture is the pipeline, not the data.</p>",
        media=f'<div class="rmedia diagram">{aim_flow()}</div>',
        extra=f'<ul class="mchips">{"".join(f"<li>{escape(m)}</li>" for m in AIM_METRICS)}</ul>'
        + chips(["Python", "LLM APIs", "Pydantic", "Calibration", "pytest", "GitHub Actions"]))
    istep = research_card(
        "Research Assistant", "Engineering education research",
        "ISTEP, University of Toronto, with Dr. Qin Liu",
        "May to August 2025, May to August 2026, and September 2026 to March 2027",
        "<p>Survey analysis comparing undeclared and direct-entry engineering students with Fisher's exact, "
        "Mann-Whitney U and equivalence tests.</p>"
        f'<p class="figsrc">Chart: first-year activities, 2024 to 2026 surveys. Only the design-team gap was '
        f'statistically significant (p = .004). Redrawn from our <a href="{BRIEF}">public research brief</a> '
        '(Liu, Khan and Evans, September 2026, CC BY-NC 4.0).</p>',
        media=f'<div class="rmedia diagram">{ISTEP_ACTIVITIES}</div>',
        extra=f'<ul class="mchips">{"".join(f"<li>{escape(m)}</li>" for m in ISTEP_METRICS)}</ul>'
        + chips(["Python", "pandas", "SciPy", "Equivalence testing", "Qualitative coding"]))
    return cairo + aim + istep


# Where each skill shows up on this site: the stacks listed on the project pages and research cards.
USED_IN = {
    "cAIro": ["Python", "FastAPI", "Celery and Redis", "PostgreSQL", "React", "Playwright", "Docker", "LLM-as-judge"],
    "AI-M": ["Python", "Pydantic", "pytest", "GitHub Actions CI", "Temperature scaling", "OpenAI and OpenRouter APIs"],
    "ISTEP": ["Python", "pandas", "SciPy"],
    "JurisEngine": ["Python", "FastAPI", "PostgreSQL", "Supabase", "Vercel"],
    "ContentCollab": ["Kubernetes", "PostgreSQL", "Prometheus and Grafana", "GitHub Actions CI"],
    "FitnessCoach": ["Next.js", "React", "TypeScript", "Prisma", "PostgreSQL", "Vercel"],
    "3GPP RAG": ["Python", "ChromaDB", "RAGAS", "RAG", "FastAPI"],
    "Anomaly detection": ["PyTorch", "MLflow", "FastAPI", "Docker", "Spark SQL"],
    "6G beam prediction": ["PyTorch", "PEFT and LoRA", "Hugging Face Transformers", "ONNX and INT8", "Weights & Biases"],
}


def skill_chips(items):
    out = []
    for i in items:
        where = [p for p, used in USED_IN.items() if i in used]
        if where:
            tip = "Used in " + ", ".join(where)
            out.append(f'<span class="used" tabindex="0" data-used="{escape(tip)}" title="{escape(tip)}">{escape(i)}</span>')
        else:
            out.append(f"<span>{escape(i)}</span>")
    return '<div class="chips">' + "".join(out) + "</div>"


def skills():
    groups = "".join(f'<div class="sgroup"><h3>{g}</h3>{skill_chips(items)}</div>' for g, items in SKILLS)
    return f'<div class="skills">{groups}</div>'


def aim_flow():
    steps = "".join(f'<li class="st-{k}">{escape(t)}</li>' for k, t in AIM_FLOW)
    return f'<ol class="vflow" aria-label="AI-M pipeline, top to bottom">{steps}</ol>'


# Checked against his finisher certificates (_portfolio_assets/race_certificates), 21 Dec 2026. The TTC Challenge was virtual and ranked by who
# finished the distance first, so it is worded as "first to finish", never as a race win.
TTC = "https://results.raceroster.com/v3/events/bfjfrt6qny35nws3/race/152204/participant/cmd4twrvkbdemcsu"
IRON = "https://dragonboat.skule.ca/home/index.php/about-us/hall-of-fame/"
OUTSIDE = ('<h2 class="outside-h">Outside work</h2><p class="outside">Dragon boat racing with the University of Toronto '
           f'Iron Dragons, <a href="{IRON}">2025 Rookie of the Year</a>, and distance running: '
           '<a href="assets/races/muskoka-10k-2022.png">second of 206</a> in the 2022 Muskoka Marathon 10K (41:00), a '
           '<a href="assets/races/toronto-marathon-2022.png">3:12:39 marathon</a> in Toronto, a '
           '<a href="assets/races/hamilton-half-2022.png">1:27:45 half marathon</a> in Hamilton, and '
           f'<a href="{TTC}">first of 308 to finish</a> Line 1 of the virtual 2023 TTC Challenge.</p>')


def credentials():
    cred = "".join(f"<li>{escape(c)}</li>" for c in CREDENTIALS)
    return f'<h2>Credentials</h2><ul class="plain creds">{cred}</ul>{OUTSIDE}'


def home_body():
    return (HERO + how_strip()
            + '<section class="block band" id="research"><h2>Research in depth</h2>'
              '<p class="intro">The systems and findings behind three of the current roles.</p>'
              f'<div class="research">{research()}</div></section>'
            + '<section class="block" id="work"><h2>Selected work</h2>'
              '<p class="intro">Open a case study for the approach, the result and my part.</p>'
              '<h3 class="subhead">Deployed team systems</h3>'
              '<div class="work">' + "".join(project_card(c) for c in WORK_CARDS) + "</div>"
              '<h3 class="subhead">Prototypes</h3>'
              '<div class="work">' + "".join(project_card(c) for c in PROTO_CARDS) + "</div></section>"
            + '<section class="block band" id="earlier"><h2>Earlier machine learning projects</h2>'
              '<p class="intro">Personal projects, 2026.</p>'
              '<div class="small-grid">' + "".join(project_card(c) for c in EARLIER_CARDS) + "</div></section>"
            + f'<section class="block" id="skills"><h2>Skills and technologies</h2>{skills()}</section>'
            + f'<section class="block band" id="experience"><h2>Experience</h2>{timeline()}</section>'
            + f'<section class="block" id="credentials">{credentials()}</section>')
