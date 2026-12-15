# Station Zero

Adaptive Class 12 Physics revision app (CBSE 2026-27 syllabus). Works offline once opened; installable on Windows (Edge or Chrome) and iPhone (Safari, Add to Home Screen).

- `engine.js`: mastery scoring, spaced repetition, error diagnosis. No dependencies.
- `content/`: question templates (numbers regenerate from a seed) and concept reviews.
- `app.js`: screens. Progress is stored on the device, with export and import backups.
- `tests/`: `node tests/engine.test.js "$PWD/engine.js"` and `node tests/content.test.js "$PWD"`.

## Sync and reference sheets

- `sync.js` saves progress to the signed-in student's private Firestore document (Google sign-in). Database rules allow one approved account only. The Firebase web config in that file is a public identifier, not a secret.
- `vendor/` holds the Firebase app and auth browser bundles (v13.5.1) so sign-in works from the offline cache.
- `ref/` holds the two-page cheat sheet for each chapter, shown under Reference.
- Tests: `node tests/engine.test.js "$PWD/engine.js"`, `node tests/content.test.js "$PWD"`, `node tests/sync.test.js`.
- `tutor.js` is the optional AI tutor (explains mistakes, answers doubts, never marks). It calls the Claude API directly from the browser with a key the account owner pastes into Settings. The key lives in that browser's localStorage only and is never in this repo, the backup file or the cloud sync.

## Subjects
- Physics: chapters 1 to 14. Chemistry: chapters 201 to 210. Computer Science (CBSE 083): chapters 101 to 113. Subjects are switched from the header.
- Chemistry content is hand written in `content/chem-1.js` (physical), `chem-2.js` (inorganic) and `chem-3.js` (organic and biomolecules). Each topic carries its review note. Board ratings and exam focus are in `content/board.js`, assertion and reason questions in `content/ar.js`.
- Computer Science content is authored in `tools/cs_*.py` and built with `python3 tools/cs_build.py`. The build runs every program in Python 3 and every query in SQLite to produce the answers, then writes `content/cs-u1.js`, `content/cs-u23.js` and `content/cs-reviews.js`. Nothing runs code on the device.
- Board focus: `content/board.js` holds a High, Medium or Low board relevance rating for every topic (estimates) and the exam focus guidance per chapter. The Board mock section draws ten questions per chapter weighted to those ratings.
