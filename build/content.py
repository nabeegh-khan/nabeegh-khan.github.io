"""Site content. Every figure here comes from the master resume (master.docx),
a project README or report on origin/main, or the Vector Institute pages cited
on the JurisEngine page. Sources are named next to each project."""

from pathlib import Path

VECTOR_MLA = "https://vectorinstitute.ai/research-talent/students/machine-learning-associates/"
VECTOR_FASTLANE = "https://vectorinstitute.ai/ai-adoption/startups/fastlane/"

# ---------- cAIro (resume: Research Software Engineer, MEng project) ----------
CAIRO = dict(
    slug="cairo", section="research", short="cAIro",
    title="cAIro: a conversational agent that checks code understanding",
    plain_title="cAIro", role="Research Software Engineer, Master of Engineering project, University of Toronto. "
    "Solo, under Dr. Salma Emara. September 2026 to April 2027",
    one="A student writes code; the agent then questions them about it, asks a follow-up only after "
    "a wrong, partial or vague answer, and scores the answers.",
    one_plain="A conversational agent that tests students' understanding of the code they wrote.",
    links=[],
    glance=[
        ("Problem", "A program that passes its tests does not show the student understands it. Instructors cannot "
         "question every student about their own code."),
        ("Approach", "Designed from over 380 papers. A Python backend with sandboxed runs, a job queue and "
         "PostgreSQL, joined to a mobile-first React and Tailwind front end. Answers are scored by an LLM judge "
         "that will be checked against two human co-raters with Gwet's AC1."),
        ("Result", "Deployed live for a January 2027 student pilot, with over 10,000 tests including Playwright "
         "end-to-end tests in CI. The work-in-progress abstract was accepted to the American Society for "
         "Engineering Education (ASEE) 2027 conference."),
        ("My part", "Everything, working alone: design, backend, front end, evaluation, and the instructor and "
         "research tools (tasks authored from a handout, a versioned rubric recorded per session, a live dashboard "
         "of grounding and judge agreement, and a 503-session simulated-student sweep scored by a blind LLM judge)."),
    ],
    stack=["Python", "PostgreSQL", "Job queue", "React", "Tailwind", "LLM-as-judge", "Playwright"],
    demo_intro="A muted recording of a student session on the deployed system.",
    demo=[dict(kind="video", src="assets/cairo/cairo_hero_20s.mp4",
               caption="Student session: the agent asks about the student's own program.")],
    shots=[
        dict(src="assets/cairo/pilot-cpp-16dec__08-conversation-q1-1366.png",
             caption="The assessment: the agent asks about the student's own program, with a scratch pad beside it."),
        dict(src="assets/cairo/pilot-cpp-16dec__12-report-ready-1366.png",
             caption="The feedback report at the end of a session."),
        dict(src="assets/cairo/instructor-15dec__session-instructor-1366-light.png",
             caption="Session start, with the rules students follow."),
    ],
    figs=[dict(src="assets/cairo/fig1_architecture.png", light=True,
               caption="System architecture (paper figure 1).")],
    shots_intro="Real captures of the deployed application. The repository is private, so there is no public "
    "link.",
)

CAIRO_CARD = dict(slug="cairo", short="cAIro", title=CAIRO["title"],
                  role="Research Software Engineer, Master of Engineering project. September 2026 to April 2027",
                  summary=CAIRO["one"],
                  metric="Over 10,000 tests in CI. ASEE 2027 abstract accepted.",
                  stack=["Python", "PostgreSQL", "React", "LLM-as-judge"],
                  loop="assets/cairo/cairo_hero_20s.mp4", alt="cAIro student session recording")

# ---------- JurisEngine (resume + Vector pages, read December 19, 2026) ----------
JURIS_CALLOUT = f"""<div class="callout">
<p><b>Shortlisted for the Vector Institute FastLane Machine Learning Associate (MLA) Winter 2027 program.</b></p>
<p>Vector describes the MLA program as one that &ldquo;enables students and recent graduates to work with Canadian
startups on real-world AI implementations,&rdquo; and looks for &ldquo;students or recent graduates (within 1 year)
from AI-related graduate programs in Canada.&rdquo; Through FastLane, a startup gets &ldquo;access to top AI
talent&rdquo; and is paired with one or two Machine Learning Associates for four months.</p>
<p><cite>Source: Vector Institute, <a href="{VECTOR_MLA}">Machine Learning Associates</a> and
<a href="{VECTOR_FASTLANE}">FastLane Program</a> pages, read December 19, 2026.</cite></p></div>"""

