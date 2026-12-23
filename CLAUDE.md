# IndiGo Flight Rebooking Voice Agent — Mesa School Final Build

Case study. Mock API, mock data. Not affiliated with or endorsed by IndiGo.

## What we are building
An outbound Bolna voice agent that calls a passenger whose flight was cancelled, verifies PNR + last name, explains the cancellation, offers up to 3 alternatives with free seats, and either rebooks (after a clear yes) or refunds (only after all options are declined and a clear yes). Transfers to a human on request or after two failed verifications.

## Sources of truth
1. `docs/source/voice-ai-mesa-final-assignment-IndiGo-flight-rebooking.pdf`
2. Official rubric + video assessment doc (pending from the owner) → `project/rubric-mapping.md`
3. `project/requirements.md`

## Deadline
Submission sheet closes at the end of the 23 December 2026 session. Testing session at 11:20.

## Team and file ownership
| Specialist (`.claude/agents/`) | Owns |
|---|---|
| architect | `CLAUDE.md`, `project/*`, `README.md`, final approval |
| conversation-designer | `bolna/system-prompt.md`, `bolna/conversation-flow.md`, `tests/passenger-scripts.md` |
| backend-engineer | `bolna/tool-configs/`, `scripts/`, `project/api-reference.md`, `tests/api-results/` |
| bolna-engineer | `bolna/setup-guide.md`, `bolna/agent-settings.md`, `bolna/troubleshooting.md` |
| qa-business | `tests/test-plan.md`, `tests/test-results.csv`, `tests/conversation-transcripts/`, `business/`, `pitch-deck/`, `submission/` |

Only the owner edits a file. Others propose changes through the architect.

## Rules for every specialist
- No fabricated deployments, tests, API responses, recordings or research. Evidence or it did not happen.
- Secrets live in `.env` only. Committed files use placeholders (`${MESA_API_TOKEN}`, `${BOLNA_API_KEY}`). Never print a full secret.
- Live Bolna calls use limited credits: plan them in `tests/test-plan.md` and get the owner's approval first.
- POST rebook/refund change state on the shared mock: run them only with approval and log them.
- Explain things to the owner in plain language with exact click/paste steps. One phase at a time.

## Phases
1 Document analysis · 2 Rubric analysis · 3 Team + architecture · 4 API config · 5 Prompt · 6 Bolna build · 7 Testing · 8 Business case · 9 Pitch deck · 10 Submission
Status lives in `project/tracker.md`.
