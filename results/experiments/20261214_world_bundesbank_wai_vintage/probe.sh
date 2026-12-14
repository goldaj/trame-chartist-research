set -eu
d="$1"
key='W.DE.Y.WAI.A2N400000.A.N.R00.A'
base="https://api.statistiken.bundesbank.de/rest/data/BBDE1/$key?startPeriod=2020-W21&endPeriod=2021-W51&format=sdmx_csv"
for k in current limited; do
 url="$base"
 if [ "$k" = limited ]; then url="$url&startVintage=2020-05-01&endVintage=2021-12-31"; fi
 curl -sS -L --max-time 12 -o "$d/$k" -w "$k %{http_code} %{content_type}\n" "$url" || true
done
