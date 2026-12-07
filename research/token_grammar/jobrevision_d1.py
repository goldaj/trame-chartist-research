"""Small BLS same-month announcement/revision cross-check."""
import argparse
from datetime import datetime
from hashlib import sha256
import html,json,re
from pathlib import Path
from research.s3r_exotic.workprint_source import parse,EMBARGO,ARCHIVE
from research.token_grammar.jobseam_h1 import times

PROTOCOL="3309bf7974d73edb45042287e7a66c731420696f"
DAYS=("2018-09-07","2018-10-05")
REV=re.compile(r"\b(?:for\s+)?(?P<month>[A-Za-z]+)\s+was revised (?:up |down )?from\s+(?P<from>[+-][\d,]+)\s+to\s+(?P<to>[+-][\d,]+)",re.I)

def month(data,name):
    x=[m for m in REV.finditer(data) if m["month"].lower()==name.lower()]
    if len(x)!=1:return None
    return [int(x[0][k].replace(",","")) for k in ("from","to")]

def check():
    fixture="July was revised down from -1,000 to -2,000, and August was revised up from +1,000 to +1,500"
    assert month(fixture,"August")==[1000,1500]
    assert month(fixture,"July")==[-1000,-2000]
    assert month(fixture,"March") is None
    return 3

def run(root):
    checks=check()
    out={};docs={}
    for day in DAYS:
        name="empsit_"+datetime.fromisoformat(day).strftime("%m%d%Y")+".htm"
        file=root/(name+".prefix")
        if not file.exists():out[day]=dict(rejection="missing bounded prefix");continue
        raw=file.read_bytes();assert 0<len(raw)<=98304
        text=" ".join(html.unescape(re.sub(r"<[^>]+>"," ",raw.decode("utf8","replace"))).split())
        a,why=parse(raw,day)
        z=out[day]=dict(source=ARCHIVE+name,sha256=sha256(raw).hexdigest(),
                        bytes=len(raw),headline_guard_passed=a is not None,rejection=why)
        if a is not None:
            e=EMBARGO.search(text)
            when,*_=times(day,e[1],e[2])
            z["stated_embargo_utc"]=when.isoformat()
            docs[day]=(a,text[e.end():])
    r=dict(protocol=PROTOCOL,btc_fit=False,fixture_assertions=checks,archive=out)
    if len(docs)==2:
        first=docs[DAYS[0]][0]["payroll"]
        x=month(docs[DAYS[1]][1],"August")
        same=x is not None and x[0]==first
        r["reconciliation"]=dict(observation_month="2018-08",predecessor_exact_match=same)
        if same and first:
            r["reconciliation"]["same_month_revision_relative_pct"]=100*(x[1]-first)/abs(first)
    return r

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    print(json.dumps(run(p.parse_args().private),indent=2,sort_keys=True))
