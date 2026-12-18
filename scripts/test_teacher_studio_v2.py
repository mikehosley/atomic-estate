#!/usr/bin/env python3
"""Static smoke checks for the Teacher Studio v2 standalone prototype."""
from pathlib import Path
import re
p = Path(__file__).resolve().parents[1] / "product/teacher-experience/teacher-studio-v2/index.html"
s = p.read_text(encoding="utf-8")
checks = {
    "responsive viewport": 'name="viewport"' in s,
    "two lesson entry routes": 'Use source material' in s and 'Start with a learning goal' in s,
    "editable lesson goal": 'id="goal-text"' in s and 'id="preview-goal"' in s,
    "content substitution controls": 'id="example-choice"' in s and 'id="activity-choice"' in s,
    "save and reopen": "function saveLesson()" in s and "function openLesson(id)" in s,
    "local persistence disclosed": "localStorage" in s and "saved lessons are stored in this browser" in s,
    "OCR limitation disclosed": "OCR/file extraction is not connected" in s,
    "student-data limitation disclosed": "Do not use this prototype for student personal data" in s,
    "no external script dependency": not re.search(r'<script[^>]+src=', s, re.I),
}
for name, ok in checks.items():
    print(("PASS" if ok else "FAIL") + "  " + name)
if not all(checks.values()):
    raise SystemExit(1)
print(f"PASS  {len(checks)} static checks")
