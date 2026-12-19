# Design notes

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
