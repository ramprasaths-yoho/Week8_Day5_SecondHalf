# 10-Minute Capstone Presentation (slide-by-slide)

Use this to build your deck in PowerPoint / Google Slides. Fill the [brackets] with YOUR project details.

| # | Slide | Time | What to put on it | What to say |
|---|-------|------|-------------------|-------------|
| 1 | Title | 0:20 | Project name, your name, date | One-line summary of what the agent does |
| 2 | Problem | 1:00 | Who has the problem, why it is slow/costly today | "[Users] spend [X] doing [task] by hand." |
| 3 | Architecture diagram | 1:30 | Boxes: User -> FastAPI -> Agent loop -> Tools -> Database; Guardrails + Approval box | Walk left to right, one sentence per box |
| 4 | Live demo | 3:00 | Screenshot of goal, steps, approval, result | Goal -> reasoning steps -> approval -> result (see demo_runner.py) |
| 5 | Safety design | 1:30 | Risk levels, approval workflow, input checks, audit trail | Read tools auto-run; write/send need a human |
| 6 | Evaluation results | 1:00 | Small table: tests passed, success rate, any score you measured | Give real numbers from your runs |
| 7 | Cost | 0:30 | Cost per run (use cost_calculator.py) | "About [X] cents per run" |
| 8 | Limitations + next steps | 0:50 | 3 limits, 3 next steps | Be honest, it builds trust |
| 9 | Thank you / Q&A | 0:20 | Repo link, contact | Invite questions |

Total = 10 minutes.

## Architecture diagram (draw this)
```
User --> FastAPI --> Agent loop --> Tool executor --> Tools (search, CRM, email)
                         |               |
                         |          Risk check --> Pending approval --> Human
                         v
                    Database (agent_steps audit trail, pending_actions)
```

## Tips
- Max 5 lines of text per slide. Pictures/diagrams beat paragraphs.
- Keep the live demo to ONE happy path (approved). Mention the rejected path in one sentence.
- Start the backup video before you present, in case the internet fails.
