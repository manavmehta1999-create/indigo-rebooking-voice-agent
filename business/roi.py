"""Editable ROI model for the cancellation voice agent.
Change the ASSUMPTIONS dict, run:  python3 business/roi.py
Every input is labelled with its type: SOURCED (see research-sources.md), MEASURED (our tests), or ESTIMATE.
"""
A = {
    # --- volume ---
    "affected_pax_per_month":      (44500, "ESTIMATE: DGCA Oct 2026 = 67,217 pax hit by cancellations (all airlines, VERIFIED) x IndiGo share 66.2% (VERIFIED)"),
    "contact_rate":                (1.00, "DESIGN: outbound, the agent calls every affected passenger"),
    # --- human cost ---
    "human_cost_per_min_inr":      (7.5, "SOURCED: Rs 7-8/min human agent (Inc42, 15 Jul 2026)"),
    "human_aht_min":               (9.0,  "SOURCED (vendor, US airline): 9 min airline call AHT (Kore.ai case study)"),
    # --- AI cost ---
    "ai_cost_per_min_usd":         (0.065, "SOURCED+MEASURED: Bolna Standard Rs 5.52/min (bolna.ai/pricing) = $0.065 at 85"),
    "ai_call_min":                 (2.5,  "MEASURED: our full voice test call took 2 min 31 s"),
    "usd_inr":                     (85.0, "ESTIMATE: exchange rate"),
    "telephony_per_min_inr":       (0.6,  "ESTIMATE: Indian outbound telephony per minute"),
    # --- outcome mix ---
    "automation_rate":             (0.60, "ESTIMATE (pilot target): calls fully resolved by the agent"),
    "escalated_human_min":         (5.0,  "ESTIMATE: human minutes on an escalated call (context already gathered)"),
    # --- one-off ---
    "implementation_cost_inr":     (2500000, "ESTIMATE: integration with real PSS, security review, QA, 4-week pilot"),
    "monthly_platform_fee_inr":    (150000, "ESTIMATE: monitoring, prompt ops, vendor minimums"),
}

def model(a):
    v = {k: x[0] for k, x in a.items()}
    calls = v["affected_pax_per_month"] * v["contact_rate"]
    human_call = v["human_cost_per_min_inr"] * v["human_aht_min"]
    ai_call = v["ai_call_min"] * (v["ai_cost_per_min_usd"] * v["usd_inr"] + v["telephony_per_min_inr"])
    blended = ai_call + (1 - v["automation_rate"]) * v["human_cost_per_min_inr"] * v["escalated_human_min"]
    today = calls * human_call
    with_ai = calls * blended + v["monthly_platform_fee_inr"]
    saving = today - with_ai
    payback = v["implementation_cost_inr"] / saving if saving > 0 else float("inf")
    return dict(calls=calls, human_call=human_call, ai_call=ai_call, blended=blended,
                today=today, with_ai=with_ai, saving=saving, payback_months=payback)

def crisis(a, pax=982000):
    """Dec 2025: 9.82 lakh IndiGo passengers hit (DGCA via PTI, VERIFIED)."""
    b=dict(a); b["affected_pax_per_month"]=(pax,"crisis"); return model(b)

if __name__ == "__main__":
    missing = [k for k, (val, _) in A.items() if val is None]
    if missing:
        raise SystemExit(f"Fill these inputs first: {missing}")
    r = model(A)
    for k, (val, note) in A.items():
        print(f"{k:30} {val:>12} | {note}")
    print("-" * 60)
    for k, val in r.items():
        print(f"{k:30} {val:>14,.1f}")
    c = crisis(A)
    print("-- Dec 2025 crisis month (9.82 lakh pax) --")
    for k in ("today","with_ai","saving"): print(f"{k:30} {c[k]:>14,.0f}")
    print("human agent-hours needed in crisis:", round(982000*A["human_aht_min"][0]/60))
