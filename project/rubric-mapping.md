# Rubric coverage matrix

Official weights come from the explainer video (`docs/source/explainer-video-notes.md`). The video gave no sub-criteria, so each criterion's breakdown below is our interpretation, based on the assignment PDF. Replace it if a written rubric arrives.

| # | Criterion | Weight | What earns it (our interpretation) | Implementation | Evidence | Status | Gap |
|---|---|---|---|---|---|---|---|
| R1 | Working agent | **25** | Grader can open the web-call link and finish a full call. It verifies, explains, offers, then rebooks or refunds, and says the new flight, time and seat or the refund amount and number. | Bolna agent + system prompt | Web-call link tested in a private window; Call History; 60-s recording | ⬜ | agent not built |
| R2 | Tool calls | **20** | All 4 tools in the right order with the right args (normalised PNR, correct option_id). Only options with seats get offered. Never rebook and refund together. No tool calls after transfer. 409 gets handled. | 4 tool JSONs + prompt | Call History tool logs per test | ⬜ | |
| R3 | Conversation & edge cases | **15** | Natural and short, one question at a time. Clear-yes consent. Handles vague answers, changes of mind, "wants both", wrong name / unknown PNR, a human request and tool errors. | system prompt | tests 2–14 transcripts | ⬜ | |
| R4 | Latency | **10** | Fast turn-taking. We report median and worst response latency. | LLM/STT/TTS choice, short prompt, pre_call_message filler | Call History latency, `tests/test-results.csv` | ⬜ | settings not chosen |
| R5 | Pitch | **20** | 10 slides in the set order, aimed at a head of customer support, sourced numbers, cost per call vs human, monthly saving, payback | `pitch-deck/` | deck file + link | ⬜ | |
| R6 | Proof, risks & pilot | **10** | Slide 7: 10+ test calls, pass/fail, median and worst latency. Slide 9: top 3 risks plus guardrails. Slide 10: a 4-week pilot, a metric, a go/no-go rule and an ask. | test log + deck slides 7, 9, 10 | `tests/test-results.csv` | ⬜ | |
| | **Total** | **100** | | | | | |

## Submission gates (no points, but losing them could cost every point)
| Gate | Status |
|---|---|
| Google Sheet row: name, section, roll no., use case, Agent ID, Bolna API key (30-day), web-call link, deck link, GitHub/Drive link | ⬜ |
| Pitch deck submitted to Shaurya | ⬜ |
| GitHub/Drive folder: prompt, tool JSON, test log (no secrets) | ⬜ |
| Every link tested in a private window | ⬜ |

## Priority by weight
1. **Working agent + tool calls (45 pts)**: build first, test the happy path + refund + full-option live.
2. **Pitch + proof (30 pts)**: deck needs real test evidence, so testing must happen before slide 7.
3. **Conversation/edge cases (15)**: mostly prompt quality; text-test in Bolna Chat (free) before web calls.
4. **Latency (10)**: pick fast STT/LLM/TTS, keep the prompt tight, measure from Call History.
