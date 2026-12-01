import os

os.makedirs("/output", exist_ok=True)

entry = "v2.1 — Patch: stopped promising to start on Monday. Known issue: Monday still crashes on contact with the snooze button."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
