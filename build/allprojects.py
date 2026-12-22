"""The All projects page: every public repository in one line. Facts come from each repository's README
(read 22 December 2026) or from the project pages on this site. Assignment code is not listed."""
from render import page, SITE

GH = "https://github.com/nabeegh-khan/"

# (name, repository url, what it is, the finding, stack)
REPOS = [
    ("ContentCollab", GH + "contentcollab", "Team cloud project: real-time document review on Kubernetes.",
     "PostgreSQL data outlasted 4 of 4 disruption events.", "Node.js, PostgreSQL, Redis, Kubernetes"),
    ("FitnessCoach", "https://github.com/harunm1/FitnessCoach", "Team web app with an AI fitness coach.",
     "Every plan the model writes is checked in code before it is shown.", "Next.js, TypeScript, Prisma, PostgreSQL"),
    ("JurisEngine", GH + "jurisengine", "Canadian employment-law answers with cited sections.",
     "100% jurisdiction precision over 27,918 served citations.", "Python, FastAPI, PostgreSQL"),
    ("3gpp-rag", GH + "3gpp-rag", "Question answering over 3GPP specifications, with citations.",
     "RAGAS context recall 0.750 on a 10-question set.", "Python, ChromaDB, FastAPI"),
    ("Real-time anomaly detection", GH + "real-time-anomaly-mlops", "Streaming anomaly detection with model serving.",
     "Test ROC-AUC 0.642.", "Kafka, Spark, PyTorch, MLflow"),
    ("6G beam prediction", GH + "6g-lwm-beam-prediction", "LoRA fine-tuning of a wireless foundation model.",
     "On a new scenario, with 20% of its data, adapters on 4.82% of parameters came within 0.3 points of "
     "full fine-tuning.", "PyTorch, LoRA, ONNX"),
    ("Ontario electricity demand", GH + "Ontario-Electricity-Demand-Forecasting",
     "Course project: next-hour demand forecasting with five models.",
     "A neural network had the lowest test error, 203.92 MW RMSE, with last-hour demand as a feature.",
     "Python, scikit-learn, XGBoost"),
    ("AI in education, bibliometrics", GH + "ai-education-bibliometric-analysis",
     "Study of 4,403 research papers on AI in education.",
     "Publications grew about 30.7% a year from 2015 to 2022, and topics shifted after ChatGPT.",
     "Python, BERTopic, statsmodels"),
    ("AI in education, mixed methods", GH + "ai-education-mixed-methods",
     "Survey data set against 465 Reddit posts.",
     "Surveys rate AI highly, while posts on AI in academic writing are the least positive.",
     "Python, spaCy, BERTopic"),
    ("CAD/USD features", GH + "cadusd-cot-feature-engineering",
     "Course team project, my part: features for weekly exchange-rate forecasting.",
     "The log return is stationary and the log price is not.", "Python, pandas, statsmodels"),
    ("Canada innovation policy", GH + "canada-innovation-policy-analysis",
     "Course team project, my parts: news and video collection and policy charts.",
     "Recommendations from two findings reports fed the team's policy proposal.", "Python, NewsAPI, YouTube Data API"),
    ("This website", GH + "nabeegh-khan.github.io", "The source of this portfolio.",
     "Static pages from a small Python build.", "Python, HTML, CSS"),
]


def all_projects_page():
    rows = "".join(f'<li><h2><a href="{u}">{n}</a></h2><p>{w} <b>{f}</b> <span>{s}</span></p></li>'
                   for n, u, w, f, s in REPOS)
    body = ('<p class="crumb"><a href="../index.html#work">Back to all work</a></p>'
            '<div class="phead"><h1>All projects</h1><p class="one">Every public repository, one entry each.</p></div>'
            f'<ul class="repos">{rows}</ul>')
    return page("All projects | Nabeegh Khan", "Every public repository by Nabeegh Khan, with the finding and stack.",
                body, "../", url=SITE + "projects/all.html")
