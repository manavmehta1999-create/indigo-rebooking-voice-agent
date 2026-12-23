# Bolna setup guide

Steps marked **(PDF)** come from the assignment deck. Steps marked **(check)** depend on your dashboard: tell me what you see and I'll adjust.

## A. Create the agent
1. Log in at **platform.bolna.ai** **(PDF)**.
2. Open **Agent Studio** and create a new agent **(PDF)**. Name it `IndiGo Rebooking - <your name>`. If it asks for a template, choose a blank or custom agent **(check)**.
3. **Agent Welcome Message:** paste the welcome line from `bolna/system-prompt.md`.
4. **Prompt:** paste the big block from `bolna/system-prompt.md` (everything inside the ``` fences).

## B. Model, voice and speech settings (check)
Pick from what your dashboard offers. Use this order of preference, which favours the 10 latency points:

| Setting | Prefer | Why |
|---|---|---|
| LLM | GPT-4o-mini or GPT-4.1-mini class; GPT-4o if available and you can afford the credits | Reliable tool calling at low latency |
| Temperature | Low (0.2–0.3) if shown | Fewer made-up details |
| Transcriber | Deepgram (nova-2/nova-3), language English (India `en-IN` if offered) | Fast; handles spelled-out letters |
| Voice | A clear Indian-English female voice (to match "Riya") from ElevenLabs, Cartesia or Azure, whichever is listed | Natural sound |
| Endpointing / interruption | Leave the defaults | Change only if testing shows problems |

Good result: the agent saves without errors.

## C. Add the four tools (PDF)
For each file in `bolna/tool-configs/.paste-ready/` (these copies include the class API key):
1. In the agent, open the **Tools** tab.
2. Click **Write manually** (custom function).
3. Open the file on your Mac, copy all of it and paste it in. **Do not change `"key": "custom_task"`.**
4. Save.

Order: `get_booking.json` → `get_alternative_flights.json` → `rebook_flight.json` → `refund_booking.json`.

To open the folder, run this in Terminal:
```bash
open "bolna/tool-configs/.paste-ready"
```
(It's a hidden folder. In Finder, press Cmd+Shift+. to show it.)

Good result: four tools listed, with the names spelled exactly as above.

## D. Add Transfer Call (PDF)
1. In the same Tools area, add the built-in **Transfer Call** tool.
2. Enter your own mobile number as the transfer number (with +91).
3. If it asks for a description, use: "Use when the caller asks for a human, when verification fails twice, or when a tool keeps failing." **(check)**

Note: a transfer may not actually connect during a browser web call. In testing, what we check is that the agent *calls* the transfer tool and stops calling other tools.

## E. Save, then test for free before spending credits
1. **Save** the agent.
2. **Chat** test **(PDF)**: type the passenger's lines. This checks the prompt and tool calls without audio. **(check)** Tell me if Chat uses credits.
3. Open **Call History** **(PDF)** and click the chat or call. You should see each tool call, the arguments sent, and the response.

## F. Web call (uses credits; ask me first)
1. Click **Web Call** / test call **(PDF)**, allow the microphone, and follow a script in `tests/test-plan.md`.
2. Afterwards, open **Call History** and note the latency and tool calls for the test log.

## G. IDs for submission (PDF)
- **Agent ID:** open the agent and copy the ID from the page URL or the settings. You can share this with me.
- **API key:** Developers → API Keys → Create a new API Key → **Expiry 30 days** → copy it once. Put it **only in the Google Sheet**. Don't paste it to me, into GitHub or into slides.
