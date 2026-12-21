# Board Ready 12

A revision site for CBSE Class 12 (boards 2027): Physics (042), Chemistry (043), Mathematics (041) and Computer Science (083), 2026-27 syllabus. It is a static site with no build step for the pages. After the first visit it works offline, and it can be installed on Windows (Edge or Chrome) and iPhone (Safari, Add to Home Screen).

Made by a family for one student. Not affiliated with or endorsed by CBSE or NCERT. Past paper questions are credited to CBSE, reworded for the screen, and corrected where the printed question or key was wrong; those carry a "Corrected" tag.

## How a day works

`app.js` opens on Today: a warm-up of five questions, a main session, and one written answer marked against value points. Any practice counts towards the plan, so a full past paper completes it. Everything on the plan is worked out from the answer log, so every device agrees.

The week plan (`#/weeks`) spreads the chapters not yet covered over the weeks up to a finish date, with fewer on light days, and then sets full papers up to each exam. The list of a week depends only on answers given before its Monday, so it holds still while the week runs. Defaults are in `PLAN0` in `app.js`; the student or a guardian can change them on the page. The main session on Today draws on the chapter of the week.

## Files

- `index.html`, `style.css`: page shell and design (light and dark themes, phone to desktop, print).
- `app.js`: every screen, the session player and exam mode.
- `engine.js`: mastery, spaced repetition and mistake naming. No dependencies.
- `mathtex.js`: typesets formulas with KaTeX and gives each one a spoken form for screen readers.
- `sync.js`: optional Google sign-in and sync to one private Firestore document. The web config in it is a public identifier, not a secret. Access is enforced by the database rules.
- `tutor.js`: optional AI tutor. It explains and never marks. Its key is not in this repository or in backup files.
- `sw.js`: offline copy. Raise `VERSION` with every release. Reference sheets live in their own cache (`SHEETS`), so a release does not make a device download them again.
- `content/`: questions, reviews, figures and past papers. Numbers in most questions change with a seed.
  - `board.js`: board relevance per topic, exam focus per chapter, and the list of topics outside the 2026-27 syllabus (`isOff`).
  - `pyq.js`: past papers, built by `python3 tools/pyq_build.py` from `tools/pyq/*.json`. Corrected questions are listed in `tools/pyq_fixed.json`.
  - `cs-*.js`: first built by `python3 tools/cs_build.py`, which runs every program and query to get the answers. `cs-u23.js` and `cs-reviews.js` have been edited by hand since, so do not build over them.
  - `math-*.js`: built from `tools/mathgen` and checked with SymPy.
- `ref/`: two-page reference sheet per chapter.
- `vendor/`: KaTeX, the Firebase browser bundles and the two fonts, each with its licence.

Chapter numbers: Physics 1 to 14, Computer Science 101 to 113, Chemistry 201 to 210, Maths 301 to 313.

## Saved progress

Progress is kept in the browser under `stationzero.v1` and, when signed in, in the student's own document. A release must never rename that key, drop a field or rewrite old answers. `tests/e2e.test.js` opens every screen with an old history and checks that nothing changed.

## Tests

    node tests/engine.test.js "$PWD/engine.js"
    node tests/content.test.js "$PWD"
    node tests/answers.test.js "$PWD"
    node tests/sync.test.js
    PLAYWRIGHT=/path/to/node_modules/playwright node tests/e2e.test.js [block names]

The first four need only Node. The last one drives the site in Chromium as a student would, on a desktop and a phone, including offline.
