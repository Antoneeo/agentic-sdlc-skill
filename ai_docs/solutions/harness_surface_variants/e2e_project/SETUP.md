# F-112 E2E test project

Copied to a temp directory per run; then `node <repo>/scripts/init.js` there creates
`ai_docs/`, and `vision/project_vision.md` below replaces the stub. Synthetic chat app:
`templates/chat.html` + `static/chat.js` (a page shown by role, Room context and
width), `app/recipients.py` (`visible_name` has three callers: `app/notify.py`,
`app/export.py`, `tests/test_recipients.py`).
