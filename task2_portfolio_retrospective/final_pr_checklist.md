# Final Pull Request Checklist

```bash
git checkout -b feature/capstone-final
git add .
git commit -m "Capstone part 4: final demo docs and README"
git push origin feature/capstone-final
```

Then on GitHub: Compare & pull request.

PR description should include:
- What the capstone does (2 lines)
- How to run it (3 commands)
- How to run tests
- Screenshots or link to the backup video

Checklist:
- [ ] Tests pass
- [ ] No API keys or `.env` committed (check `.gitignore`)
- [ ] README has setup, architecture diagram, safety design, cost per run, limitations
- [ ] Reviewer (trainer or peer) approved
- [ ] Merge the PR, then delete the branch
