"""Collect bounded CPI release prefixes and extract headline and embargo only."""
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

from research.s3r_exotic.printtime_h1_225 import PIN as DATE_PIN

ARCHIVE="https://www.bls.gov/news.release/archives/"
PREFIX=98304
CPI=r"The Consumer Price Index for All Urban Consumers\s*\(CPI-U\)\s+"
NUMBER=r"(\d+(?:\.\d+)?)\s+percent"
POS=("increased","rose","advanced")
NEG=("decreased","declined","fell","dropped")
PATTERN=re.compile(CPI+r"(?:(?P<direction>"+'|'.join(POS+NEG)+r")\s+"+NUMBER+r"|(?P<flat>was unchanged|remained unchanged|was flat|did not change))",re.I)
EMBARGO=re.compile(r"embargoed until\s+(\d{1,2}:\d{2})\s*a\.m\.\s*\((ET|EST|EDT)\)\s+([A-Za-z]+\s+\d{1,2},\s+\d{4})",re.I)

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
    m=PATTERN.search(start)
    if not m or "seasonally adjusted" not in start[m.end():m.end()+300]:
        return None,"ambiguous or missing seasonally adjusted headline"
    if re.search(r"reissu(?:ed|ance)|correct(?:s|ing|ed|ion)\b",start[:m.start()],re.I):
        return None,"archive flags correction before headline"
    value=0. if m["flat"] else float(m[2])*(-1. if m["direction"].lower() in NEG else 1.)
    return dict(day=day,time_et=mark[1].zfill(5),headline_pct=value),None

def main(folder,fetch):
    raw=(folder/"cpi-dates-2017-2021.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest()==DATE_PIN
    ds=json.loads(raw)
    def row(day):
        name="cpi_"+datetime.fromisoformat(day).strftime("%m%d%Y")+".htm"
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
    (folder/"cpi-headline-2017-2021.json").write_bytes(out)
    print("qualified",len(result["rows"]),"rejected",result["rejected"],"sha256",hashlib.sha256(out).hexdigest())

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    main(a.private,a.fetch)
