#!/usr/bin/env bash
set -u
base=https://data.binance.vision/data/spot/monthly/klines/ETHUSDT/1h
for mo in 06 07 08 09; do
 f=ETHUSDT-1h-2019-${mo}.zip
 for n in "$f" "$f.CHECKSUM"; do
  curl -fSsL --retry 0 --max-time 5 "$base/$n" -o "$n.part"
  ret=$?
  printf '%s exit=%s\n' "$n" "$ret"
  if [[ "$ret" == 0 ]]; then mv "$n.part" "$n"; fi
 done
done
