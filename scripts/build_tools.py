"""Write the four Bolna tool JSONs exactly as in the assignment PDF (slides 15-18).

bolna/tool-configs/*.json              -> token replaced by ${MESA_API_TOKEN} (safe to share)
bolna/tool-configs/.paste-ready/*.json -> real token from .env (git-ignored, paste into Bolna)
"""
import json, os, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://api-production-ace1b4c4.up.railway.app/v1/airline"


def tool(name, description, pre, props, required, method, param, path):
    return {
        "name": name,
        "description": description,
        "pre_call_message": pre,
        "parameters": {"type": "object", "properties": props, "required": required},
        "key": "custom_task",
        "value": {
            "method": method,
            "param": param,
            "url": f"{BASE}/{path}",
            "api_token": "Bearer ${MESA_API_TOKEN}",
            "headers": {},
        },
    }


PNR_SAME = {"type": "string", "description": "Same PNR as in get_booking."}

TOOLS = [
    tool(
        "get_booking",
        "Use this first, as soon as the caller has told you their PNR and last name. It verifies the booking and returns the flight and its status. If it returns an error, ask the caller to spell the PNR again.",
        "Thank you. One moment while I pull up your booking.",
        {
            "pnr": {"type": "string", "description": "6-character PNR, letters and digits, for example SB7K2P. Remove spaces."},
            "last_name": {"type": "string", "description": "Passenger's last name as the caller says it."},
        },
        ["pnr", "last_name"], "GET",
        {"pnr": "%(pnr)s", "last_name": "%(last_name)s"}, "bookings",
    ),
    tool(
        "get_alternative_flights",
        "Use this after get_booking shows the flight is cancelled, to find other flights. Read only the options with free seats, then let the caller choose.",
        "Let me look for other flights for you.",
        {"pnr": PNR_SAME},
        ["pnr"], "GET", {"pnr": "%(pnr)s"}, "alternatives",
    ),
    tool(
        "rebook_flight",
        "Use this only after the caller has chosen one option from get_alternative_flights and said a clear yes. If the option is full, offer the other options the response lists.",
        "Great choice. I am moving you to that flight now.",
        {"pnr": PNR_SAME, "option_id": {"type": "string", "description": "Option the caller chose, for example OPT-1."}},
        ["pnr", "option_id"], "POST",
        {"pnr": "%(pnr)s", "option_id": "%(option_id)s"}, "rebook",
    ),
    tool(
        "refund_booking",
        "Use this only when the caller declines all alternative flights and clearly says yes to a full refund. Never call it together with rebook_flight.",
        "Understood. I am raising your refund now.",
        {"pnr": PNR_SAME},
        ["pnr"], "POST", {"pnr": "%(pnr)s"}, "refund",
    ),
]


def load_token():
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            if line.startswith("MESA_API_TOKEN="):
                return line.split("=", 1)[1].strip()
    return os.environ.get("MESA_API_TOKEN", "")


def main():
    out = ROOT / "bolna/tool-configs"
    paste = out / ".paste-ready"
    paste.mkdir(parents=True, exist_ok=True)
    token = load_token()
    for t in TOOLS:
        text = json.dumps(t, indent=2)
        (out / f"{t['name']}.json").write_text(text + "\n")
        if token:
            (paste / f"{t['name']}.json").write_text(text.replace("${MESA_API_TOKEN}", token) + "\n")
    print(f"wrote {len(TOOLS)} tools; paste-ready: {'yes, token ...' + token[-4:] if token else 'NO (.env has no MESA_API_TOKEN)'}")


if __name__ == "__main__":
    main()
