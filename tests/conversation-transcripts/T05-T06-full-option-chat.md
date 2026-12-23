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
