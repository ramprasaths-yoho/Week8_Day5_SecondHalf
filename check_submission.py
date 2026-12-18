"""
check_submission.py  -  Checks you have everything the assignment asks for.
Run:  python check_submission.py
(Put your deck, backup video and any real files in this folder first.)
"""
import os

REQUIRED = {
    "Deck (pptx or pdf)": ["pptx", "pdf"],
    "Backup demo video": ["mp4", "mov", "mkv"],
}
FILES = [
    "task1_demo_presentation/qa_answers.md",
    "task2_portfolio_retrospective/retrospective.md",
    "bonus_linkedin_post/linkedin_post.md",
]

print("Checking submission...\n")
for path in FILES:
    status = "OK     " if os.path.exists(path) else "MISSING"
    print(f"[{status}] {path}")

all_files = []
for root, _, files in os.walk("."):
    all_files += [f.lower() for f in files]

for label, exts in REQUIRED.items():
    found = any(f.endswith(tuple("." + e for e in exts)) for f in all_files)
    print(f"[{'OK     ' if found else 'MISSING'}] {label}")

print("\nAlso remember: repo link, portfolio link, trainer feedback in retrospective.md")