JURIS = dict(
    slug="jurisengine", section="work", short="JurisEngine",
    title="JurisEngine: jurisdiction-aware AI for Canadian employment law", plain_title="JurisEngine",
    role="Solo. Built in five days part-time, November 2026, and demoed live to the industry partner.",
    one="Answers an employment-law question with cited sections from the right province's law in force on the "
    "date, or refuses.",
    one_plain="Jurisdiction-aware AI for Canadian employment law that answers with cited sections or refuses.",
    links=[("Repository", "https://github.com/nabeegh-khan/jurisengine")],
    callout=JURIS_CALLOUT,
    glance=[
        ("Problem", "The same 46-hour week is 2 hours of overtime in Ontario and 6 in British Columbia. An answer "
         "that cites the wrong province's law is worse than no answer."),
        ("Approach", "Designed from 14 legal AI papers. Code resolves the province and the law in force on the "
         "date, retrieval is limited to those sections, and a validator checks every citation, quote "
         "and number. A FastAPI service on Supabase PostgreSQL, deployed on Vercel."),
        ("Result", "Met all four success metrics on the 40-question evaluation set (contamination, citation resolution, refusal "
         "precision and recall, error replay), checked in CI on main. Across the larger runs: 100% jurisdiction precision over 27,918 served citations, all 220 served answers passing the "
         "consistency audit, 100% repeatable answers (110 of 110 asks gave the identical answer), and 99.7% of the 1,528 cases that should be refused were "
         "refused."),
        ("My part", "All of it: research, design, code, evaluation and the live demo to the industry partner."),
    ],
    stack=["Python", "FastAPI", "Supabase PostgreSQL", "SQL full-text search", "Vercel", "CI gates"],
    demo_intro="The recorded demo of the web interface, with the sound removed.",
    demo=[dict(kind="video", src="assets/jurisengine/je_demo_web.mp4", poster="assets/jurisengine/je_demo_poster.jpg",
               caption="An Ontario worker's 46-hour week, the same week in British Columbia and Alberta, a refusal "
               "when the governing law is unclear, and the validator blocking a draft that cites the wrong province.")],
    shots_intro="Frames cut from the recorded demo of the running application.",
    shots=[
        dict(src="assets/jurisengine/je_ontario-answer.jpg",
             caption="Ontario: 2 hours of overtime, computed outside the model, with the Employment Standards Act "
             "2000 sections quoted beneath."),
        dict(src="assets/jurisengine/je_bc-answer.jpg",
             caption="The same week for a British Columbia worker gives 6 hours, from British Columbia's Act."),
        dict(src="assets/jurisengine/je_refusal.jpg",
             caption="A refusal: a remote worker at home in Quebec whose employer has no Quebec office. The facts do "
             "not show which law governs, so no overtime is computed."),
        dict(src="assets/jurisengine/je_validator.jpg",
             caption="The validator at work: a prepared draft citing British Columbia law for an Ontario question is "
             "blocked and the Ontario sections are shown instead."),
    ],
    figs_intro="From the pitch to the industry partner.",
    figs=[
        dict(src="assets/jurisengine/pipeline_slide.png", light=True,
             caption="The pipeline: jurisdiction is decided by code before retrieval, never by the model."),
        dict(src="assets/jurisengine/overtime_example.png", light=True,
             caption="Why it matters: the same week, different overtime in each province."),
    ],
)
JURIS_CARD = dict(slug="jurisengine", short="JurisEngine", title=JURIS["title"],
                  role="Proof of concept, solo. November 2026. Shortlisted, Vector Institute FastLane MLA Winter 2027",
                  summary=JURIS["one"],
                  metric="Met all four success metrics on the 40-question evaluation set; 100% jurisdiction precision over 27,918 served citations",
                  stack=["FastAPI", "Supabase PostgreSQL", "SQL full-text search", "Vercel"],
                  loop="assets/jurisengine/je_card_loop.mp4",
                  alt="JurisEngine answering an overtime question with a computed answer")

