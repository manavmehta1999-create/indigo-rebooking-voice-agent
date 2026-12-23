# Master project tracker

Status: ⬜ not started · 🟡 in progress · ✅ done (with evidence) · ⛔ blocked
Last updated: 23 Dec 2026 ~10:55, Phases 4–5 built; Phase 6 (Bolna) next.

| # | Phase / task | Owner | Status | Evidence / note |
|---|---|---|---|---|
| 1.1 | Find and read assignment PDF (28 slides) | architect | ✅ | `docs/source/…pdf`, `project/requirements.md` |
| 1.2 | Mock API reachable (pack released) | backend | ✅ | GET /airline/bookings SB7K2P/Sharma → HTTP 200, ~0.2 s, 23 Dec 10:3x |
| 2.1 | Official scoring rubric | architect | ✅ | from explainer video: `docs/source/explainer-video-notes.md` |
| 2.2 | Written rubric / video-assessment Google Doc (if any) | owner | 🟡 | ask owner whether one exists beyond the video |
| 2.3 | Rubric coverage matrix | architect | ✅ | `project/rubric-mapping.md` |
| 3.1 | Five specialist agent definitions | architect | ✅ | `.claude/agents/*.md` |
| 3.2 | Architecture | architect | 🟡 | `project/architecture.md` (proposal, needs owner OK) |
| 4.1 | Four tool JSONs (placeholder token) | backend | ✅ | `bolna/tool-configs/` (valid JSON, matches slides 15–18); paste-ready copies git-ignored |
| 4.2 | API checks: all GET cases + error codes | backend | ✅ | `tests/api-results/2026-12-23-readonly.md`: 16 checks, all match the PDF; 0.16–0.54 s |
| 4.3 | POST rebook/refund checks (approval needed) | backend | ⬜ | changes shared mock state |
| 5.1 | System prompt v1 | conversation | ✅ | `bolna/system-prompt.md` (not yet tested in Bolna) |
| 5.2 | Prompt dry-run against 14 scenarios (text) | conversation + qa | ⬜ | |
| 6.1 | Create Bolna agent, LLM/STT/TTS | owner + bolna | 🟡 | Agent 'IndiGo Rebooking - Manav' created + prompt saved (~2,046 tokens, screenshot 11:22). Agent ID 55246be6-8c36-41c5-9f65-0f759b9460ca. LLM/STT/TTS pending |
| 6.2 | Add 4 tools + Transfer Call | owner + bolna | ✅ | 5 active tools incl. Transfer Call (screenshot 11:40), agent saved. Lang English, LLM openai gpt-4.1-mini, STT deepgram nova-3, TTS ElevenLabs Turbo v2.5 Tripti |
| 6.3 | Chat test (free) | owner + bolna | ⬜ | |
| 6.4 | Web call test (credit) | owner + bolna | ⬜ | approval per call |
| 6.5 | Agent ID + 30-day API key | owner | ⬜ | goes in submission sheet only |
| 7.1 | Credit-usage plan | qa | ✅ | `tests/test-plan.md` |
| 7.2 | Run 14 scenarios, log results | qa | ⬜ | `tests/test-results.csv` |
| 7.3 | Median + worst latency | qa | ⬜ | from Call History |
| 8.1 | Research: cancellations, pax/flight, call cost, DGCA CAR | qa | ⬜ | sourced |
| 8.2 | ROI model with editable assumptions | qa | ⬜ | `business/roi-calculator.md` |
| 9.1 | 10-slide pitch deck (.pptx) | qa | ⬜ | `pitch-deck/` |
| 9.2 | Speaker notes, demo script, 60-s recording script | qa | ⬜ | |
| 9.3 | 60-second call recording | owner | ⬜ | |
| 10.1 | GitHub/Drive folder: prompt, tool JSON, test log | owner + architect | ⬜ | no secrets |
| 10.2 | Submission sheet row | owner | ⬜ | test links in private window |
| 10.3 | After grading: delete Bolna API key | owner | ⬜ | reminder |
| opt | Telegram status bot | — | ⬜ | only after the agent works; recommend skip given same-day deadline |

## Update 23 Dec ~12:37
- Prompt v3 live; 11/14 scenarios PASS with Call History evidence (tests/test-results.csv); voice: refund PASS, human handoff PASS.
- Business model: business/roi.py + business/research-sources.md (sourced/estimate tagged).
- Pitch deck 10 slides: https://claude.ai/artifact/8Uk5ewJsqjCVEwc2ksmZXq
- Drive submission folder (view by link): https://drive.google.com/drive/folders/1J6lcJp0tOJ6lrDwQKfwKhVYVVQzAXUfv
- Owner-only steps: submission/final-checklist.md
