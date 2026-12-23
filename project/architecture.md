# Architecture (proposal — awaiting owner approval)

## The pieces
```
Passenger (web call / test phone)
      │ audio
      ▼
┌──────────────────────── Bolna agent ────────────────────────┐
│  STT (speech → text) → LLM + system prompt → TTS (text → voice) │
│                         │                                     │
│                 tool calls (custom_task)    Transfer Call      │
└─────────────────────────┼──────────────────────┼──────────────┘
                          ▼                      ▼
        Mock airline API (Railway, mock data)   Human agent number
        GET  /v1/airline/bookings
        GET  /v1/airline/alternatives
        POST /v1/airline/rebook
        POST /v1/airline/refund
```
No server of our own is needed: Bolna calls the mock API directly using the tool JSONs. Our "code" is the system prompt, the four tool JSONs, test scripts and the evidence.

## Tool sequence (one call)
```
get_booking ──404──► spell again ──404──► Transfer Call
     │200, status=cancelled
     ▼
get_alternative_flights ──► offer ≤3 options with seats
     │
     ├─ passenger picks one + clear yes ─► rebook_flight ──409──► offer `available`
     │                                          │200 ─► read flight, date, time, seat ─► close
     │
     └─ declines all + clear yes to refund ─► refund_booking ─► read amount, RF number, timeline ─► close
Any time: "human please" / 401 / 503 / no answer ─► Transfer Call (no more tools)
```
rebook_flight and refund_booking are mutually exclusive: once one returns 200, the other is never called.

## State machine (enforced in the prompt)
INITIAL_CONTACT → IDENTITY_COLLECTION → IDENTITY_VERIFICATION → BOOKING_CONFIRMED → CANCELLATION_EXPLAINED → ALTERNATIVES_RETRIEVED → OPTION_SELECTED → REBOOK_CONFIRMATION → REBOOKED → CALL_COMPLETED
Branches: ALTERNATIVES_RETRIEVED → ALL_OPTIONS_DECLINED → REFUND_CONFIRMATION → REFUNDED → CALL_COMPLETED.
From any state: HUMAN_TRANSFER, SYSTEM_FAILURE → HUMAN_TRANSFER.

## Proposed Bolna settings (to confirm against what your dashboard offers)
| Layer | Proposal | Why |
|---|---|---|
| LLM | A strong tool-calling model offered in Bolna (e.g. a GPT-4o / GPT-4.1 class model) | Reliable function calling and consent rules matter more than cost here |
| STT | Deepgram (English, India accent support if offered) | Fast, handles spelled letters reasonably |
| TTS | A natural English (Indian) voice from the providers Bolna lists | Passenger trust |
| Telephony | Web call for testing; Bolna-provided test number only if needed | Saves credits |
| Transfer Call | Bolna built-in, to a number you control (your own phone) | Required handoff |

Bolna-hosted defaults usually need no separate LLM/STT/TTS keys; we will only fetch provider keys if your dashboard asks for them.

## Secrets
- Mock API token: in the Bolna tool JSON `api_token` field (Bolna stores it) and in local `.env` for test scripts. Committed JSONs use `Bearer ${MESA_API_TOKEN}`.
- Bolna API key + Agent ID: submission sheet only, local `.env` if scripts need them.
