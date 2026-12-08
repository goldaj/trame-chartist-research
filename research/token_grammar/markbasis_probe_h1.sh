#!/usr/bin/env bash
# Four bounded public archive requests; no orders or account access.
set -u
root="$1"
mkdir -p "$root"
base=https://data.binance.vision/data/futures/um/monthly
for k in markPriceKlines indexPriceKlines; do
  for ext in zip zip.CHECKSUM; do
    (
      f="$root/$k.$ext"
      if curl -fsS --max-time 12 --max-filesize 500000 "$base/$k/BTCUSDT/1h/BTCUSDT-1h-2020-11.$ext" -o "$f.partial"; then
        mv "$f.partial" "$f"
      fi
    ) &
  done
done
wait
for k in markPriceKlines indexPriceKlines; do
  if [[ ! -s "$root/$k.zip" || ! -s "$root/$k.zip.CHECKSUM" ]]; then
    printf '%s\t%s\n' "$k" "missing; no qualification"
    continue
  fi
  actual="$(sha256sum "$root/$k.zip" | cut -d' ' -f1)"
  read -r expected name < "$root/$k.zip.CHECKSUM"
  [[ "$actual" == "$expected" && "${name#\*}" == BTCUSDT-1h-2020-11.zip ]] || exit 1
  printf '%s\t%s\n' "$k" "$actual"
done
