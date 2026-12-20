# Portfolio design notes (December 20, 2026)

## What hiring readers look for

Sources checked December 20, 2026. Each page was opened and read (one through a summarising fetch tool, noted where so). None is a peer-reviewed study or a survey with a stated method: they are practitioner and vendor guidance, so they show what reviewers say they do, not measured outcomes. Several are published by training or recruiting firms with something to sell. Where a source gave statistics I could not verify, I did not carry them over.

1. **How to Hire Software Developers: A Hiring Manager's Playbook for 2026.** HackerRank (organisation). Published May 8, 2026. https://www.hackerrank.com/writing/hire-software-developers. Checked December 20, 2026.
   - First-pass review looks for "evidence of impact, not just activity" ("Reduced API latency by 40%" over "Worked on API performance") and for side projects, open source and published work.
   - Strong resume signals listed: impact metrics, scope growth, side projects. Weak: logo prestige, long bullet lists.
   - GitHub reviewers look for consistent history, issues opened, and code reviews on others' pull requests. Vendor page for an assessment product.

2. **The Exact ML Project I'd Build to Get Hired in 2026.** Egor Howell (Lead Machine Learning Engineer, per the page's author data), Towards Data Science. Published June 9, 2026. https://towardsdatascience.com/the-exact-ml-project-that-gets-you-hired-full-breakdown/. Checked December 20, 2026.
   - From reviewing "over 100 applications and portfolios": house-price and Titanic projects read as "next". A hiring project is personal, novel, relevant to the target role, and live.
   - Notebooks are not enough: break them into typed, documented Python files, add a README, unit tests and a Makefile, deploy a demo (Streamlit), and run the repo on a schedule with GitHub Actions. The author also sells coaching.

3. **Portfolio Projects That Get You a Forward Deployed Engineer Interview.** Miles K. (self-described hiring engineer for customer-facing AI work), Medium. Published December 8, 2026. https://medium.com/@milesk_33/portfolio-projects-that-get-you-a-forward-deployed-engineer-interview-e96d5d18e06e. Checked December 20, 2026.
   - Four signals: messy real data, runs somewhere other than the candidate's laptop, reports numbers on how well it works, explains decisions and trade-offs. "One deployed project with an honest write-up does more ... than eight polished demos."
   - Reviewers "spend only a few minutes" and rarely clone a repo: write each README as a short case study (problem, constraints, decisions, eval results, what broke, what next), add a two-minute demo video at the top, pin one or two projects. Claims need numbers ("71% to 89% on 50 test questions"). The post promotes a paid course.

4. **What Hiring Managers Look for on GitHub: Land Your 2026 Job.** The Underdog.io Team (hiring marketplace). Published June 19, 2026. https://underdog.io/blog/what-hiring-managers-look-for-on-github. Checked December 20, 2026. Read through a summarising fetch tool.
   - The README is the front door: problem, why, setup without guesswork, brief architecture, screenshots or a GIF. A live demo is "one of the highest-value additions you can make."
   - A modest test suite plus a simple GitHub Actions workflow signals professional habits. Aim for a reviewer to know "within half a minute" what you build, the stack, and which repo to open. "Four polished projects beat six random ones."

5. **Software Engineer Portfolio That Proves You Can Ship.** The Underdog.io Team. Published November 2, 2026. https://underdog.io/blog/software-engineer-portfolio. Checked December 20, 2026. Read through a summarising fetch tool.
   - Each featured project: a public URL or one scripted launch path, the exact test command in the README, and a passing CI check.
   - Add a short production note per project (reliability, security, observability, cost, latency) with measured results and the workload behind them, such as p95 latency. Feature two or three finished systems; tie every skill to a project you can link rather than listing bare keywords.

6. **How to Build a Software Engineering Portfolio.** Intuit Blog team, Intuit. Page dated December 14, 2026 (labelled "Updated"; first publication date not shown). https://www.intuit.com/blog/global-stories/software-engineer-portfolio/. Checked December 20, 2026. Read through a summarising fetch tool.
   - Feature 3 to 5 projects, each with title, short description, technologies, and a code or live-demo link; show range (front end, back end, full stack); write case-study style (problem, approach, tools, result).
   - Group skills into categories (languages, frameworks, databases, tools) so recruiters can scan; link GitHub, LinkedIn and resume; make contact easy. Hiring managers spend "only a few seconds on first impressions".

