"""Audit HTTP archive dates without treating a cache or modification as publication."""
from email.utils import parsedate_to_datetime
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
from hashlib import sha256
from pathlib import Path
import json,re
from research.s3r_d1.eiaoilclock_d1_368 import clean
PROTOCOL="21f0e8726d45b11342a6e6dc73cc4cc9d75f51c5"
ROOT="https://www.eia.gov/petroleum/supply/weekly/archive/"
DATES=("2017_09_07","2018_09_06","2019_09_05","2020_09_10")
ET=ZoneInfo("America/New_York")

def digest(x):return sha256(x).hexdigest()

def select(h):
    rows=re.split(r"\r?\n\r?\n",h.strip())
    final=next((x for x in reversed(rows) if x.startswith("HTTP/")),"")
    def field(name):
        x=re.search(r"^"+name+r":\s*(.*?)\r?$",final,re.M|re.I)
        return parsedate_to_datetime(x[1]) if x else None
    return field("Last-Modified"),field("Date")

def check():
    prior='HTTP/1.1 200 Connection established\r\nDate: Tue, 01 Jan 2008 00:00:00 GMT\r\n\r\n'
    s=prior+'HTTP/2 200 OK\r\nDate: Fri, 08 Sep 2017 01:00:00 GMT\r\nLast-Modified: Thu, 07 Sep 2017 17:00:00 GMT\r\n\r\n'
    m,d=select(s)
    assert m.astimezone(ET).date().isoformat()=="2017-09-07" and d.year==2017 and m!=d
    assert select("HTTP/2 200 OK\r\n")[0] is None

def run(root):
    check();pages={}
    for d in DATES:
        pub=datetime.strptime(d,"%Y_%m_%d").date()
        assert pub.weekday()==3
        obs=pub-timedelta(days=6); assert obs.weekday()==4
        url=f"{ROOT}{pub.year}/{d}/wpsr_{d}.php"
        p=root/f"{d}.html";b=p.read_bytes() if p.exists() else b""
        h=(root/f"{d}.headers").read_bytes()
        meta=(root/f"{d}.http").read_text().split()
        mod,req=select(h.decode("latin1"))
        s=clean(b.decode(errors="replace"))
        def fmt(d):return f"{d:%B} {d.day}, {d:%Y}"
        matched=bool(meta and meta[0]=="200" and meta[-1]==url and 0<len(b)<=524288 and
            f"Data for week ending {fmt(obs)}" in s and f"Release Date: {fmt(pub)}" in s)
        page=dict(url=url,fetch_status=meta[0] if meta else None,sha256=digest(b),headers_sha256=digest(h),
                  bytes=len(b),published_header_verified=matched,expected_release_date=pub.isoformat(),
                  expected_observed_week_end=obs.isoformat(),vs_wednesday_days=(pub-obs).days-5 if matched else None,
                  last_modified_utc=mod.isoformat() if mod else None,http_date_utc=req.isoformat() if req else None,
                  same_et_day_as_publication=(mod.astimezone(ET).date()==pub) if mod and matched else None,
                  first_release_time_verified=False,
                  official_table1_csv_link=bool(re.search(r'href=["\']csv/table1.csv["\']',b.decode(errors="replace"),re.I)) if matched else None)
        pages[d]=page
    return dict(cycle="H1-455",protocol=PROTOCOL,fit=False,editions=pages,
                implementation_sha256=digest(Path(__file__).read_bytes()))
if __name__=="__main__":
    print(json.dumps(run(Path("exotic455/private")),indent=2,sort_keys=True))
