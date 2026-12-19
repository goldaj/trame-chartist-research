#!/usr/bin/env bash
set -euo pipefail
out="${1:?directory}"
mkdir -p "$out"
for m in 01 02 03 04 05 06; do
 start=$(date -u -d "2018-$m-01" +%s)
 end=$(date -u -d "2018-$m-01 +1 month" +%s)
 curl -fsS --max-time 8 "https://www.bitstamp.net/api/v2/ohlc/btcusd/?step=3600&limit=$(((end-start)/3600))&start=$start&end=$((end-3600))&exclude_current_candle=true" -o "$out/2018-$m.json"
done
