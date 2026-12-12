set -eu
f=BTCUSDT-trades-2021-11-15.zip
u=https://data.binance.vision/data/spot/daily/trades/BTCUSDT/$f
test "$(wc -c < "$f.part")" -eq 1367084
curl -fSs --max-time 12 --max-filesize 1048576 -D range.h -H 'Accept-Encoding: identity' -r 1367084-2415659 -o range.bin "$u"
grep -Eq '^HTTP/.+ 206( |$)' range.h
tr -d '\r' < range.h | grep -iq '^content-range: bytes 1367084-2415659/19484535$'
test "$(wc -c < range.bin)" -eq 1048576
cat range.bin >> "$f.part"
wc -c "$f.part"
