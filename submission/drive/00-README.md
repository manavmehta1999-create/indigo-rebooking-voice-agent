# IndiGo flight-rebooking voice agent: Manav Mehta, Section A
Mesa School Voice AI final build, 23 Dec 2026. Case study with a mock API and mock data. Not affiliated with IndiGo.

| File | What it is |
|---|---|
| 01-system-prompt | The exact prompt and welcome message running in Bolna (v3), with version history |
| get_booking / get_alternative_flights / rebook_flight / refund_booking .json | The 4 Bolna custom-tool configs, as pasted into Bolna. The class bearer token is replaced with ${MESA_API_TOKEN}; the live agent uses the class key from the assignment deck. |
| 03-test-log | All 14 assignment scenarios: input, expected, actual, tool calls verified in Bolna Call History, pass/fail, evidence |
| 04-bugs-and-latency | Bugs found by testing (and fixes); latency: LLM median 427 ms, worst 490 ms; TTS median 100 ms |
| 05-call-transcripts | Transcripts of 8 chat tests + 4 voice web calls, with Bolna execution IDs |
| 06-one-page-note | Components map, latency per turn, cost per call, business case, named limits |
| 07-eval-set | The 14 test scenarios with pass/fail and pass rate |

Results: 11 of 14 scenarios pass with evidence; "verify fails twice" is partial (text chat cannot transfer; the handoff wording is correct); tool error and slow tool were not run (planned for pilot week 1).
Test bookings: SB7K2P/Sharma (rebook) · SB8M4Q/Gupta (full flight) · SB3D6W/Das (refund).
