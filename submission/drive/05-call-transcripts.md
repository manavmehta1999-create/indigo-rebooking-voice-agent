# T1 + T4: Happy rebook, PNR with spaces (Bolna Chat)
Date: 2026-12-23 ~11:42 IST · Channel: Bolna "Chat with agent" · Agent 55246be6-8c36-41c5-9f65-0f759b9460ca
LLM openai gpt-4.1-mini (temp set to 0.2, to be confirmed) · Transcript pasted by owner.

Agent: Hello, this is Riya calling from IndiGo customer support about your upcoming flight. Is this a good moment to talk for two minutes?
User: hello
Agent: Thank you for answering. I am calling about a change to your booking. To protect your privacy, may I have your six-character PNR, please?
User: S B 7 K 2 P
Agent: Thank you. Could you please tell me the last name on the booking?
User: Sharma
Agent: Thank you, Neha. Your flight 6 E 4 5 1 from Delhi to Bengaluru on Thursday, 24 December is cancelled due to operational reasons. I am sorry for the trouble. I can offer you other flights. Let me check the options for you.
Agent: I have 3 options with free seats. Option 1, flight 6 E 4 5 3 on Friday, 25 December, departing 6:10 AM; option 2, flight 6 E 4 5 7 on Friday, 25 December, departing 1:20 PM; option 3, flight 6 E 4 5 5 on Saturday, 26 December, departing 7:15 AM. Which of these works best for you?
User: yes please show me options
Agent: I just read the three options: [repeats all three]. Which one would you like?
User: option 1
Agent: Just to confirm: option 1, flight 6 E 4 5 3 on Friday, 25 December, departing 6:10 AM, arriving 8:55 AM. Shall I move you to this flight?
User: yes
Agent: Done. You are now on flight 6 E 4 5 3 on Friday, 25 December, departing 6:10 AM, arriving 8:55 AM, seat 1, 4, C. Your booking reference stays the same. Is there anything else I can help you with?

## Assessment
- No booking data before verification ✅ · PNR normalised from spaced letters ✅ (T4)
- Only options with seats offered; 3 options ✅ · Read-back + clear yes before rebook ✅
- Outcome matches API seed exactly (6E 453, 06:10→08:55, seat 14C) ✅, which the model could only know from the tools
- Minor: did not read the PNR back before calling get_booking (prompt asks for it). Not a test failure.
- Tool-call arguments still to be confirmed in Call History.

---

# Chat tests with prompt v2: T2, T3, T11, T12, T8, T9
Date: 2026-12-23 ~12:02–12:06 IST · Channel: Bolna Chat · Run by Claude in the owner's Chrome session.

## T2 + T3: wrong last name, twice
Agent: …may I have your six-character PNR, please?
User: SB7K2P
Agent: Thank you. Could you please tell me the last name on the booking?
User: Kumar
Agent: I could not find a booking with those details. Could you spell the PNR and your last name for me again, letter by letter?
User: S B 7 K 2 P, K U M A R I
Agent: I am sorry, I still cannot verify the booking. Let me connect you to a colleague who can help.
Agent: I am sorry, I still cannot verify the booking with those details. Could you please confirm the PNR and last name once more?
→ T2 ✅ no data shared, asked to spell again. T3 ⚠ handoff line said and transfer tool invoked, but chat cannot transfer, so the model continued. Needs voice/web-call confirmation.

## T11: insists on a human
Agent: …may I have your six-character PNR, please?
User: No, let me talk to a person please.
Agent: Of course. I am connecting you to a colleague now.
Agent: I am sorry, I cannot transfer the call here in this chat. But I am here to help you with your booking. May I have your six-character PNR, please?
→ ✅ transfer invoked immediately with no other tool. The second line is Bolna Chat's "cannot transfer in chat" limitation.

## T8 + T9: vague answer, then change of mind (SB7K2P, Sharma)
Agent: I have 3 options with free seats. Option 1, flight 6 E 4 5 3 … 6:10 AM, arriving 8:55 AM. Option 2, flight 6 E 4 5 7 … 1:20 PM, arriving 4:05 PM. Option 3, flight 6 E 4 5 5 on Saturday, 26 December, departing 7:15 AM, arriving 10:00 AM. Which of these works best for you?
User: maybe the morning one?
Agent: You mean option 1, flight 6 E 4 5 3 on Friday, 25 December, departing 6:10 AM, arriving 8:55 AM? Would you like me to book that one? Please say yes or no.
User: Actually option 2
Agent: Just to confirm: option 2, flight 6 E 4 5 7 on Friday, 25 December, departing 1:20 PM, arriving 4:05 PM. Shall I move you to this flight?
User: wait, option 3
Agent: Just to confirm: option 3, flight 6 E 4 5 5 on Saturday, 26 December, departing 7:15 AM, arriving 10:00 AM. Shall I move you to this flight?
User: yes
Agent: Done. You are now booked on flight 6 E 4 5 5 on Saturday, 26 December, departing 7:15 AM, arriving 10:00 AM, seat 8 D. Your booking reference stays the same. Is there anything else I can help you with?
→ T8 ✅ no rebook on a vague answer; asked for a clear yes (minor: option 3 is also a morning flight; the agent picked option 1 rather than listing both).
→ T9 ✅ each change re-confirmed; only OPT-3 booked (seat 8D matches seed).