7. **How Developers Use GitHub to Prove Their Skills (and What Recruiters Should Look For).** Jithin Kumar (Director, Kore BPO, an offshore recruiting firm). Published December 7, 2026. https://korebpo.com/github-developer-portfolio-recruiting/. Checked December 20, 2026.
   - Recruiters read commit quality, not count: reading ten recent commit messages is called the fastest first check. READMEs that explain a design decision or trade-off are a green flag; default template text is a red flag.
   - Pinned repos are the curated part of a profile: a mix of a substantial original project, an open-source contribution and a small focused tool shows intent; six unmodified tutorial forks do not. A thin public profile is "inconclusive", not disqualifying.

8. **How to Build a Full-Stack GitHub Portfolio That Gets You Hired in 2026.** Alson Cedrick, Refonte Learning (training provider). Published July 15, 2026. https://www.refontelearning.com/blog/full-stack-github-portfolio-that-gets-you-hired-2026. Checked December 20, 2026.
   - Weak portfolios fail four ways: derivative projects, one giant commit (no visible process), no deployment proof ("If I cannot click a live app, I have to trust that your local environment actually worked"), and READMEs that list features but not decisions.
   - Lead with the live demo, then the code; offer a test account if auth is needed. README as technical brief: problem, architecture, key flows, schema notes, trade-offs, setup, testing or CI notes, known limitations. Surface one real engineering decision per project.

Considered and left out: a daily.dev recruiter post and a DataExpert guide (both look auto-generated and carry unverifiable statistics), a HackerRank GitHub post (dated May 13, 2022, outside the range), and a design-recruiter article (the page returned HTTP 403 and could not be read). A NACE employer survey page (December 9, 2024) was read but is a student-resume survey, older than the range, so it is not used.

Gaps: I found no 2025-2026 source specific to research software engineers, and none that measured page speed or accessibility as a hiring signal. The bullets below on those two points are design choices, not findings.

## Implications for this site

- **Header with icon links and a Resume button.** Sources 6 and 4 say reviewers decide in seconds and want contact, GitHub, LinkedIn and resume one click away. Keep the icon row (GitHub, LinkedIn, email) and a visible Resume button in the header on every page, each with an accessible label.
- **Grouped Skills & Technologies section.** Source 6 recommends categories (languages, frameworks, databases, tools) for scanning; source 5 says to tie skills to projects. Group by category and link each group's items to the projects that use them; no rating bars.
- **Tech chips per project.** Sources 6 and 5 ask for technologies on each project entry. Keep one fixed chip row per card, the same stack names as the Skills section.
- **Autoplay preview loops.** Sources 3 and 4 favour seeing the system work without setup (a short demo video or GIF at the top). Keep muted, looping, `playsinline` previews on cards, `preload="metadata"`, paused for visitors who ask for reduced motion, with the full demo on the case-study page.
- **"How I build" strip: tested, deployed, measured against people, published.** Sources 2, 4, 5 and 8 name tests, CI, a live deployment and a publicly visible process as what separates real work from tutorial clones; source 3 adds measured results. Put four labelled items near the top, each linking to evidence (a CI run, a live URL, a user-study result, a paper or repository). "Measured against people" is this site's own claim and rests on the project pages being sourced.
- **Production evidence per project.** Source 5 asks for a short production note with measured numbers and the workload; sources 1 and 3 want numbers, not adjectives. Each case study carries one metric on the card and, on the page, the measurement context, what broke, and known limits (sources 3 and 8).
- **Timeline.** Sources 1 and 8 look for scope growth and visible progression. Keep the dated timeline with role and organisation on one line; link entries to the project they produced.
- **Few, finished projects, case-study format.** Sources 3, 4, 5 and 6 agree: two to five projects, pinned or featured, problem, approach, result and role. Keep the existing case-study page structure and resist adding more cards.
- **Fast load and accessibility (design choice, no source).** The reading time described above is seconds, so the first screen must name the person, the focus and the best project without waiting on media. Keep static HTML, no web fonts, lazy media, sufficient contrast in both themes, labelled icon links and a keyboard-reachable Resume button.
- **Honesty cues.** Sources 7 and 8 treat rough edges stated openly (limitations, "what I would change") as a credibility signal, and source 7 notes padded profiles get caught. Keep limitation lines on project pages and do not claim anything the linked evidence does not show.

## Earlier notes: site study (December 19, 2026)

Research done December 19, 2026, before the rework. Each site was opened and read; the patterns below are the ones this site adopts, with where they came from.

## Sites studied