# ---------- ContentCollab (resume + contentcollab README, 5 December counts) ----------
CC = dict(
    slug="contentcollab", section="work", short="ContentCollab",
    title="ContentCollab: real-time document review on Kubernetes", plain_title="ContentCollab",
    role="Team of four, ECE1779 Cloud Computing. October to December 2026. I wrote 96 of the team's 119 merged "
    "pull requests: architecture, Kubernetes cloud infrastructure, CI/CD, monitoring, the worker and the browser client.",
    one="A cloud application for reviewing documents together, with live comments, run on DigitalOcean Kubernetes.",
    one_plain="Real-time document review on DigitalOcean Kubernetes.",
    links=[("Repository", "https://github.com/nabeegh-khan/contentcollab")],
    glance=[
        ("Problem", "A collaborative app has to keep working and keep its data when a pod, a node or the database "
         "goes down, and has to scale under load."),
        ("Approach", "DigitalOcean Kubernetes with TLS, 2 to 5 API pods on an autoscaler, PostgreSQL on volumes, "
         "Prometheus and Grafana, and an operations page with a live database-restart drill."),
        ("Result", "PostgreSQL data outlasted 4 of 4 disruption events, including a node drain; a database or "
         "storage outage answers 503 with a plain message. Load tested up to 250 requests a second. A deploy gate "
         "was proven by rolling back a broken release live."),
        ("My part", "96 of the team's 119 merged pull requests: the cluster, Kustomize overlays, Gateway with HTTPS, "
         "PostgreSQL with backup and a second instance, the autoscaler and disruption budget, the CI/CD pipeline, "
         "monitoring and the operations page, the worker, the serverless function and four web client panels "
         "(versions, comparison, sharing, upload). Co-presented the live demo and assembled the final report."),
    ],
    stack=["Kubernetes", "DigitalOcean", "PostgreSQL", "Redis", "Socket.IO", "Prometheus", "Grafana", "GitHub Actions"],
    demo_intro="A muted excerpt of the team demo. The cluster was shut down after the course to stop billing, "
    "so there is no live link.",
    demo=[dict(kind="video", src="assets/contentcollab/contentcollab_hero_22s.mp4",
               caption="A comment typed in one window appears in the other.")],
    shots_intro="Real captures of the running application, signed in as the demo admin account.",
    shots=[
        dict(src="assets/contentcollab/live-comment.png", caption="Live comments on a shared document."),
        dict(src="assets/contentcollab/operations.png",
             caption="The operations page I built, with the database-restart drill."),
        dict(src="assets/contentcollab/ops-grafana-embed.png",
             caption="Grafana embedded in the operations page (evidence capture, November 28)."),
        dict(src="assets/contentcollab/documents-page.png", caption="The documents page."),
        dict(src="assets/contentcollab/share-display.png", caption="Sharing panel, one of the four client panels I built."),
        dict(src="assets/contentcollab/cicd-runs.png", caption="CI/CD runs on GitHub Actions."),
    ],
    figs=[
        dict(src="assets/contentcollab/autoscaling.png", light=True,
             caption="Load test: the API scaled from 2 to 5 replicas under load and back to 2 about 3.4 minutes "
             "after it stopped."),
        dict(src="assets/contentcollab/failure-recovery.png", light=True,
             caption="Failure modes and how the system recovers from each."),
        dict(src="assets/contentcollab/request-path.png", light=True,
             caption="Request path: a comment goes through an API pod, PostgreSQL and Redis to the second browser."),
    ],
)
CC_CARD = dict(slug="contentcollab", short="ContentCollab", title=CC["title"],
               role="Team of four. October to December 2026. 96 of 119 merged pull requests: architecture, Kubernetes cloud, CI/CD, monitoring, worker",
               summary="A cloud application for reviewing documents together, with live comments.",
               metric="96 of 119 merged pull requests. Load tested up to 250 requests a second.",
               stack=["Kubernetes", "DigitalOcean", "PostgreSQL", "Prometheus"],
               loop="assets/contentcollab/contentcollab_hero_22s.mp4",
               alt="ContentCollab live comment appearing in a second window")

# ---------- FitnessCoach (resume + FitnessCoach README sections 4, 5, 9, 10) ----------
FC = dict(
    slug="fitnesscoach", section="work", short="FitnessCoach",
    title="FitnessCoach: an AI fitness coach web application", plain_title="FitnessCoach",
    role="Team of four, ECE1724 Advanced Web Development. October to December 2026. I wrote 117 of the team's 152 merged "
    "pull requests: the foundation, CI, the AI coach and its evaluation, and training features such as the deload week and program templates.",
    one="A training app where a quiz gives a verified weekly plan, sessions are logged, and an LLM coach answers "
    "questions about the user's own plan and history.",
    one_plain="An AI fitness coach web application with a verified plan and a guarded LLM coach.",
    links=[("Repository", "https://github.com/harunm1/FitnessCoach")],
    glance=[
        ("Problem", "An LLM can write a plan that looks right but names exercises the app does not have, or approve "
         "an unsafe load. A coach is only useful if code checks what the model says."),
        ("Approach", "A Next.js, React and TypeScript app on Vercel with Neon PostgreSQL. Groq first and Gemini as "
         "fallback; every plan passes one verifier against the exercise library, the user's equipment and injuries "
         "and the requested days; chat replies stream a sentence at a time, each checked by crisis and red-flag "
         "guardrails before display."),
        ("Result", "In the coach evaluation, Groq and Gemini each passed the verifier on the first reply for 10 of "
         "10 profiles with a capped exercise list; with the whole library offered, the production chain passed "
         "9 of 10. CI replays those replies."),
        ("My part", "117 of the team's 152 merged pull requests: the foundation (Prisma schema, migrations, "
         "exercise seed, CI) and the AI coach (providers with fallback, plan verifier, starter-plan rules, guarded "
         "streaming chat, demo mode, &ldquo;Personalize with the coach&rdquo;, the coach evaluation with its CI "
         "replay), plus a load guard, pain-report memory, coaching styles, a deload week, program templates and a "
         "Hevy CSV import. Integrated all four members' drafts into the final report."),
    ],
    stack=["Next.js", "React", "TypeScript", "Prisma", "Neon PostgreSQL", "Groq", "Gemini", "Vercel", "Playwright"],
    demo_intro="A muted excerpt of the team demo recording, cropped to the app.",
    demo=[dict(kind="video", src="assets/fitnesscoach/fc_coach_loop.mp4",
               caption="The coach: a question about today's exercise and the streamed reply.")],
    shots_intro="Real captures of the running application. The first is a frame from the team's demo recording; "
    "the others come from the repository's screenshot set.",
    shots=[
        dict(src="assets/fitnesscoach/fc_coach_chat.jpg",
             caption="The AI coach I built answering a question about the user's plan, with quick replies for a "
             "swap or an easier or harder set."),
        dict(src="assets/fitnesscoach/programs-1280-dark.png",
             caption="Program templates, one of the features I built."),
        dict(src="assets/fitnesscoach/import-1280-dark.png",
             caption="Hevy CSV import, which validates every row before it reaches PostgreSQL."),
        dict(src="assets/fitnesscoach/session-1280-dark.png", caption="A workout session."),
        dict(src="assets/fitnesscoach/progress-1280-dark.png", caption="The progress view."),
    ],
    figs=[
        dict(src="assets/fitnesscoach/coach-plan-path.png", light=True,
             caption="Coach plan path: the quiz gives a rule-based starter plan; Personalize asks Groq, then Gemini; "
             "every plan passes the same verifier before it is saved."),
    ],
)
FC_CARD = dict(slug="fitnesscoach", short="FitnessCoach", title=FC["title"],
               role="Team of four. October to December 2026. 117 of 152 merged pull requests: foundation, CI, AI coach and its evaluation",
               summary="A training app with an LLM coach whose every plan and reply is checked in code.",
               metric="117 of 152 merged pull requests",
               stack=["Next.js", "TypeScript", "Neon PostgreSQL", "Groq and Gemini"],
               loop="assets/fitnesscoach/fc_coach_loop.mp4", alt="FitnessCoach coach answering a question")

