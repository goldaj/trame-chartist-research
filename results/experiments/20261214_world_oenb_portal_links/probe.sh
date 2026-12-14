set -eu
d="$1"
for t in 20200626093023 20210128093539; do
 curl -LsS --max-time 22 -o "$d/$t.html" -w "$t %{http_code} %{url_effective} %{size_download}\n" "https://web.archive.org/web/$t/https://www.oenb.at/Publikationen/corona.html" || true
done
