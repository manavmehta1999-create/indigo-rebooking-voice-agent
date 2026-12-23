# Final submission: ready-to-paste values

## Google Sheet row (one row, test every link in a private window first)
| Field | Value | Status |
|---|---|---|
| Full name | Manav Mehta | ✅ |
| Section | A | ✅ |
| Roll number | — owner to find (class group / Mesa portal) | ⛔ owner |
| Company / use case | IndiGo · Flight-cancellation rebooking voice agent (outbound) | ✅ |
| Bolna Agent ID | 55246be6-8c36-41c5-9f65-0f759b9460ca | ✅ |
| Bolna API key (30-day expiry) | owner creates: Bolna → Developers → API Keys → Create new → Expiry 30 days → copy once → paste ONLY in the sheet | ⛔ owner |
| Web-call / test link | https://platform.bolna.ai/agent/55246be6-8c36-41c5-9f65-0f759b9460ca (agent page, then Web Call; Bolna shows no separate public link) | ✅ |
| Pitch deck link (grader view access) | owner: open the deck → Share → Export → Google Slides, then set Google Slides sharing to "Anyone with the link: Viewer" | ⛔ owner |
| GitHub / Drive folder | https://drive.google.com/drive/folders/1J6lcJp0tOJ6lrDwQKfwKhVYVVQzAXUfv (view-only by link; prompt, 4 tool JSONs, test log, bugs, latency, transcripts) | ✅ |

## Also
- Submit the final deck to Shaurya (per the explainer video).
- Deck (claude.ai, private to owner): https://claude.ai/artifact/8Uk5ewJsqjCVEwc2ksmZXq. Slide 4 still has [web-call link] and [recording link] placeholders: fill them after exporting.
- 60-second recording: Bolna → Call History → web call 6342f33b → Debug → Download recording (see pitch-deck/demo-and-recording-scripts.md).
- Model risk: Bolna says GPT-4.1 mini must migrate by 31 Dec 2026. The grader may test after that. Consider switching the LLM before the key's 30 days run out, then rerun one chat test.
- After grading: delete the Bolna API key (Developers → API Keys).
