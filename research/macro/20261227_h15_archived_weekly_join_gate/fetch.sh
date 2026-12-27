#!/bin/bash
set -u
root="$1";export root
printf '%s\n' 20150105 20150406 20150706 20151005 20160104 20160404 20160705 20161003 | xargs -P2 -I{} bash -c 'd="$1"; curl --silent --show-error --fail --connect-timeout 10 --max-time 10 "https://www.federalreserve.gov/releases/h15/$d/" -o "$root/$d.html.part" && mv "$root/$d.html.part" "$root/$d.html" && echo "$d OK" || echo "$d FAIL"' _ {}
