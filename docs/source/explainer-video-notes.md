# Explainer video notes

Source: `voice-ai-mesa-final-assignment-explainer.mp4` (2 min 15 s, 1080p, narrated, 10 on-screen sections). These notes come from the burned-in captions and on-screen slides, sampled every 5 s.

## Narration (captions, in order)
1. Your Voice AI final assignment is in class, on Wednesday, 23 December.
2. Build a working voice agent on Bolna, for one real company use case. It uses tool calls to our mock APIs, which are already up and running. Then make a pitch deck: why your agent solves that company's problem.
3. Five use cases (boAt, IndiGo, Airtel, Acko, Bajaj Finance). All case studies with mock data. Not affiliated with these companies.
4. Your deck has the problem, the call flow and every API endpoint. Ready-to-paste Bolna tool JSON, with the API key already filled in. Curl examples, test records and basic test cases, already marked.
5. Build and test with anything: ChatGPT, Claude, Bolna's test call.
6. Your pitch deck has ten slides: Title, Problem, Why voice AI, Live demo, Call flow, Under the hood, Proof, Business case, Risks, Pilot and ask.
7. Scored out of 100 (see rubric below). This assignment counts toward your MRS.
8. Two things to submit. Step 1: put your Bolna API key and the agent details asked in the Google Sheet we share (Bolna → Developers → API Keys → Create new key; shown only once; set an expiry, like 30 days; only in the sheet, never a group chat). Step 2: submit your final pitch deck to Shaurya.
9. Common questions:
   - Need a phone number? No. Test with Bolna's web test call.
   - A tool returns an error? Some test records fail on purpose (not found, not eligible). Handle it and offer a human handoff.
   - Change the call flow? Yes, if it still solves the use case and uses the tools.
   - Is the data real? No, it's mock. Don't use real customer details.
   - Where do I start? Open your deck → set up the agent → paste the tool JSONs → run the test cases.
10. Submit by the deadline announced in class.

## Official scoring (out of 100)
| Criterion | Points | Group |
|---|---|---|
| Working agent | 25 | Agent (60) |
| Tool calls | 20 | Agent |
| Conversation & edge cases | 15 | Agent |
| Latency | 10 | Performance |
| Pitch | 20 | Deck (30) |
| Proof, risks & pilot | 10 | Deck |

Sub-criteria and grading descriptors were not shown in the video.
