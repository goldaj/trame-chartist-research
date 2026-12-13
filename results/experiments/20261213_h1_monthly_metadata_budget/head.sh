#!/usr/bin/env bash
set -u
for d in 2019-01 2021-11; do
  for k in trades aggTrades; do
    u="https://data.binance.vision/data/spot/monthly/$k/BTCUSDT/BTCUSDT-$k-$d.zip"
    echo "$d $k"
    curl -IsS --connect-timeout 4 --max-time 7 "$u" | tr -d '\r' | grep -Ei 'HTTP/|^content-length:|^etag:|^last-modified:' || true
  done
done