"""Inspect aggregate timestamp coverage of the official public rolling RSS."""
from urllib.request import urlopen, Request
from xml.etree import ElementTree as E
from email.utils import parsedate_to_datetime
from collections import Counter
import json

u="https://www.treasurydirect.gov/TA_WS/securities/auctioned/rss"
q=Request(u,headers={"Accept":"application/rss+xml, application/xml;q=0.9, text/xml;q=0.8"})
with urlopen(q,timeout=10) as f:
    b=f.read(2_000_001)
    status=f.status
    mime=f.headers.get("Content-Type")
assert len(b)<=2_000_000
r=E.fromstring(b)
items=r.findall("./channel/item")
c=Counter()
missing=0
for i in items:
    try:
        c[parsedate_to_datetime(i.findtext("pubDate")).year]+=1
    except (ValueError,TypeError):
        missing+=1
print(json.dumps(dict(status=status,type=mime,n=len(items),rss_item_years=dict(c),
                      missing_or_bad_pubdate=missing,last_build_date=r.findtext("./channel/lastBuildDate")),sort_keys=True))
