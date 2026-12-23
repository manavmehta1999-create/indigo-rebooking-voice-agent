# Live demo script and 60-second recording script

## A. 60-second recording (for slide 4)
Best source: your real web call **6342f33b** (refund path, clean, 2 min 31 s). In Bolna: Call History → that row → Debug → **Download recording**.
Trim to ~60 s: keep 0:00–0:12 (greeting + PNR ask), then jump to the cancellation explanation (~0:45–1:00), the options (~1:03–1:20), "neither works" → refund question → refund read-back (~1:28–2:05).
Free trimming: QuickTime Player → Edit → Trim, or upload to Google Drive and link it.

Optional cleaner take (if your voice is better): Web Call → say these lines.
| Agent says | You say |
|---|---|
| "…Is this a good moment to talk?" | "Yes, go ahead." |
| "…may I have your six-character PNR?" | "S for Sugar, B for Bombay, 7, K for Kilo, 2, P for Papa." |
| "…last name?" | "Sharma." |
| reads 3 options | "Option one, please." |
| "Just to confirm… Shall I move you?" | "Yes, please." |
| "Done… seat 1, 4, C…" | "No, that's all, thank you." |

## B. Live demo in the presentation (≈90 s)
1. Open the web-call link on screen. Say: "I'll play a passenger whose Delhi–Bengaluru flight was cancelled."
2. Run the table above (happy path).
3. Point out: it verified before sharing anything, read the choice back, waited for a clear yes, read the seat from the API.
4. Backup if the network fails: play the recording, then show Call History with the three tool calls (get_booking → get_alternative_flights → rebook_flight).

## C. Grader self-test card (paste into the submission sheet notes if allowed)
- PNR SB7K2P · Sharma → rebook (seats 14C / 22A / 8D)
- PNR SB8M4Q · Gupta → full-flight case (only 6E 225 offered)
- PNR SB3D6W · Das → decline both → refund ₹8,120, RF-9698
- Say "let me talk to a person" at any point → transfer