# ---------- 3gpp-rag (3gpp-rag README) ----------
RAG_FLOW = [
    ("Offline indexing, run once", ["PDF specifications", "PyPDF loader",
                                    "Text splitter: 1,000 characters, 200 overlap",
                                    "OpenAI text-embedding-3-small", "ChromaDB: 18,187 chunks on disk"]),
    ("Online query, per request", ["Streamlit chat UI", "FastAPI /query endpoint",
                                   "ChromaDB similarity search, k = 5", "GPT-4o-mini with a citation prompt",
                                   "Answer with source citations"]),
]
RAG = dict(
    slug="3gpp-rag", section="work", short="3gpp-rag",
    title="3gpp-rag: cited answers from 3GPP specifications", plain_title="3gpp-rag",
    role="Personal project, 2026.",
    one="A retrieval-augmented assistant that answers questions about 5G NR specifications and cites the "
    "specification and page.",
    one_plain="Retrieval-augmented question answering over 3GPP specifications, with citations.",
    links=[("Demo on YouTube", "https://youtu.be/tEcylKm4xwk"),
           ("Repository", "https://github.com/nabeegh-khan/3gpp-rag")],
    glance=[
        ("Problem", "3GPP specifications run to thousands of pages of dense tables and cross-references; finding "
         "one fact means knowing which document and section to open."),
        ("Approach", "14 Release 18 and 19 specifications, 4,493 pages, split into 18,187 chunks in ChromaDB. A "
         "FastAPI endpoint retrieves the top 5 chunks and GPT-4o-mini answers with citations; a Streamlit chat "
         "interface sits on top."),
        ("Result", "Evaluated with RAGAS on a 10-question test set: faithfulness 0.675, answer relevancy 0.628, "
         "context precision 0.675 and context recall 0.750."),
        ("My part", "All of it."),
    ],
    stack=["Python", "ChromaDB", "OpenAI embeddings", "GPT-4o-mini", "FastAPI", "Streamlit", "RAGAS"],
    demo_intro='A muted 40-second excerpt. The full demo with narration is <a href="https://youtu.be/tEcylKm4xwk">on YouTube</a>.',
    demo=[dict(kind="video", src="assets/3gpp-rag/3gpp_demo_clip.mp4",
               caption="Questions answered in the Streamlit chat, each with the specification and page cited.")],
    shots=[
        dict(src="assets/3gpp-rag/screenshot_01_modulation_orders.jpg",
             caption="Modulation orders for PDSCH, answered with the specification and page."),
        dict(src="assets/3gpp-rag/screenshot_02_multi_query.jpg",
             caption="Several questions in one session: modulation orders and subcarrier spacing."),
        dict(src="assets/3gpp-rag/screenshot_03_beam_management_coding.jpg",
             caption="Beam-management ML use cases and channel coding, with citations."),
    ],
    figs_intro="The architecture, redrawn from the README so the text stays readable.",
    figs=[], figs_extra=None,
)
RAG_CARD = dict(slug="3gpp-rag", short="3gpp-rag", title=RAG["title"], role="Research prototype, personal project. 2026",
                summary="Cited answers from 14 3GPP specifications, 4,493 pages.",
                metric="RAGAS context recall 0.750",
                stack=["ChromaDB", "FastAPI", "RAGAS"],
                loop="assets/3gpp-rag/3gpp-rag_hero_25s.mp4", alt="3gpp-rag answering a question")

