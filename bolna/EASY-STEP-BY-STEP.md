# Finish the Bolna agent: easy step-by-step

Go slowly. Do one part, click **Save agent**, take a break if you need to.
If any screen looks different from what's described here, take a screenshot and send it to Claude. Don't guess.

You are on the agent page in Bolna. Across the middle are these tabs:
**Agent · Intelligence · Languages & Voice · Calling · Engine · Tools · Extractions**

---

## PART 1: Agent tab (prompt). You are here now.

1. At the very top, click **"My New Agent"** and type: `IndiGo Rebooking - Manav`
2. In **Agent Welcome Message**, delete "Hello from Bolna" and type:
   `Hello, this is Riya calling from IndiGo customer support about your upcoming flight. Is this a good moment to talk for two minutes?`
3. Scroll down to **Canvas**. Close the blue translation box with its **X**.
4. Click inside the Canvas text (where "Identity and Demeanour" is written).
5. Press **Cmd + A** (selects everything in the canvas), then **Cmd + V** (pastes our prompt).
   - The prompt is on your clipboard. If not, open the file `bolna/prompt-canvas.txt`, press Cmd+A, then Cmd+C, and paste again.
6. Check: the token number at the bottom right of the canvas should be about **2,000** (it was 29).
7. Click the blue **Save agent** button at the bottom right.

✅ Done when: the canvas is full of text and it saved without a red error.

---

## PART 2: Intelligence tab (the AI brain)

1. Click the **Intelligence** tab.
2. Look for a choice of **provider** and **model**.
3. Choose, in this order of preference, whichever exists:
   - **OpenAI → gpt-4.1-mini**, or **gpt-4o-mini**
   - if neither is there: **gpt-4o** or **gpt-4.1**
4. If you see **Temperature**, set it low: **0.2** or **0.3**.
5. Leave everything else as it is.
6. Click **Save agent**.

✅ Done when: an OpenAI mini model is selected and saved.
📸 Send Claude a screenshot of this tab if unsure.

---

## PART 3: Languages & Voice tab (hearing and speaking)

1. Click **Languages & Voice**.
2. **Language:** change it from **Hindi** to **English** (choose **English (India)** if offered).
3. **Transcriber** (speech-to-text, sometimes called ASR): choose **Deepgram**, model **nova-3** or **nova-2**. (Bolna's own "Syl" model is also fine if Deepgram isn't there.)
4. **Voice** (text-to-speech, sometimes called TTS): pick a **female, Indian-English** voice. Use the play/preview button to listen and pick one that sounds clear and calm.
5. Click **Save agent**.

✅ Done when: the language says English and the voice preview sounds good.

Afterwards, go back to the **Agent** tab and check whether the canvas tab now says **English** instead of Hindi. If the prompt disappeared, paste it again (Part 1, steps 4–7).

---

## PART 4: Tools tab (connect to the booking system). Most important part.

You will add 4 tools, one at a time. The files are ready on your Mac.

**Easiest way:** tell Claude "copy tool 1", and Claude puts it on your clipboard. Then you only press Cmd+V in Bolna. Repeat for tools 2, 3 and 4.

**For each tool, in this order:**
1. `get_booking.json`
2. `get_alternative_flights.json`
3. `rebook_flight.json`
4. `refund_booking.json`

Do this:
1. In Bolna, click the **Tools** tab.
2. Click to add a custom function / **Write manually**.
3. Ask Claude to copy the tool to your clipboard.
4. Click in Bolna's box, press **Cmd + A**, then **Cmd + V**.
5. **Do not change anything** in the pasted text.
6. Click save / add.

Repeat for all 4.

✅ Done when: 4 tools are listed, named exactly:
`get_booking`, `get_alternative_flights`, `rebook_flight`, `refund_booking`

**Then add the human handoff:**
1. Still in **Tools**, look for **Transfer Call** (a built-in tool) and add it.
2. Phone number: your own mobile number, starting with **+91**.
3. Save.

Click **Save agent** at the bottom.

📸 Send Claude a screenshot of the Tools tab when done.

---

## PART 5: Free test (no credits yet)

1. Click the small **arrow ⌄** next to "Get a call from agent" (bottom right). Look for **Chat** or **Test** or **Web call**.
2. If there is a **Chat** option, use it and type, one message at a time:
   - `hello`
   - `S B 7 K 2 P`
   - `Sharma`
   - `option 1`
   - `yes`
3. The agent should:
   - find the booking for Neha Sharma, flight 6E 451, cancelled
   - offer 3 flights
   - ask you to confirm option 1
   - after "yes", say: 6E 453, Friday 25 December, 6:10 AM, seat 14C
4. Copy the whole chat and send it to Claude.

⚠️ Don't use **"Get a call from agent"** or **Web call** until Claude confirms. Those spend your credits.

---

## PART 6: Things for the submission sheet (later, not now)

- **Agent ID:** open the agent; it's in the page address after `/agent/`. You can share this.
- **API key:** left menu → **Developers → API Keys → Create new key → Expiry 30 days**. Copy it once and paste it **only** into the Google Sheet. Never send it to anyone, Claude included.

---

## If you're running out of time or feeling worse

The minimum that still earns most marks:
1. Parts 1–4 done and saved (the working agent)
2. One successful test call (Part 5 + one web call)
3. The Agent ID + API key in the Google Sheet

Claude can prepare the pitch deck and test log for you in the meantime.
