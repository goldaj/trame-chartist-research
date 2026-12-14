set -eu
d="$1"
for spec in 'launch https://www.oenb.at/Presse/20200514.html' 'current https://www.oenb.at/Presse/Pressearchiv/2020/20200514.html' 'portal https://www.oenb.at/Publikationen/corona.html' 'launchArchive https://web.archive.org/cdx/search/cdx?url=www.oenb.at%2FPresse%2F20200514.html&from=2020&to=2021&filter=statuscode%3A200&output=json' 'portalArchive https://web.archive.org/cdx/search/cdx?url=www.oenb.at%2FPublikationen%2Fcorona.html&from=2020&to=2021&filter=statuscode%3A200&output=json'; do
 set -- $spec
 curl -LsS --max-time 8 -o "$d/$1" -w "$1 %{http_code} %{url_effective} %{size_download}\n" "$2" || true
done
