#!/bin/bash
# Non-mutating API checks. Reads MESA_API_TOKEN from .env. Never prints the token.
# Usage: scripts/api_check.sh > tests/api-results/<timestamp>.md
cd "$(dirname "$0")/.." || exit 1
TOKEN=$(grep '^MESA_API_TOKEN=' .env | cut -d= -f2-)
BASE=https://api-production-ace1b4c4.up.railway.app/v1/airline

run() { # label method path [json]
  local label=$1 method=$2 path=$3 body=$4 auth=${AUTH:-$TOKEN}
  echo "### $label"
  echo '`'"$method /v1/airline/$path"'`'" ${body:+body \`$body\`}"
  echo '```'
  if [ "$method" = GET ]; then
    curl -s -w '\nHTTP %{http_code} · %{time_total}s' "$BASE/$path" -H "Authorization: Bearer $auth"
  else
    curl -s -w '\nHTTP %{http_code} · %{time_total}s' -X POST "$BASE/$path" -H "Authorization: Bearer $auth" -H 'Content-Type: application/json' -d "$body"
  fi
  echo; echo '```'; echo
}

echo "# API check $(date '+%Y-%m-%d %H:%M:%S %Z') (token ...${TOKEN: -4})"; echo
run "T1 booking SB7K2P/Sharma" GET "bookings?pnr=SB7K2P&last_name=Sharma"
run "T1 alternatives SB7K2P" GET "alternatives?pnr=SB7K2P"
run "T2 wrong last name SB7K2P/Kumar" GET "bookings?pnr=SB7K2P&last_name=Kumar"
run "T4 lower-case name SB7K2P/sharma" GET "bookings?pnr=SB7K2P&last_name=sharma"
run "T4b lower-case PNR sb7k2p/Sharma" GET "bookings?pnr=sb7k2p&last_name=Sharma"
run "T5 booking SB8M4Q/Gupta" GET "bookings?pnr=SB8M4Q&last_name=Gupta"
run "T5 alternatives SB8M4Q" GET "alternatives?pnr=SB8M4Q"
run "T7 booking SB3D6W/Das" GET "bookings?pnr=SB3D6W&last_name=Das"
run "T7 alternatives SB3D6W" GET "alternatives?pnr=SB3D6W"
run "T12 unknown PNR SB0000/Sharma" GET "bookings?pnr=SB0000&last_name=Sharma"
run "T12 alternatives SB0000" GET "alternatives?pnr=SB0000"
run "422 missing last_name" GET "bookings?pnr=SB7K2P"
run "T6 rebook full option SB8M4Q OPT-1 (409, no state change)" POST rebook '{"pnr":"SB8M4Q","option_id":"OPT-1"}'
run "404 unknown option OPT-9 (no state change)" POST rebook '{"pnr":"SB7K2P","option_id":"OPT-9"}'
run "422 refund missing pnr (no state change)" POST refund '{}'
AUTH=wrong-key run "T13 wrong key (401)" GET "bookings?pnr=SB7K2P&last_name=Sharma"
