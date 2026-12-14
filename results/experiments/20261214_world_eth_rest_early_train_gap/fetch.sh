#!/bin/sh
set -u
base=https://data-api.binance.vision/api/v3/klines
dest=${1:-.}
for key in '2019-08-01 1564617600000 1567295999999 744' '2019-09-01 1567296000000 1569887999999 720'; do
  set -- $key; tag=$1; a=$2; b=$3; n=$4
  stamp=$(curl -fsS --max-time 8 -w '%{http_code} %{size_download}' "$base?symbol=ETHUSDT&interval=1h&limit=$n&startTime=$a&endTime=$b" -o "$dest/$tag.partial")
  err=$?
  printf '%s %s %s\n' "$tag" "$err" "$stamp"
  [ "$err" = "0" ] && mv "$dest/$tag.partial" "$dest/$tag.json"
done
exit 0
