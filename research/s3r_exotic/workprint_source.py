"""Collect bounded BLS employment releases and extract two headline facts."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from zoneinfo import ZoneInfo
import hashlib
import html
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen



ARCHIVE="https://www.bls.gov/news.release/archives/"
PREFIX=98304
PAY=re.compile(r"total nonfarm payroll employment (?:(rose|increased|grew|fell|declined|decreased|dropped|edged up|edged down)(?: sharply)? by ([0-9][0-9,]+)|(?:changed little|was little changed)(?: in [A-Za-z]+)? \(([+-][0-9][0-9,]+)\))",re.I)
RATE=re.compile(r"the unemployment rate (?:(?:[^.;]|(?<=\d)\.(?=\d)){0,80}?)\b(?:at|to|was) (\d+(?:\.\d+)?) percent",re.I)
DATES_URL="https://www.bls.gov/bls/news-release/empsit.htm"
DATES_PIN="5e06c215245c2d1791c21eed5f951d4a0ed63a153a25864af001e7e2850806d8"
INDEX_PIN="9d0d07e9d76121e5f88b97afa72692ad8c123202a533d23d89267300578420ec"

def date_index(raw):
    assert len(raw)==132276 and hashlib.sha256(raw).hexdigest()==INDEX_PIN
    ds=sorted({datetime.strptime(x,"%m%d%Y").date().isoformat()
               for x in re.findall(r'archives/empsit_([0-9]{8})\.htm',raw.decode(),flags=re.I)
               if "2017"<=x[4:]<"2022"})
    return (json.dumps(ds,indent=2)+"\n").encode()

EMBARGO=re.compile(r"embargoed until\s+(?:USDL-[0-9-]+\s+)?(\d{1,2}:\d{2})\s*a\.m\.\s*\((ET|EST|EDT)\)\s+(?:[A-Za-z]+,\s+)?([A-Za-z]+\s+\d{1,2},\s+\d{4})",re.I)

def parse(raw,day):
    s=re.sub(r"<[^>]+>"," ",raw.decode("utf-8","replace"))
    s=re.sub(r"\s+"," ",html.unescape(s))
    mark=EMBARGO.search(s)
    if not mark or datetime.strptime(mark[3],"%B %d, %Y").date().isoformat()!=day:
        return None,"unverified embargo date or time"
    local=datetime.fromisoformat(day+"T"+mark[1].zfill(5)).replace(tzinfo=ZoneInfo("America/New_York"))
    if mark[2]!="ET" and mark[2]!=local.tzname():
        return None,"explicit time-zone label disagrees with local calendar"
    start=s[mark.end():mark.end()+2400]
    m=PAY.search(start)
    if not m:
        return None,"unverified payroll headline"
    if re.search(r"reissu(?:ed|ance)|correct(?:s|ing|ed|ion)\b",start[:m.start()],re.I):
        return None,"archive flags correction before headline"
    lo=max(0,m.start()-160)
    lead=start[lo:m.end()+220].split("the U.S. Bureau of Labor Statistics reported today")[0]
    rate=RATE.search(lead)
    if not rate:
        return None,"unverified unemployment headline"
    value=int(m[3].replace(",","")) if m[3] else int(m[2].replace(",",""))*(-1 if m[1].lower() in ("fell","declined","decreased","dropped","edged down") else 1)
    return dict(day=day,time_et=mark[1].zfill(5),payroll=value,unemployment_pct=float(rate[1])),None


def main(folder,fetch):
    raw=(folder/"empsit-dates-2017-2021.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest()==DATES_PIN
    ds=json.loads(raw)
    def row(day):
        name="empsit_"+datetime.fromisoformat(day).strftime("%m%d%Y")+".htm"
        path=folder/(name+".prefix")
        try:
            if not path.exists():
                if not fetch:
                    return None,dict(day=day,why="missing prefix")
                with urlopen(Request(ARCHIVE+name,headers={"User-Agent":"TRAME-historical-research/1","Range":"bytes=0-98303"}),timeout=7) as f:
                    assert f.geturl()==ARCHIVE+name and f.status in (200,206)
                    path.write_bytes(f.read(PREFIX))
            raw=path.read_bytes()
            assert 0<len(raw)<=PREFIX
            v,why=parse(raw,day)
            if v is None:
                return None,dict(day=day,why=why)
            return {**v,"source":ARCHIVE+name,"prefix_bytes":len(raw),"prefix_sha256":hashlib.sha256(raw).hexdigest()},None
        except (OSError,ValueError,AssertionError) as e:
            return None,dict(day=day,why=type(e).__name__)
    with ThreadPoolExecutor(max_workers=6) as pool:
        data=list(pool.map(row,ds))
    result=dict(rows=[v for v,_ in data if v is not None],rejected=[w for _,w in data if w is not None])
    out=(json.dumps(result,indent=2,sort_keys=True)+"\n").encode()
    (folder/"employment-headline-2017-2021.json").write_bytes(out)
    print("qualified",len(result["rows"]),"rejected",result["rejected"],"sha256",hashlib.sha256(out).hexdigest())

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    main(a.private,a.fetch)
