#!/usr/bin/env bash
set -u
out=${1:?output directory}
mkdir -p "$out"
while read -r tag suffix; do
  (curl -sSL --max-time 12 -o "$out/$tag.xlsx" -w '%{http_code} %{content_type} %{size_download}\n' "https://www.oenb.at/dam/jcr:$suffix" > "$out/$tag.status") &
done <<'URLS'
kw21 4e4afc2c-cbb6-4a32-80b0-ed5b782f7764/daten_bip-indikator_KW21.xlsx
kw22 a27d277c-1230-4b2a-bee5-e2cbe84ba2f2/daten_bip-indikator_KW22.xlsx
kw23 959eae91-12b4-4ca6-8ba2-1694ae0c6bdb/daten_bip-indikator_kw23.xlsx
kw24 f66ee6e8-394e-44b1-8efc-cb62bc8a735a/daten_bip-indikator_kw24.xlsx
kw25 a66b02ad-62e5-4491-8f69-d6bb5013a0b9/daten_bip-indikator_KW25.xlsx
URLS
wait
