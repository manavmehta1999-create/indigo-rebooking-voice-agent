# Automated voice web calls (passenger voice = macOS "Rishi" en-IN through speakers → laptop mic)
Run by Claude in the owner's Chrome, 23 Dec 2026. Agent prompt v2/v3.

## V2: exec 1fd49788 (12:18, 1m1s, $0.055): rebook attempt 1 → INVALID TEST (harness) + BUG-03
User (STT): "yes sure go ahead" → "dakshin b seven k two b"
Agent: "Thank you. Just to confirm, your PNR is D A K S H I N B 7 K 2 B? Could you please confirm the last name on the booking?"
"Sharma" was spoken over the agent and lost. After ~20 s of silence: "Hello, are you still on the line?" → hangup (inactivity).
Finding: the agent accepted an 11-character PNR. Fixed in prompt v3 (PNR must be exactly 6 characters; otherwise ask for phonetic spelling).

## V3: exec 25e52e0b (12:22, 2m10s, $0.138): rebook attempt 2 → PARTIAL
User (STT): "…b for boy seven k for kilo two p for papa and my last name is sharma"
Agent: "Thank you for spelling the PNR as S B 7 K 2 P and your last name Sharma. I will check your booking now."
get_booking 200 @0:46.9 → "Thank you, Neha. Your flight 6 E 4 5 1 … is cancelled due to operational reasons…"
get_alternative_flights 200 @1:03.1 → read 3 options (6:10 AM, 1:20 PM, 7:15 AM Sat)
Room noise / other speech was picked up ("nine five", "right", "s three eight m four q"); the synthetic "option one" was lost.
Agent: "Could you please confirm which option you would like to choose? Option 1, 2, or 3?" … "I did not catch that clearly…"
No rebook on unclear input ✅ (safe behaviour). Phonetic spelling verified correctly ✅. Rebook not completed (harness audio).

## V4: exec b0411 (12:25, 56s, $0.036): insists on a human (T11 voice) → PASS
Agent: welcome … "Hello, are you still on the line?"
User: "no i do not want to please let me talk to a real person"
Agent: "Of course. I am connecting you to a colleague now. Please hold for a moment."
Function call: transfer_call → HTTP 400 @0:34.8 (expected: a browser web call has no phone leg to transfer). No other tool called ✅.
Call ended at 0:55.9.