# ---------- real-time-anomaly-mlops (README) ----------
ANOM = dict(
    slug="real-time-anomaly-mlops", section="earlier", short="Anomaly detection",
    title="Real-time anomaly detection with model serving", plain_title="Real-time anomaly detection",
    role="Personal project, 2026.",
    one="A streaming pipeline that scores time-series windows with an LSTM autoencoder, serves the model behind "
    "FastAPI and watches for data drift.",
    one_plain="Streaming anomaly detection with an LSTM autoencoder, model serving and drift monitoring.",
    links=[("Repository", "https://github.com/nabeegh-khan/real-time-anomaly-mlops")],
    glance=[
        ("Problem", "Flag anomalous stretches in streaming time-series data, where most anomalies are subtle and "
         "overlap with normal variation."),
        ("Approach", "38 Numenta Anomaly Benchmark series cut into 270,305 one-hour windows (9.3% anomalous), "
         "streamed through Kafka and Spark Structured Streaming. An LSTM autoencoder trained on normal windows "
         "only, tracked in MLflow, served by FastAPI, with Evidently drift reports and scheduled retraining."),
        ("Result", "ROC-AUC 0.642 on the test split. The fixed rule (95th percentile of normal validation error) "
         "scored test F1 0.215. A threshold tuned for F1 on validation scored worse on test, F1 0.164, trading "
         "precision (0.107 against 0.193) for recall (0.347 against 0.242). No drift between train and test "
         "(0 of 7 features)."),
        ("My part", "All of it."),
    ],
    figs_first=True,
    stack=["Kafka", "Spark Structured Streaming", "PyTorch", "MLflow", "FastAPI", "Evidently", "Docker"],
    demo=[],
    shots_intro="Real captures of the tools in the pipeline. No anomaly dashboard was built for this project; "
    "the detections are shown in the figures below.",
    shots=[
        dict(src="assets/real-time-anomaly-mlops/fastapi_swagger.png", light=True,
             caption="The FastAPI serving endpoint."),
        dict(src="assets/real-time-anomaly-mlops/fastapi_predict_response.png", light=True,
             caption="A prediction response from the endpoint."),
        dict(src="assets/real-time-anomaly-mlops/mlflow_training_runs.png", light=True,
             caption="MLflow experiment tracking."),
        dict(src="assets/real-time-anomaly-mlops/evidently_drift_table.png", light=True,
             caption="Evidently drift report: no drift detected between train and test."),
        dict(src="assets/real-time-anomaly-mlops/spark_streaming_output.png",
             caption="Spark Structured Streaming output in the terminal."),
    ],
    figs=[
        dict(src="assets/real-time-anomaly-mlops/nab_representative_series.png", light=True,
             caption="Representative benchmark series with labelled anomalies."),
        dict(src="assets/real-time-anomaly-mlops/reconstruction_error_distributions.png", light=True,
             caption="Reconstruction error for normal and anomalous windows on the validation and test splits."),
        dict(src="assets/real-time-anomaly-mlops/mlflow_loss_curve.png", light=True,
             caption="Training and validation loss over 20 epochs."),
    ],
)
ANOM_CARD = dict(slug="real-time-anomaly-mlops", short="Anomaly detection", title=ANOM["title"],
                 role="Personal project. 2026",
                 summary="Streaming LSTM-autoencoder anomaly detection with serving and drift checks.",
                 metric="Test ROC-AUC 0.642; 270,305 one-hour windows",
                 stack=["Spark", "PyTorch", "MLflow", "FastAPI"],
                 image="assets/real-time-anomaly-mlops/nab_representative_series.png", fit=True,
                 alt="Representative time series with labelled anomalies")

