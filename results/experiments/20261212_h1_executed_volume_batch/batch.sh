set -eu
f=BTCUSDT-trades-2021-11-15.zip
u=https://data.binance.vision/data/spot/daily/trades/BTCUSDT/$f
total=19484535
for n in 1 2 3 4; do
 start=$(wc -c < "$f.part")
 test "$start" -ge 2415660
 test "$start" -lt "$total" || break
 end=$((start+1048575))
 if [ "$end" -ge "$total" ]; then end=$((total-1)); fi
 size=$((end-start+1))
 curl -fSs --max-time 12 --max-filesize "$size" -D range.h -H 'Accept-Encoding: identity' -r "$start-$end" -o range.bin "$u"
 test "$(awk '/^HTTP\//{status=$2} END{print status}' range.h)" = 206
 tr -d '\r' < range.h | grep -iq "^content-range: bytes $start-$end/$total$"
 test "$(wc -c < range.bin)" -eq "$size"
 cat range.bin >> "$f.part"
 printf '%s %s\n' "$start" "$end"
done
wc -c "$f.part"
if [ "$(wc -c < "$f.part")" -eq "$total" ]; then
 printf '%s  %s\n' 5f13993f85d76c1c37b12898b4d77adae43842296a0e283ffc6cd78aa53b6455 "$f.part" | sha256sum -c
 mv "$f.part" "$f"
fi
