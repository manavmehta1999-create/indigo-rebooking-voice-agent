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
