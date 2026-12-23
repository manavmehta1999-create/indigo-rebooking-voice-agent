# Bug report

| ID | Found in | Severity | Description | Fix | Status |
|---|---|---|---|---|---|
| BUG-01 | T7 chat, prompt v1 | High (consent/order) | Refund raised before the cancellation was explained and the alternatives offered. "Neither flight works" was accepted as declining all options although none had been read. The flow derailed when the passenger answered the PNR confirmation with their last name. | Prompt v2: Hard Rules gate both transaction tools on get_booking success + alternatives read aloud; a last name given in reply to the PNR confirmation counts as confirmation. | Fixed: retest PASS (T07-T10-refund-chat-v2-PASS.md) |
| BUG-02 | T5 chat | Low (wording) | "Which of these works best" said with only one option. | Not fixed (cosmetic) | Open |
| NOTE | T1 chat | Low | PNR not read back before get_booking in one run (it was in another). | Not needed (non-deterministic) | Accepted |
| BUG-01 evidence | Call History exec fe5d4 | High | Verified: only `refund_booking` was called, with no `get_booking` and no `get_alternative_flights`. | v2 retest exec 6e496: get_booking > get_alternative_flights > refund_booking | Fixed |
| LIMIT-01 | T3/T11 chat | Info | Bolna text chat logs no transfer tool call; the agent says the handoff line, then "cannot transfer in this chat". | Verify on a web call or phone call | Open |
| BUG-03 | Voice call 1fd49788 (automated passenger) | Medium | STT turned "S. B. 7. K. 2. P." into "dakshin b seven k two b". The agent accepted an 11-character PNR instead of re-asking. | Prompt v3: PNR must be exactly 6 characters; otherwise ask to spell it with phonetic words. | Fixed in prompt v3; partial voice retest 25e52e0b (phonetic PNR verified) |
| TEST-NOTE | Voice call 1fd49788 | Info | The automated passenger spoke over the agent; "Sharma" was missed. The agent hung up after ~20 s of inactivity (Bolna inactivity timeout). This is a test-harness timing issue, not an agent bug. | Retimed the passenger script | — |

# Latency evidence

Source: Bolna Debugging → Execution logs, web call 6342f33b-72b4-468a-a5e7-8baeae07f8ce (23 Dec 2026 12:12 IST, 2m31s, $0.165).
Stack: Deepgram nova-3 (STT) → OpenAI gpt-4.1-mini (LLM) → ElevenLabs eleven_turbo_v2_5 (TTS), Bolna web call.

| Component | Samples | Median | Worst |
|---|---|---|---|
| LLM (gpt-4.1-mini) time per turn | 445, 404, 490, 419, 426, 396, 428, 437 ms | **427 ms** | **490 ms** |
| TTS (ElevenLabs Turbo v2.5) | 100, 100, 89, 91, 108, 113, 84, 118, 128, 89 ms | **100 ms** | **128 ms** |
| Mock API (curl from laptop, 16 checks) | 0.16–0.54 s | ~0.17 s | 0.54 s |

Estimated agent response time after the passenger stops speaking ≈ end-of-turn silence (500 ms setting) + LLM (~0.43 s) + TTS first audio (~0.1 s) ≈ **~1.0 s median, ~1.1 s worst** on non-tool turns. Tool turns add the API time (~0.2 s), covered by the pre_call_message filler.
Notes: Bolna logs no STT latency figure. Medians come from one call; add more calls to strengthen the statistic.