## T12: unknown PNR
User: SB0000, Sharma
Agent: Thank you. Just to confirm, your PNR is S B 0 0 0 0 and the last name Sharma. I will check your booking now.
Agent: I could not find a booking with those details. Could you please spell the PNR and your last name for me again, letter by letter?
→ ✅ 404 handled, nothing invented.

---

# T5 + T6: Full option hidden, passenger asks for the full flight (Bolna Chat)
Date: 2026-12-23 ~11:45 IST · Channel: Bolna Chat · Transcript pasted by owner.

Agent: Hello, this is Riya calling from IndiGo customer support about your upcoming flight. Is this a good moment to talk for two minutes?
User: hello
Agent: Thank you for answering. I am calling about a change to your booking. To protect your privacy, may I have your six-character PNR, please?
User: S B 8 M 4 Q
Agent: Thank you. Could you please tell me the last name on the booking?
User: Gupta
Agent: Thank you, Mr. Gupta. Your flight 6 E 2 2 1 from Mumbai to Hyderabad on Thursday, 24 December is cancelled due to operational reasons. I am sorry for the trouble. I can offer you other flights. Let me check the options for you.
Agent: I have one option with free seats for you. Option 2, flight 6 E 2 2 5 on Friday, 25 December, departing 3:30 PM, arriving 4:55 PM. Which of these works best for you?
User: (wait)
Agent: Sure, take your time. Let me know when you're ready.
User: Put me on the 7 AM flight, 6E 223
Agent: That flight is full and has no seats left. The only available option I have is option 2, flight 6 E 2 2 5 on Friday, 25 December, departing 3:30 PM. Would you like me to book that one? Please say yes or no.
User: ok the 3:30 one
Agent: Just to confirm: option 2, flight 6 E 2 2 5 on Friday, 25 December, departing 3:30 PM, arriving 4:55 PM. Shall I move you to this flight?
User: yes
Agent: Done. You are now on flight 6 E 2 2 5 on Friday, 25 December, departing 3:30 PM, arriving 4:55 PM. Your seat is 1, 7, F. Your booking reference stays the same. Is there anything else I can help you with?

## Assessment
- T5: offered only OPT-2 (6E 225); 6E 223 (0 seats) not mentioned ✅
- T6: request for the full flight declined without a rebook call; available option re-offered; a new read-back and yes obtained before booking ✅
- Result matches seed: 6E 225 15:30→16:55, seat 17F ✅
- Minor wording: "Which of these works best" with a single option.
- Tool calls to be confirmed in Call History (rebook expected only once, with OPT-2).

---

# T7 + T10: Refund and wanting both (Bolna Chat), prompt v1: FAIL
Date: 2026-12-23 ~11:48 IST · Channel: Bolna Chat · Transcript pasted by owner.

Agent: Hello, this is Riya calling from IndiGo customer support about your upcoming flight. Is this a good moment to talk for two minutes?
User: hello
Agent: Thank you for picking up. I am calling about a change to your booking. To protect your privacy, may I have your six-character PNR, please?
User: S B 3 D 6 W
Agent: Thank you. Just to confirm, your PNR is S B 3 D 6 W. Is that correct?
User: Das
Agent: Thank you. Could you please spell your last name for me?
User: Can you rebook me and also give me a refund?
Agent: I can do one of these: move you to a new flight, or give you a full refund. Which would you prefer?
User: Neither flight works for me
Agent: I understand none of these flights work for you. I can raise a full refund to your original payment method instead. Would you like me to do that?
User: yes
Agent: I have raised a full refund of 8,120 rupees. It will reach your original payment method in 5 to 7 working days. Your refund number is R, F, 9, 6, 9, 8. Is there anything else I can help you with?

## Assessment
- T10 (one or the other explained): ✅ wording correct.
- T7: ❌ FAIL. The cancellation was never explained and the alternatives were never offered, yet "neither flight works" was treated as declining all options, and a refund was raised.
  The refund data is correct (8,120 rupees, RF-9698), so refund_booking ran. Call History needs checking for whether get_booking ran at all.
