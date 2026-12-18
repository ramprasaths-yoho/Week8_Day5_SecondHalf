"""
generate_portfolio_readme.py  -  Builds your GitHub profile README from a simple list.

How to use:
1. Edit the PROJECTS list below (week, name, description, repo link).
2. Run:  python generate_portfolio_readme.py
3. Copy the new README.md into a repo named exactly like your username:
   github.com/ramprasaths-yoho/ramprasaths-yoho   (file: README.md)
   GitHub shows it on your profile page automatically.
"""

NAME = "Ramprasath S"
USERNAME = "ramprasaths-yoho"
TAGLINE = "AI engineering trainee building LLM apps, RAG systems and AI agents."
SKILLS = "Python, FastAPI, PostgreSQL, scikit-learn, Transformers, pgvector, Qdrant, RAG, AI Agents, Git"
LINKEDIN = "https://www.linkedin.com/in/your-name"   # EDIT

# (week, project name, one-line description, repo link)  -- EDIT ALL
PROJECTS = [
    (1, "Project name", "One-line description", f"https://github.com/{USERNAME}/repo-1"),
    (2, "Project name", "One-line description", f"https://github.com/{USERNAME}/repo-2"),
    (3, "Support Ticket Classifier", "TF-IDF baseline vs DistilBERT, FastAPI", f"https://github.com/{USERNAME}/repo-3"),
    (4, "Project name", "One-line description", f"https://github.com/{USERNAME}/repo-4"),
    (5, "AI Chat Application", "Streaming FastAPI backend, auth, rate limiting", f"https://github.com/{USERNAME}/repo-5"),
    (6, "Semantic Document Search", "Embeddings, vector DB, search API", f"https://github.com/{USERNAME}/repo-6"),
    (7, "RAG Policy Q&A Assistant", "Reranking, citations, faithfulness evaluation", f"https://github.com/{USERNAME}/repo-7"),
    (8, "Agent Capstone", "Guardrails, human approval, audit trail", f"https://github.com/{USERNAME}/repo-8"),
]

lines = []
lines.append(f"# Hi, I'm {NAME} 👋\n")
lines.append(f"{TAGLINE}\n")
lines.append("## 🛠 Skills")
lines.append(SKILLS + "\n")
lines.append("## 📁 My 8 Weekly Projects\n")
lines.append("| Week | Project | What it does |")
lines.append("|------|---------|--------------|")
for week, name, desc, link in PROJECTS:
    lines.append(f"| {week} | [{name}]({link}) | {desc} |")
lines.append("\n## 📫 Contact")
lines.append(f"[LinkedIn]({LINKEDIN})")

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")

print("README.md created with", len(PROJECTS), "projects.")
