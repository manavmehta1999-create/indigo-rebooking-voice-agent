# One-page note: IndiGo cancellation rebooking voice agent (Manav Mehta, Section A)

## Components map
```
Passenger (Bolna web call / phone)
   │ audio
   ▼
Deepgram nova-3 (STT, English) ──► OpenAI gpt-4.1-mini (LLM + prompt v3) ──► ElevenLabs Turbo v2.5 (TTS, "Tripti")
                                          │ tool calls (custom_task, with filler pre_call_message)
                                          ▼
                      Mesa Sandbox API /v1/airline: bookings · alternatives · rebook · refund
                                          │
                                          └─► Bolna Transfer Call → human agent (on request / 2 failed verifies / system error)
```
Order on a normal call: get_booking → get_alternative_flights → rebook_flight OR refund_booking (never both).

## Latency per turn (Bolna execution logs, web call 6342f33b, 23 Dec 2026)
| Hop | Median | Worst |
|---|---|---|
| LLM (gpt-4.1-mini), 8 turns | 427 ms | 490 ms |
| TTS first audio (ElevenLabs), 10 turns | 100 ms | 128 ms |
| Mock API (16 curl checks) | ~170 ms | 540 ms |
| End-of-turn silence setting | 500 ms | n/a |
Estimated reply after the passenger stops ≈ 1.0 s median (500 ms endpointing + LLM + TTS). Tool turns add ~0.2 s, covered by the filler line. Bolna does not log STT latency separately.

## Cost per call
- Bolna Standard rate shown for this agent: $0.06/min (₹5.52/min, bolna.ai/pricing) + telephony ~₹0.6/min (estimate).
- Measured full call: 2 min 31 s → ≈ ₹15.30 per call.
- Human agent: ₹7.50/min (Inc42, Jul 2026) × 9 min airline call (Kore.ai case study) ≈ ₹67.50 per call (estimate).

## Business case (estimates, business/roi.py)
- Buyer: IndiGo head of customer support / contact-centre ops.
- Volume: 67,217 passengers hit by cancellations in Oct 2026 (DGCA, all airlines) × IndiGo 66.2% share ≈ 44,500 per month; December 2025 crisis: 9.82 lakh IndiGo passengers.
- Blended cost with 40% escalated to a human for 5 min: ₹30.30 per passenger vs ₹67.50 → ≈ ₹15 lakh saved per normal month; ≈ ₹3.6 crore and 1.47 lakh agent-hours in a crisis month.
- Payback ≈ 1.7 months on ₹25 lakh integration + pilot (estimate).
- Pilot: 4 weeks at one hub (Delhi fog season). Go if ≥60% resolved without a human, CSAT ≥ human, median reply < 1 s. Stop on any rebook or refund without a clear yes.

## Limits (named, not hidden)
- Telegram/email notify: the Mesa Sandbox API for this problem has no notify endpoint (checked /openapi.json: airline = bookings, alternatives, rebook, refund only), so no out-of-call message is sent.
- Real phone transfer not exercised: browser web calls return 400 on transfer_call; the agent fires the tool correctly.
- Tool error (401/503) and slow tool not live-tested; handled in the prompt's failure line.
- LLM provider fallback: Bolna allows switching model; gpt-4.1-mini must be migrated by 31 Dec 2026 per Bolna.
- Room noise: in one automated voice test, background speech confused STT; the agent refused to act on unclear input (safe).
