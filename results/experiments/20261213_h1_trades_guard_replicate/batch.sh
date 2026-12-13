#!/bin/sh
set -eu
d=${1:-2021-11-01}
case "$d" in 2021-11-01|2021-11-08|2021-11-22) ;; *) exit 2;; esac
f=BTCUSDT-trades-$d.zip
u=https://data.binance.vision/data/spot/daily/trades/BTCUSDT/$f
remaining=4
for day in 01 08 22; do
 name=BTCUSDT-trades-2021-11-$day.zip
 if [ ! -f "$name.CHECKSUM" ]; then
   status=$(curl -fSs --max-time 12 --max-filesize 1024 -o "$name.check.tmp" -w '%{http_code}'      "https://data.binance.vision/data/spot/daily/trades/BTCUSDT/$name.CHECKSUM")
   [ "$status" = 200 ]; awk -v file="$name" '
      NR==1 && NF==2 && length($1)==64 && $1 ~ /^[0-9a-f]+$/ && $2==file { print $1 "  " $2; ok=1 }
      END { if (!ok || NR!=1) exit 1 }
   ' "$name.check.tmp" > "$name.sha.tmp"
   mv "$name.sha.tmp" "$name.CHECKSUM"
   remaining=$((remaining-1))
 fi
done
if [ -f "$f" ]; then sha256sum -c "$f.CHECKSUM"; exit 0; fi
touch "$f.part"
while [ "$remaining" -gt 0 ]; do
 s=$(wc -c < "$f.part"); e=$((s+1048575))
 if [ -f "$f.size" ]; then
   total=$(cat "$f.size")
   if [ "$s" -ge "$total" ]; then break; fi
   if [ "$e" -ge "$total" ]; then e=$((total-1)); fi
 fi
 curl -fSs --max-time 12 --max-filesize "$((e-s+1))" -D range.h -H 'Accept-Encoding: identity' -r "$s-$e" -o range.bin "$u"
 test "$(awk '/^HTTP\//{status=$2} END{print status}' range.h)" = 206
 IFS=" " read -r a b n <<EOF
$(tr -d '\r' < range.h | awk 'tolower($1)=="content-range:" && tolower($2)=="bytes" {split($3,v,"[-/]"); if (v[1]~/^[0-9]+$/ && v[2]~/^[0-9]+$/ && v[3]~/^[0-9]+$/) {r=v[1] " " v[2] " " v[3]; k++}} END {if(k==1) print r;else exit 1}')
EOF
 test "$a" -eq "$s" && test "$b" -eq "$e" && test "$n" -gt "$b"
 if [ -f "$f.size" ]; then test "$n" -eq "$total"; else printf '%s\n' "$n" > "$f.size"; fi
 test "$(wc -c < range.bin)" -eq "$((b-a+1))"
 cat range.bin >> "$f.part"
 printf '%s %s %s %s\n' "$d" "$s" "$e" "$n"
 remaining=$((remaining-1))
done
total=$(cat "$f.size")
if [ "$(wc -c < "$f.part")" -eq "$total" ]; then
 awk -v name="$f.part" '{print $1 "  " name}' "$f.CHECKSUM" | sha256sum -c -
 mv "$f.part" "$f"
fi
