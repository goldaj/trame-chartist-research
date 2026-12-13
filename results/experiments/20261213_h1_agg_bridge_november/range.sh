#!/bin/bash
set -euo pipefail
f=BTCUSDT-aggTrades-2021-11-01.zip
u=https://data.binance.vision/data/spot/daily/aggTrades/BTCUSDT/$f
n=$1
[[ $n =~ ^[1-4]$ ]]
awk -v file="$f" 'NR==1 && NF==2 && length($1)==64 && $1~/^[0-9a-f]+$/ && $2==file {ok=1} END{if(!ok||NR!=1)exit 1}' "$f.CHECKSUM"
if [ -f "$f" ]; then sha256sum -c "$f.CHECKSUM"; exit 0; fi
touch "$f.part"
while ((n>0)); do
    s=$(wc -c <"$f.part")
    e=$((s+1048575))
    if [ -f "$f.size" ]; then
        total=$(cat "$f.size"); ((s>=total)) && break
        ((e>=total)) && e=$((total-1))
    fi
    curl -fSs --max-time 12 --max-filesize "$((e-s+1))" -D range.h -H 'Accept-Encoding: identity' -r "$s-$e" -o range.bin "$u"
    test "$(awk '/^HTTP\//{status=$2} END{print status}' range.h)" = 206
    read -r a b total < <(tr -d '\r' < range.h | awk 'tolower($1)=="content-range:" && tolower($2)=="bytes" {split($3,v,"[-/]"); if (v[1]~/^[0-9]+$/ && v[2]~/^[0-9]+$/ && v[3]~/^[0-9]+$/) {r=v[1] " " v[2] " " v[3]; k++}} END {if(k==1) print r;else exit 1}')
    [[ $a -eq $s && $b -eq $e && $total -gt $b && $total -le 50331648 ]]
    if [ -f "$f.size" ]; then
      test "$(cat "$f.size")" -eq "$total"
    else
      printf '%s\n' "$total" >"$f.size"
    fi
    test "$(wc -c < range.bin)" -eq "$((b-a+1))"
    cat range.bin >>"$f.part"
    printf 'bytes %s–%s / %s\n' "$s" "$e" "$total"
    n=$((n-1))
done
if [ "$(wc -c < "$f.part")" -eq "$(cat "$f.size")" ]; then
    awk -v file="$f.part" '{print $1 "  " file}' "$f.CHECKSUM" | sha256sum -c -
    mv "$f.part" "$f"
fi
