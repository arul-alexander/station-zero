# Station Zero

Adaptive Class 12 Physics revision app (CBSE 2026-27 syllabus). Works offline once opened; installable on Windows (Edge or Chrome) and iPhone (Safari, Add to Home Screen).

- `engine.js`: mastery scoring, spaced repetition, error diagnosis. No dependencies.
- `content/`: question templates (numbers regenerate from a seed) and concept reviews.
- `app.js`: screens. Progress is stored on the device, with export and import backups.
- `tests/`: `node tests/engine.test.js "$PWD/engine.js"` and `node tests/content.test.js "$PWD"`.