# ---------- 6g-lwm-beam-prediction (README) ----------
SIXG = dict(
    slug="6g-lwm-beam-prediction", section="earlier", short="6G beam prediction",
    title="6G beam prediction with LoRA on a large wireless model", plain_title="6G beam prediction",
    role="Personal project, 2026.",
    one="LoRA fine-tuning of the Large Wireless Model, a transformer for wireless channels, to predict mmWave beams, "
    "then ONNX export and INT8 quantization for deployment.",
    one_plain="LoRA fine-tuning, ONNX export and INT8 quantization for mmWave beam prediction.",
    links=[("Repository", "https://github.com/nabeegh-khan/6g-lwm-beam-prediction")],
    glance=[
        ("Problem", "A frozen foundation model underperformed raw channels by up to about 20 percentage points on beam prediction; full "
         "fine-tuning for every scenario is costly."),
        ("Approach", "Rank-4 LoRA adapters on the attention projections, 125K trainable parameters (4.82% of the "
         "total), trained on DeepMIMO ray-traced channels for three cities, then exported to ONNX and quantized."),
        ("Result", "76.8% top-1 on Miami. With 20% of the target city's data, LoRA matched full fine-tuning within "
         "0.3%. ONNX on CPU averaged 5.05 ms against 17.05 ms for PyTorch on GPU (3.38x, a cross-device comparison) at "
         "the same 73.0% accuracy; INT8 cut the model size by 69.5% for a 2.5-point drop."),
        ("My part", "All of it."),
    ],
    figs_first=True,
    stack=["PyTorch", "PEFT and LoRA", "Hugging Face", "ONNX", "INT8", "Weights & Biases"],
    demo=[], shots=[],
    figs_intro="Result charts generated by the notebooks. This project has no user interface, so there are no "
    "screenshots.",
    figs=[
        dict(src="assets/6g-lwm-beam-prediction/04_deployment_benchmark.png", light=True,
             caption="Deployment benchmark: latency, model size and accuracy for PyTorch, ONNX and INT8."),
        dict(src="assets/6g-lwm-beam-prediction/03_lora_rank_ablation.png", light=True,
             caption="LoRA rank ablation: rank 4 was best on two of three cities."),
        dict(src="assets/6g-lwm-beam-prediction/03_transfer_results.png", light=True,
             caption="Transfer to a new city with 20% of its data."),
        dict(src="assets/6g-lwm-beam-prediction/02_baseline_comparison.png", light=True,
             caption="Baseline: the frozen model against raw channels."),
        dict(src="assets/6g-lwm-beam-prediction/01_dataset_statistics.png", light=True,
             caption="Dataset statistics for the three cities."),
    ],
)
SIXG_CARD = dict(slug="6g-lwm-beam-prediction", short="6G beam prediction", title=SIXG["title"],
                 role="Personal project. 2026",
                 summary="LoRA adapters on 4.82% of parameters, then ONNX and INT8 for deployment.",
                 metric="76.8% top-1; ONNX on CPU 5.05 ms against 17.05 ms on GPU",
                 stack=["PyTorch", "LoRA", "ONNX"],
                 image="assets/6g-lwm-beam-prediction/04_deployment_benchmark.png", fit=True,
                 alt="Deployment benchmark chart")

PROJECT_PAGES = [CAIRO, JURIS, CC, FC, RAG, ANOM, SIXG]


# ---------- Redesign, December 20, 2026: posters, action links and production evidence ----------
# Evidence is from each repo's README, docs/evidence and GitHub Actions runs, read December 20, 2026
# (.claude/tmp/walk_20dec/EVIDENCE.json). cAIro's repository is private, so its items name the source file.
GH_CC = "https://github.com/nabeegh-khan/contentcollab"
GH_FC = "https://github.com/harunm1/FitnessCoach"
FC_LIVE = "https://fitness-coach-psi-olive.vercel.app"

CC["evidence"] = [
    ("CI/CD in GitHub Actions: 10 check jobs, images built per commit, a migration job and a gated rollout.",
     "Deploy run, December 5, 2026", f"{GH_CC}/actions/runs/47568241250"),
    ("Automatic rollback shown live: a deliberately broken release made the gate undo web, API and worker "
     "while the old pods kept serving.", "Rollback record", f"{GH_CC}/blob/main/docs/evidence/2026-11-23-rollback.txt"),
    ("641 API tests (Jest) and 655 web tests (Vitest) in that deploy run.", "Run log",
     f"{GH_CC}/actions/runs/47568241250"),
    ("Kubernetes on DigitalOcean: two-instance CloudNativePG, autoscaling from 2 to 5 API pods, Prometheus and "
     "Grafana, nightly backup to Spaces and a DigitalOcean Function.", "README", f"{GH_CC}#deployment-information"),
    ("Database failover checked in CI.", "Workflow", f"{GH_CC}/blob/main/.github/workflows/db-failover.yml"),
]
FC["evidence"] = [
    ("CI on every pull request: format, lint, type check, unit and integration tests against PostgreSQL 16, a "
     "production build and Playwright end-to-end tests.", "Workflow", f"{GH_FC}/blob/main/.github/workflows/ci.yml"),
    ("3,987 unit, 263 integration and 75 end-to-end tests; green on main on December 6, 2026.", "CI run",
     f"{GH_FC}/actions/runs/47716470387"),
    ("Deployed on Vercel with Neon PostgreSQL: each push to main redeploys and applies migrations, and each pull "
     "request gets a preview with its own database branch.", "README", f"{GH_FC}#8-deployment-information"),
    ("Advanced feature I built: the external AI API, Groq with Gemini failover and every plan checked by a verifier "
     "in code. Recorded replies replay 10 of 10 in CI; the live chain scored 9 of 10 on October 30.",
     "Coach evaluation", f"{GH_FC}/blob/main/docs/COACH_EVAL.md"),
    ("Teammate-built advanced feature: Better Auth with four access tiers and Stripe test-mode billing.",
     "Accounts", f"{GH_FC}/blob/main/docs/ACCOUNTS.md"),
]
CAIRO["evidence"] = [
    ("Deployed on a DigitalOcean droplet in Toronto with Docker Compose and automatic HTTPS, live for the "
     "January 11 to 15, 2027 pilot.", "Private repository: docs/DEPLOY.md", ""),
    ("Pull-based release: the server follows a tag that moves only after green tests, and a failed health check "
     "puts the previous release back.", "backend/deploy/deploy.sh", ""),
    ("8,976 backend, 1,667 page unit and 151 browser tests on December 13, 2026.", "docs/reports/DR3_REPORT.md", ""),
    ("Student page CI: type check, component tests with axe-core accessibility checks, and Playwright browser "
     "tests against the real API (five shards on full runs).", ".github/workflows/frontend.yml", ""),
    ("ASEE 2027 work-in-progress abstract accepted (November 9, 2026).", "docs/README_FULL.md", ""),
]

