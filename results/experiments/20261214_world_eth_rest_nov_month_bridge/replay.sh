#!/bin/sh
set -eu
out=${1:-nov2019.json}
curl -fsS --max-time 8 'https://data-api.binance.vision/api/v3/klines?symbol=ETHUSDT&interval=1h&limit=720&startTime=1572566400000&endTime=1575158399999' -o "$out.partial" && mv "$out.partial" "$out"
