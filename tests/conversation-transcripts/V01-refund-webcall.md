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