| Site | What it does well | Adopted here |
|---|---|---|
| [jonbarron.info](https://jonbarron.info) | Photo beside a one-paragraph introduction; each project row pairs a muted looping clip with its text; clips are small and load lazily. | Hero with photo and one-line positioning; project rows with media on the left and text on the right; muted, looping, `playsinline` clips. |
| [jonbarron.info/softmaxfix](https://jonbarron.info/softmaxfix/) | A project page with its own header, figures with captions and nothing else. | Project pages built as a header, a short summary and captioned media. |
| [karpathy.ai](https://karpathy.ai) | Name, photo, one line and a row of links; nothing above the fold competes with them. | Link row of Email, LinkedIn and GitHub under the introduction. |
| [sebastianraschka.com](https://sebastianraschka.com) | Theme toggle is an icon with an accessible label, not a word. | Sun and moon SVG toggle with `aria-label` that names the action. |
| [tridao.me](https://tridao.me) | Availability and affiliation stated plainly near the name. | One availability line under the introduction. |
| [brittanychiang.com](https://brittanychiang.com) | Cards with one fixed anatomy: title, role, one-line outcome, stack chips. Experience as a dated list with role and organisation on one line. | Card anatomy title, role, summary, one metric, stack; timeline with title and organisation on one line and the description below. |
| [joshwcomeau.com](https://www.joshwcomeau.com) | Theme is set before first paint, so a dark-mode visitor never sees a white flash. | Inline script in `<head>` that reads the saved theme (in try/catch) or `prefers-color-scheme`. |
| [colah.github.io](https://colah.github.io) | Long-form posts with readable figures at full column width. | Figures at full column width, captioned, click to open full size. |

Also looked at as counter-examples: [leerob.com](https://leerob.com) (over 200 scripts on one page) and [roddwill.github.io](https://roddwill.github.io) (stock carousel hero, CDN stacks, cards with no signal). Gap noted: none of the sites wrote true problem, approach, result and role case studies; this site adds that structure.

## Patterns adopted

1. **Hero:** photo, name, one sentence on what Nabeegh builds, degree line, availability line, three links. No title suffixes in the header.
2. **Cards:** muted loop of the real system (the JurisEngine loop shows an answer, not only the question); fixed anatomy; one metric per card; `preload="metadata"`; clips paused and given controls for visitors who ask for reduced motion.
3. **Case-study pages:** Problem, Approach, Result and My part in one block at the top, then three separately labelled media sections: Demo (video), Screenshots (real captures only), Figures and diagrams (charts, architecture). A page without a demo leads with its figures.
4. **Legibility:** every image is capped at 70% of the viewport height with `object-fit: contain`, and links to the full-size file. Diagrams that were unreadable at page width were replaced (the 3gpp-rag flow is drawn in HTML) or removed.
5. **Speed:** static HTML from a small Python generator (`build/build.py`), one shared stylesheet, one 30-line script, no web fonts, no framework, lazy images.

## Visual system

- Colours: paper `#f4f6f5`, ink `#192026`, muted `#56616b`, rule `#d5dcda`, accent teal `#0d5c6e`; dark theme paper `#11171a`, ink `#e3e8e6`, accent `#70c4d4`. A cool grey-green paper and a teal accent, chosen to avoid the warm cream and terracotta look.
- Type: system serif (Charter, Sitka, Georgia) for headings, system sans for text. Sentence case, no all-caps labels, no eyebrows.
- Layout: left-aligned, 1120 px column; the project rows (media beside text) are the one structural idea; a single column on phones.

## Redesign decisions, December 20, 2026
- Palette and type kept (deep teal on cool grey-green, Charter headings over the system sans): the site already had
  its own look, and the brief asked for structure, not a new skin. Option beaten: a new dark theme in the style of
  the reference site, rejected because it would drop the light/dark pair that already passes contrast checks.
- One memorable element: the experience timeline drawn on a month grid with parallel tracks, so the September 2026
  overlap of cAIro, AI-M, ISTEP, ContentCollab and FitnessCoach is visible at a glance. On phones it becomes dated
  lists, one track after another. Option beaten: a single reversed list (the old layout), which hid the overlap.
- Header: name, section links, GitHub, LinkedIn and email icons (inline SVG with labels), a Resume button, the theme
  toggle. The contact row moved to a slim footer with the same icons.
- Preview loops start only while on screen (IntersectionObserver, preload none, poster frame) and stay still with
  controls under reduced motion, so the home page loads posters, not seven videos.
- Evidence beside the claim: each production card carries a short evidence list with links to the workflow run,
  rollback record, README section or (cAIro, private) the source file. Option beaten: one global "proof" page,
  which separates the number from its source.
- Nothing claims testers or users: no repository records any (EVIDENCE.json, December 20).