for _card, _page, _poster, _acts in (
    (CAIRO_CARD, CAIRO, "assets/cairo/cairo_hero_20s_poster.jpg",
     [("demo", "Demo", "projects/cairo.html#demo")]),
    (JURIS_CARD, JURIS, "assets/jurisengine/je_card_loop_poster.jpg",
     [("code", "Source code", "https://github.com/nabeegh-khan/jurisengine"),
      ("demo", "Demo", "projects/jurisengine.html#demo")]),
    (CC_CARD, CC, "assets/contentcollab/contentcollab_hero_22s_poster.jpg",
     [("code", "Source code", GH_CC), ("demo", "Demo", "projects/contentcollab.html#demo")]),
    (FC_CARD, FC, "assets/fitnesscoach/fc_coach_loop_poster.jpg",
     [("code", "Source code", GH_FC), ("demo", "Live app", FC_LIVE)]),
    (RAG_CARD, RAG, "assets/3gpp-rag/3gpp-rag_hero_25s_poster.jpg",
     [("code", "Source code", "https://github.com/nabeegh-khan/3gpp-rag"),
      ("demo", "Demo", "https://youtu.be/tEcylKm4xwk")]),
):
    _card["poster"] = _poster
    _card["acts"] = _acts
    _card["evidence"] = _page.get("evidence", [])
    _page["card"] = _card

ANOM_CARD.update(loop="assets/real-time-anomaly-mlops/anomaly_figures_loop.mp4",
                 poster="assets/real-time-anomaly-mlops/anomaly_figures_loop_poster.jpg",
                 media_note="Figures from the notebooks, 3 seconds each",
                 alt="Slideshow of the project's figures: series, error distributions, loss curve, API response, "
                     "drift table",
                 acts=[("code", "Source code", "https://github.com/nabeegh-khan/real-time-anomaly-mlops")])
SIXG_CARD.update(loop="assets/6g-lwm-beam-prediction/sixg_figures_loop.mp4",
                 poster="assets/6g-lwm-beam-prediction/sixg_figures_loop_poster.jpg",
                 media_note="Figures from the notebooks, 3 seconds each",
                 alt="Slideshow of the project's figures: dataset, baselines, LoRA rank ablation, transfer, "
                     "deployment benchmark",
                 acts=[("code", "Source code", "https://github.com/nabeegh-khan/6g-lwm-beam-prediction")])
FC["links"] = [("Repository", GH_FC), ("Live app", FC_LIVE)]
CC["links"] = [("Repository", GH_CC)]
for _c in (CC_CARD, FC_CARD):
    _c["stack"] = {"contentcollab": ["Kubernetes", "DigitalOcean", "Node.js", "TypeScript", "Socket.IO",
                                     "PostgreSQL", "Redis", "GitHub Actions", "Prometheus"],
                   "fitnesscoach": ["Next.js", "TypeScript", "Prisma", "Neon PostgreSQL", "Vercel",
                                    "Groq and Gemini", "Playwright", "GitHub Actions"]}[_c["slug"]]
WORK_CARDS = [CC_CARD, FC_CARD]
PROTO_CARDS = [JURIS_CARD, RAG_CARD]
EARLIER_CARDS = [ANOM_CARD, SIXG_CARD]

ANOM["card"] = ANOM_CARD
SIXG["card"] = SIXG_CARD

