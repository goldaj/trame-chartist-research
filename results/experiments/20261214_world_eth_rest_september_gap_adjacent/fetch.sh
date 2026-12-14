#!/bin/sh
set -u
base=https://data-api.binance.vision/api/v3/klines
dest=${1:-.}
for key in '2019-09-24 2019-09-26 48' '2019-09-26 2019-09-28 48'; do
  set -- $key; tag=$1; a="$(date -u -d "$1" +%s)000"; b="$(( $(date -u -d "$2" +%s)*1000-1 ))"; n=$3
  stamp=$(curl -fsS --max-time 8 -w '%{http_code} %{size_download}' "$base?symbol=ETHUSDT&interval=1h&limit=$n&startTime=$a&endTime=$b" -o "$dest/$tag.partial")
  err=$?
  printf '%s %s %s\n' "$tag" "$err" "$stamp"
  [ "$err" = "0" ] && mv "$dest/$tag.partial" "$dest/$tag.json"
done
exit 0
