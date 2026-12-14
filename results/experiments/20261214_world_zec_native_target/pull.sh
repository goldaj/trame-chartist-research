#!/usr/bin/env bash
set -euo pipefail
dst=${1:?destination}; mkdir -p "$dst"
export dst
seq -w 1 12 | xargs -P 3 -I{} bash -c '
file=ZECUSDT-1h-2021-$1.zip
test -s "$dst/$file" || curl -fsSL --max-time 12 --max-filesize 150000 "https://data.binance.vision/data/spot/monthly/klines/ZECUSDT/1h/$file" -o "$dst/$file"
' _ {}
