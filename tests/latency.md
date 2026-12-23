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
