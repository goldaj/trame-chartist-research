#!/bin/bash
set -u
root="$1"
export root
seq 2003 2021 | xargs -P4 -I{} bash -c 'y="$1"; curl --silent --show-error --fail --connect-timeout 10 --max-time 10 "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value=$y" -o "$root/$y.xml.part" && mv "$root/$y.xml.part" "$root/$y.xml" && echo "$y OK" || echo "$y FAIL"' _ {}
