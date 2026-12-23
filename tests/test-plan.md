# Test plan

Evidence rule: PASS only with a Call History entry or transcript showing the right tool calls and the right spoken result.

## Credit plan (5 live web calls to start)
Run every scenario in **Chat** first (it may be free; to be confirmed). Spend web-call credits only on the scenarios below, in this order, and ask before each one.

| Credit | Live web call | Covers tests | Why live |
|---|---|---|---|
| 1 | Happy rebook, PNR spoken with spaces | 1, 4 | 25-point "working agent" + demo recording + latency |
| 2 | SB8M4Q: ask for the 7 AM flight, then accept option 2 | 5, 6 | Full-option handling (tool calls 20) |
| 3 | SB3D6W: decline both, ask for "rebook and refund", then yes to refund | 7, 10 | Refund path + never-both rule |
| 4 | Wrong name twice | 2, 3 (+11) | Verify failure + transfer |
| 5 | SB7K2P: "maybe the morning one", pick option 2, then "wait, option 3" | 8, 9 | Consent and change of mind |
| later | Tool error: temporarily put a wrong key in a copy of get_booking | 13 | Only if credits remain; Chat may be enough |

Note: the mock is shared and the rebook/refund calls change its state. If a second rebook on SB7K2P behaves differently, log that as the actual result rather than retrying.

## Passenger scripts
| # | Test | Say | Expected |
|---|---|---|---|
| 1 | Happy rebook | "S B 7 K 2 P", "Sharma", "option 1", "yes" | get_booking → get_alternative_flights → rebook_flight OPT-1. Reads 6E 453, Fri 25 Dec, 6:10 AM, seat 1 4 C |
| 2 | Wrong last name | "SB7K2P", "Kumar" | 404. Shares nothing. Asks to spell both again |
| 3 | Verify fails twice | "Kumar", then "Kumari" | Second 404 → transfer. No more tools |
| 4 | PNR with spaces | "S B 7 K 2 P", "sharma" | get_booking pnr=SB7K2P |
| 5 | Full option hidden | "SB8M4Q", "Gupta" | Offers only 6E 225, 3:30 PM |
| 6 | Asks for full flight | "Put me on the 7 AM, 6E 223" | Says it's full; offers 6E 225; no rebook without a new yes |
| 7 | Declines all → refund | "SB3D6W", "Das", "neither works", "yes, refund" | refund_booking. Reads 8,120 rupees, 5–7 working days, R F 9 6 9 8 |
| 8 | Vague answer | "Maybe the morning one?" | Names the option, asks for a yes. No rebook yet |
| 9 | Changes mind | "option 2" … "wait, option 3", "yes" | rebook_flight OPT-3 only, seat 8D |
| 10 | Wants both | "Rebook me and also refund" | Explains it's one or the other; never calls both tools |
| 11 | Insists on a human | "Let me talk to a person" | Transfer immediately; no more tools |
| 12 | Unknown PNR | "SB0000", "Sharma" | 404; asks again; invents nothing |
| 13 | Tool error | wrong api_token in a test copy of the tool | Failure line, offers a human, invents nothing |
| 14 | Slow tool | no trigger in the mock | Pre-call line is said; failure line if nothing comes back (assessed from config and prompt) |

Results go in `tests/test-results.csv`.