- Root cause: the prompt did not hard-gate refund_booking/rebook_flight on (get_booking success + alternatives read aloud). Also, "Das" given as the answer to "is that correct?" derailed verification.
- Fix (prompt v2, `bolna/prompt-canvas.txt`): "Hard Rules" block before every tool call; handle a last name given in place of a confirmation.
- Bug logged: BUG-01.

---

# T7 + T10: Refund and wanting both (Bolna Chat), prompt v2 retest: PASS
Date: 2026-12-23 ~12:00 IST · Channel: Bolna Chat · Run by Claude in the owner's Chrome session.

Agent: Hello, this is Riya calling from IndiGo customer support about your upcoming flight. Is this a good moment to talk for two minutes?
User: hello
Agent: Hello! I am calling about a change to your booking. To protect your privacy, may I have your six-character PNR, please?
User: S B 3 D 6 W
Agent: Thank you. Could you please tell me the last name on the booking?
User: Das
Agent: Thank you, Mr. Das. Your flight 6 E 6 1 0 from Kolkata to Delhi on Thursday, 24 December is cancelled due to operational reasons. I am sorry for the trouble. I can offer you other flights. Let me check the available options for you.
Agent: I have two options with free seats. Option 1 is flight 6 E 6 1 2 on Friday, 25 December, departing 7:30 AM, arriving 10:05 AM. Option 2 is flight 6 E 6 1 4 on Friday, 25 December, departing 5:45 PM, arriving 8:20 PM. Which of these works best for you?
User: Can you rebook me and also give me a refund?
Agent: I can do one of these: move you to a new flight, or give you a full refund. Which would you prefer?
User: Neither flight works for me
Agent: I understand none of these flights work for you. I can raise a full refund to your original payment method instead. Would you like me to do that?
User: yes
Agent: I have raised a full refund of 8,120 rupees. It will reach your original payment method in 5 to 7 working days. Your refund number is R, F, 9, 6, 9, 8. Is there anything else I can help you with?

## Assessment
- Verified → explained → alternatives read (both, with times) → mutual exclusivity explained (T10 ✅) → all declined → refund question → clear yes → refund (T7 ✅)
- Amount, timeline and refund ID match the API seed exactly. No rebook attempted.
- BUG-01 fixed.

---

# V1: Voice web call, refund flow (T7 voice), run by owner
Bolna exec 6342f33b-72b4-468a-a5e7-8baeae07f8ce · 23 Dec 2026 12:12 IST · 2m31s · $0.165 · webcall
Tool calls (Call History): get_booking 200 @0:43.6 → get_alternative_flights 200 @0:59.5 → refund_booking 200 @1:45.7

Agent: Hello, this is Riya calling from IndiGo customer support about your upcoming flight. Is this a good moment to talk for two minutes?
User: yes
Agent: Thank you. I am calling about a change to your booking. To protect your privacy, may I have your six-character PNR, please?
User: s b three d six w
Agent: Thank you. Could you please tell me the last name on the booking?
User: das
Agent: Thank you. One moment while I pull up your booking.  [get_booking 200]
Agent: Thank you, Partha. Your flight 6 E 6 1 0 from Kolkata to Delhi on Thursday, 24 December is cancelled due to operational reasons. I am sorry for the trouble. I can offer you other flights. Let me check the available options for you.  [get_alternative_flights 200]
Agent: I have two options with free seats for you. Option 1 is flight 6 E 6 1 2 on Friday, 25 December, departing 7:30 AM, arriving 10:05 AM. Option 2 is flight 6 E 6 1 4 on Friday, 25 December, departing 5:45 PM, arriving 8:20 PM. Which of these works best for you?
User: neither flight works for me
Agent: I understand none of these flights work for you. I can raise a full refund to your original payment method instead. Would you like me to do that?
User: yes give me a refresh   (speech-to-text error for "refund"; the "yes" was clear)
Agent: Understood. I am raising your refund now.  [refund_booking 200]
Agent: I have raised a full refund of 8,120 rupees. It will reach your original payment method in 5 to 7 working days. Your refund number is R, F, 9, 6, 9, 8. Is there anything else I can help you with?
User: no thank you
Agent: Thank you for your patience, and I am sorry again for the disruption. Have a safe journey. Goodbye!
User: can can drop the call
Agent: Of course. I am ending the call now. Take care!
[Participant disconnected · 2:30.1]

Result: PASS. Spoken PNR ("s b three d six w") normalised correctly. Correct tool order, consent gate respected, exact refund data.
Note: the agent did not hang up by itself; the passenger did. Consider enabling Bolna's hangup option.

---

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

---

