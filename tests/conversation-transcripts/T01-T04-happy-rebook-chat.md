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