# ---------- Polish, December 20, 2026 evening: feature chips, plain-text private evidence, cAIro loops ----------
# Same sources as the evidence lists above; one short line each.
CC["features"] = [
    ("kubernetes", "Kubernetes on DigitalOcean"), ("scale", "Autoscaling 2 to 5 API pods"),
    ("rollback", "Automatic rollback, shown live"), ("githubactions", "CI/CD with 10 check jobs"),
    ("tests", "641 API and 655 web tests"), ("postgresql", "PostgreSQL, two instances"),
    ("failover", "Database failover tested in CI"), ("backup", "Nightly backups to Spaces"),
    ("prometheus", "Prometheus metrics"), ("grafana", "Grafana dashboards"), ("redis", "Redis"),
    ("socketdotio", "Live comments over Socket.IO"),
]
FC["features"] = [
    ("vercel", "Vercel, a preview per pull request"), ("neon", "Neon PostgreSQL, a branch per preview"),
    ("githubactions", "CI on every pull request"), ("tests", "3,987 unit tests"), ("tests", "263 integration tests"),
    ("browser", "75 Playwright end-to-end tests"), ("prisma", "Prisma migrations on deploy"),
    ("ai", "Groq with Gemini failover"), ("stripe", "Stripe test billing (teammate)"),
    ("lock", "Four access tiers (teammate)"),
]
CAIRO["features"] = [
    ("digitalocean", "DigitalOcean droplet, Toronto"), ("docker", "Docker Compose"),
    ("caddy", "Automatic HTTPS with Caddy"), ("rollback", "Health-checked release, auto rollback"),
    ("githubactions", "Release only after green CI"), ("tests", "Over 10,000 tests"),
    ("browser", "151 Playwright browser tests"), ("postgresql", "PostgreSQL"), ("redis", "Redis in the deployed stack"),
    ("people", "Student, instructor and researcher dashboards"),
]
# The cAIro repository is private: evidence is plain text, with no file paths or links.
CAIRO["evidence"] = [(c, "", "") for c, _l, _u in CAIRO["evidence"]]

CAIRO["title"] = "cAIro: conversational assessment of code understanding"
CAIRO["one"] = ("A student writes code; the agent then questions them about it, asks a follow-up only after a "
                "wrong, partial or vague answer, and writes a conceptual feedback report. Student, instructor and "
                "researcher dashboards; the January 2027 pilot uses C and C++ programs.")
CAIRO["glance"] = [(k, v.replace("Deployed live for a January 2027 student pilot",
                                 "Deployed live on DigitalOcean and ready for its January 2027 pilot"))
                   for k, v in CAIRO["glance"]]
CAIRO["shots_intro"] = "Real captures of the deployed application, with made-up input."

_CAIRO_LOOPS = [
    ("cairo_loop_practice", "Practice question with the scratch pad"),
    ("cairo_loop_followup", "An answer, then the follow-up question it triggers"),
    ("cairo_loop_report", "The student feedback report"),
    ("cairo_loop_instructor", "The instructor dashboard"),
    ("cairo_loop_researcher", "The researcher dashboard"),
]
_ASSETS = Path(__file__).resolve().parent.parent / "assets" / "cairo"
_have = [(n, c) for n, c in _CAIRO_LOOPS if (_ASSETS / f"{n}.mp4").exists()]
if _have:
    CAIRO["demo"] = [dict(kind="loop", src=f"assets/cairo/{n}.mp4", poster=f"assets/cairo/{n}_poster.jpg", caption=c)
                     for n, c in _have]
    CAIRO["demo_intro"] = "Short muted loops of the deployed system, recorded with made-up input."
    CAIRO_CARD.update(loop=f"assets/cairo/{_have[0][0]}.mp4", poster=f"assets/cairo/{_have[0][0]}_poster.jpg",
                      alt=_have[0][1])
CAIRO_CARD.update(title=CAIRO["title"], summary=CAIRO["one"], acts=[("demo", "Demo", "projects/cairo.html#demo")])
for _c, _p in ((CC_CARD, CC), (FC_CARD, FC), (CAIRO_CARD, CAIRO)):
    _c["features"] = _p["features"]


# Drawn figures (build/diagrams.py): architecture from each repository README, chart from the page's own numbers.
from diagrams import fig, ANOMALY_ARCH, ANOMALY_THRESHOLDS, SIXG_ARCH  # noqa: E402
ANOM["figs_extra"] = (fig(ANOMALY_ARCH, "Architecture, from the repository: Kafka to Spark Structured Streaming, a "
                          "DuckDB and dbt feature store, the LSTM autoencoder in MLflow and FastAPI serving the saved "
                          "model (dashed: no live stream-to-prediction loop), with Airflow scheduling retraining and Evidently drift checks.")
                      + fig(ANOMALY_THRESHOLDS, "Test split: the fixed 95th-percentile rule against a threshold "
                            "tuned for F1 on validation. Tuning raised recall but lost precision and F1."))
SIXG["figs_extra"] = fig(SIXG_ARCH, "Pipeline: LoRA adapters train 125K parameters (4.82%) of the Large Wireless "
                         "Model; the tuned model is exported to ONNX and quantized to INT8.")
