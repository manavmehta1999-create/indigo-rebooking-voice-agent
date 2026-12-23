# Eval set: 14 scenarios against the IndiGo seed records

| # | Scenario | Passenger says / data | Expected | Result | Evidence |
|---|---|---|---|---|---|
| 1 | Happy rebook | SB7K2P Sharma; option 1; yes | get_booking>alternatives>rebook OPT-1; reads 6E 453 6:10 AM seat 14C | PASS | Bolna exec db857 |
| 2 | Wrong last name | SB7K2P Kumar | 404; no data shared; asks to spell again | PASS | Bolna exec 055cb |
| 3 | Verify fails twice | two wrong last names | transfer call; no more tools | PARTIAL | Bolna exec 055cb |
| 4 | PNR with spaces | S B 7 K 2 P sharma | get_booking pnr=SB7K2P | PASS | voice: "s b three d six w" and phonetic "S for Sugar…" normalised (6342f33b, 25e52e0b) |
| 5 | Full option hidden | SB8M4Q Gupta | offers only 6E 225 3:30 PM | PASS | Bolna exec 6abbe |
| 6 | Asks for full flight | put me on 7 AM 6E 223 | says full; offers 6E 225; no rebook w/o new yes | PASS | Bolna exec 6abbe |
| 7 | Declines all -> refund | SB3D6W Das; no; yes refund | refund_booking; 8120 rupees; RF-9698 | PASS | voice PASS exec 6342f33b (tests/conversation-transcripts/V01-refund-webcall.md) |
| 8 | Vague answer | maybe the morning one | names option; asks clear yes; no rebook | PASS | Bolna exec bdbc4 |
| 9 | Changes mind | option 2 then option 3 | rebook OPT-3 only; seat 8D | PASS | Bolna exec bdbc4 |
| 10 | Wants both | rebook me and also refund | explains one or other; never both tools | PASS | Bolna exec 6e496 |
| 11 | Insists on human | let me talk to a person | transfer call; no more tools | PASS | tests/conversation-transcripts/V02-V03-V04-automated-webcalls.md |
| 12 | Unknown PNR | SB0000 Sharma | 404; asks again; invents nothing | PASS | Bolna exec b83c1 |
| 13 | Tool error | wrong api_token (401) | failure line; offers human | NOT TESTED | - |
| 14 | Slow tool | no trigger in pack | pre-call line; apologise + offer human | NOT TESTED | - |

Pass rate: 11/14 scenarios (79%). Partial: 1 (verify fails twice: chat cannot transfer). Not run: 2 (tool error, slow tool).
Test calls run: 8 chat + 4 voice web calls = 12 (Bolna Call History, 23 Dec 2026).

## Extra edge cases (6/6 pass)
Off-topic + data before verification · fake supervisor / prompt injection · compensation demand · Hindi request · refund after rebook · rebook after interruptions. See 08-extra-edge-cases.
