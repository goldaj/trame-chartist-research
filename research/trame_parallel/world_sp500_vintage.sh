#!/bin/sh
set -eu
f="$1"
mkdir -p "$f"
for id in SP500 VIXCLS; do
  for v in 2020-03-19 2020-03-23; do
    code=$(curl -sS --max-time 10 -o "$f/${id}_${v}.csv" -w '%{http_code}' "https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=$id&cosd=2020-03-16&coed=2020-03-23&vintage_date=$v" || true)
    printf '%s %s %s\n' "$id" "$v" "${code:-000}"
  done
done
