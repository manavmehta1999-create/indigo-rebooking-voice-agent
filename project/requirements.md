# Requirements (extracted from the assignment PDF, 28 slides)

Source: `docs/source/voice-ai-mesa-final-assignment-IndiGo-flight-rebooking.pdf`. Slide numbers in brackets.

## Functional — conversation
| ID | Requirement | Slide |
|---|---|---|
| F1 | Say who you are and why you call | 3, 22 |
| F2 | Ask PNR + last name; call get_booking first; share nothing before success | 3, 6, 7 |
| F3 | 404 on verify → ask to spell PNR and last name again; 2 fails → Transfer Call | 4, 21 |
| F4 | Explain the cancellation (flight, route, date, reason) after verify | 4 |
| F5 | Call get_alternative_flights only after get_booking shows `status: cancelled` | 6, 9 |
| F6 | Offer up to 3 options, only seats_left > 0 (API `message` already skips full ones) | 3, 9, 10 |
| F7 | Rebook only after one specific option + clear "yes"; then read back flight, date, time, seat | 3, 11 |
| F8 | 409 on rebook → say it is full, offer options in `available`; no rebook without a new yes | 4, 12, 20 |
| F9 | Refund only after all options declined + clear yes; read amount, refund number, timeline | 3, 13, 14 |
| F10 | Never call rebook_flight and refund_booking on the same call | 3, 6, 13 |
| F11 | Passenger insists on a human → Transfer Call, no more tool calls | 4, 6, 21 |
| F12 | Read PNRs and refund numbers slowly, character by character; times as "6:10 AM" | 3, 22 |
| F13 | Never invent flights, amounts, refund IDs | 3, 21 |
| F14 | Tool failure (401/503) → say failure line, offer a human, invent nothing | 21 |
| F15 | Slow tool → say pre-call line; if no answer, apologise and offer a human | 21 |
| F16 | Normalise spoken PNR ("S B 7 K 2 P" → SB7K2P) | 15, 20 |
| F17 | Vague answer ("maybe the morning one") → name the option, ask for a clear yes | 21 |
| F18 | Change of mind → confirm the new option, rebook only that one | 21 |
| F19 | Close: read back the outcome, ask if anything else, end the call | 22 |

Done when: passenger hears the new flight, time and seat — or the refund amount and refund number (slide 3).

## Functional — tools
| Tool | Method + path | Params | Slide |
|---|---|---|---|
| get_booking | GET /v1/airline/bookings | pnr, last_name | 7, 8, 15 |
| get_alternative_flights | GET /v1/airline/alternatives | pnr | 9, 10, 16 |
| rebook_flight | POST /v1/airline/rebook | pnr, option_id | 11, 12, 17 |
| refund_booking | POST /v1/airline/refund | pnr | 13, 14, 18 |
| Transfer Call | Bolna built-in | — | 6, 23 |

Base URL `https://api-production-ace1b4c4.up.railway.app/v1`. Header `Authorization: Bearer <token>`. GET = query params, POST = JSON body. Every response has a `message` the agent can say. Errors: `{"error","message"}`. Tool JSON uses `"key": "custom_task"` — do not change it (slide 23).

## Error codes (slide 5)
401 no/wrong key · 404 no match or unknown option · 409 option full · 422 missing field (`field` names it) · 503 PACK_NOT_RELEASED. No magic slow or error record.

## Seed data (slide 19)
| PNR · last name | Cancelled flight | Options (seats) | Case |
|---|---|---|---|
| SB7K2P · Sharma | Neha Sharma · 6E 451 DEL→BLR · 24 Dec 18:40 · ₹6,450 | OPT-1 6E 453 25 Dec 06:10 (4) → 14C · OPT-2 6E 457 25 Dec 13:20 (9) → 22A · OPT-3 6E 455 26 Dec 07:15 (12) → 8D | Happy path |
| SB8M4Q · Gupta | Vivek Gupta · 6E 221 BOM→HYD · 24 Dec 09:15 · ₹5,200 | OPT-1 6E 223 25 Dec 07:00 (0) → 409 · OPT-2 6E 225 25 Dec 15:30 (6) → 17F | Full option |
| SB3D6W · Das | Partha Das · 6E 610 CCU→DEL · 24 Dec 07:30 · ₹8,120 | OPT-1 6E 612 25 Dec 07:30 (5) · OPT-2 6E 614 25 Dec 17:45 (8) | Refund RF-9698 |
| SB7K2P · Kumar | wrong last name | 404 | Verify fails |

Refund IDs fixed per PNR: SB7K2P → RF-9786 (₹6,450) · SB8M4Q → RF-9624 (₹5,200) · SB3D6W → RF-9698 (₹8,120).

## Submission (slides 24, 25, 27, 28)
- Live agent link the grader can call (web call or test phone)
- Pitch deck, 10–12 slides, view access for grader; every estimate sourced or labelled "estimate"
- 60-second recording of one full call (slide 26 #4)
- Bolna API key with 30-day expiry + Agent ID in the submission sheet only
- GitHub or Drive folder: system prompt, tool JSON, test log
- One row per student; late edits not graded; test every link in a private window
- After grading: delete the API key

## Pitch deck order (slide 26)
1 Title · 2 Problem · 3 Why voice AI, why now · 4 Live demo · 5 Call flow (happy + 3 edge cases, one diagram) · 6 Under the hood · 7 Proof (10+ test calls, pass/fail, latency median + worst) · 8 Business case · 9 Risks and guardrails (top 3) · 10 Pilot and ask (4 weeks, metric, go/no-go, ask)

Research asks (slide 2): cancellations per month · passengers per flight · cost of one human call · what DGCA rules say a passenger can get after a cancellation.

## Added by the explainer video
- Official scoring /100: Working agent 25 · Tool calls 20 · Conversation & edge cases 15 · Latency 10 · Pitch 20 · Proof, risks & pilot 10. Counts toward MRS.
- No phone number needed: grader and we test with Bolna's **web test call**.
- Some test records fail on purpose (not found, not eligible): handle it and offer a human handoff.
- The call flow may be changed if it still solves the use case and uses the tools.
- Mock data only; never use real customer details.
- Submit (1) API key + agent details in the shared Google Sheet; (2) the final pitch deck to Shaurya. Deadline as announced in class.
- The class bearer token is meant to sit inside the Bolna tool JSON ("API key already filled in").

## Non-functional
- Natural, calm voice; short sentences; one question at a time
- Latency recorded per call (median + worst for slide 7)
- No secrets in repo, deck or screenshots
- Never represented as a real IndiGo system
