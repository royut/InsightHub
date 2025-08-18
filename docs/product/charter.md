# Project Charter

## Goals
1. Deliver a web-based hub that visualises productive vs. wasteful time.
2. Enable habit creation & streak tracking from the same dashboard.
3. Ship an MVP in 2 weeks on a free cloud tier (Render or Fly.io).

## Non-Goals
- No ML-driven classification yet—rule-based only.
- No mobile or desktop clients.
- No Celery/RQ or Docker in v1.

## Timeline
| Week | Milestone |
|------|-----------|
| 1    | Repo scaffold • OAuth ingest • Rule-based classification |
| 2    | Habit CRUD • Dashboard UI • Tests • CI/CD               |
| 3*   | *Optional*—task queue + Docker                          |

## Resources
Solo developer (you) • Render/Fly free tier • GitHub & Google OAuth • Mailtrap SMTP.
