"""Audit dated original TFF report editions; never infer a first-release minute."""
import argparse
from collections import Counter, defaultdict
from datetime import date, datetime
from hashlib import sha256
import html
import json
from pathlib import Path
import re
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from research.s3r_exotic.cftcclock_h1_251 import PIN, parse

PROTOCOL="ca0494bd9ab9fa28741f96c90c0250e56b5916e6"
LIMIT=160*1024
BASE="https://www.cftc.gov/sites/default/files/files/dea/cotarchives/"
MONTH=(r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"
       r"\s+[0-9]{1,2},\s+[0-9]{4}")
OPEN=r"CFTC\s+Code\s+#133741\s+Open Interest is\s+([0-9,]+)"
FORMAT=r"Traders in Financial Futures\s*-\s*Futures Only Positions as of\s+("+MONTH+")"


def wire_date(text):
    return datetime.strptime(" ".join(text.split()),"%B %d, %Y").date()


def source_url(day):
    return f"{BASE}{day.year}/futures/financial_lf{day:%m%d%y}.htm"


def inspect(blob,day,expected):
    text=html.unescape(re.sub(r"<[^>]{1,500}>"," ",blob.decode("windows-1252",errors="replace")))
    found=re.findall(FORMAT,text)
    if not found or set(map(wire_date,found))!={day}:
        raise ValueError("report_date_or_type")
    upd=re.findall(r"\bUpdated\s+("+MONTH+")",text)
    if len(upd)!=1:
        raise ValueError("footer_missing_or_ambiguous")
    revision=wire_date(upd[0])
    if revision<day:
        raise ValueError("date_inverted")
    rows=list(re.finditer(OPEN,text))
    if len(rows)!=1:
        raise ValueError("contract_missing_or_ambiguous")
    row=rows[0]
    fields=re.match(r"\s*Positions\s*([0-9,\s]+?)\s*Changes from:",text[row.end():])
    if not fields:
        raise ValueError("positions_missing")
    cols=fields[1].split()
    if len(cols)!=14:
        raise ValueError("positions_count")
    actual=tuple(int(v.replace(",","")) for v in (row[1],cols[6],cols[7]))
    if expected!=actual:
        raise ValueError("positions_differ")
    return revision


def checked(blob,day,expected):
    try:
        edited=inspect(blob,day,expected)
    except ValueError as e:
        return dict(status=str(e),sha256=sha256(blob).hexdigest(),bytes=len(blob))
    return dict(status="matched" if edited.year<2022 else "after_cutoff",
                edited=edited.isoformat(),gap_days=(edited-day).days,sha256=sha256(blob).hexdigest(),bytes=len(blob))


def check():
    d=date(2018,4,10)
    txt=("Traders in Financial Futures - Futures Only Positions as of April 10, 2018\n"
         "CFTC Code #133741   Open Interest is 1,702\nPositions\n"
         "0 0 0 0 0 0 902 1108 0 0 0 0 0 0\nChanges from: April 3, 2018\nUpdated April 13, 2018").encode()
    assert checked(txt,d,(1702,902,1108))["gap_days"]==3
    for blob,expected,reason in (
        (txt,d.replace(day=17),"report_date_or_type"),
        (txt.replace(b"#133741",b"#123456"),d,"contract_missing_or_ambiguous"),
        (txt+b"\nUpdated April 14, 2018",d,"footer_missing_or_ambiguous"),
    ):
        assert checked(blob,expected,(1702,902,1108))["status"]==reason
    assert checked(txt,d,(1702,901,1108))["status"]=="positions_differ"


def sample(tape):
    q=defaultdict(list)
    for d in tape: q[(d.year,(d.month-1)//3)].append(d)
    return sorted({v[i] for v in q.values() for i in (0,-1)}
                  | {date.fromisoformat(d) for d in ("2018-12-24","2019-01-08","2020-11-24")})


def read_page(day,folder,fetch):
    base=folder/day.isoformat()
    raw=base.with_suffix(".htm")
    err=base.with_suffix(".json")
    if raw.exists(): return raw.read_bytes()
    if err.exists(): return json.loads(err.read_text())
    if not fetch: raise FileNotFoundError(day)
    url=source_url(day)
    try:
        with urlopen(Request(url,headers={"User-Agent":"TRAME-historical-research/1"}),timeout=5) as f:
            if f.geturl()!=url or f.status!=200: raise ValueError("unexpected_http_origin")
            body=f.read(LIMIT+1)
        if len(body)>LIMIT: raise ValueError("byte_ceiling")
        raw.write_bytes(body)
        return body
    except HTTPError as e:
        issue={"status":f"http_{e.code}"}
    except (TimeoutError,URLError):
        issue={"status":"network_error"}
    except ValueError as e:
        issue={"status":str(e)}
    err.write_text(json.dumps(issue)+"\n")
    return issue


def run(ep,cache,out,fetch):
    check()
    tape=parse(ep.read_bytes())
    days=sample(tape)
    cache.mkdir(parents=True,exist_ok=True)
    records=[]
    denied=False
    for d in days:
        if denied:
            result={"status":"not_requested_after_denial"}
        else:
            body=read_page(d,cache,fetch)
            result=checked(body,d,tape[d]) if isinstance(body,bytes) else body
            denied=result["status"] in ("http_403","http_429")
        records.append(dict(as_of=d.isoformat(),url=source_url(d),**result))
    summary=dict(protocol=PROTOCOL,upstream_sha256=PIN,qualified_from_sample=sum(r["status"]=="matched" for r in records),
                 status_counts=dict(Counter(r["status"] for r in records)),n_candidates=len(days),
                 gap_days_histogram=dict(Counter(r["gap_days"] for r in records if r["status"]=="matched")),
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 binary_cached=sum(r.get("bytes",0) for r in records),trained=False,
                 historical_first_release_minute_confirmed=0,records=records)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n")
    print(json.dumps({k:v for k,v in summary.items() if k!="records"},sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--cache",type=Path,default=Path("cotfoot_sources"))
    p.add_argument("--input",type=Path,default=Path("cot_sources/cme_133741_pre2022.json"))
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    run(a.input,a.cache,a.out,a.fetch)
