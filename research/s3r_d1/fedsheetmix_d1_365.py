"""Audit components of H.4.1 assets without publishing original levels."""
from datetime import datetime,timedelta
from hashlib import sha256
from pathlib import Path
import json,re
from research.s3r_d1.fedsheetshock_d1_357 import plain,number
PROTOCOL="04165d34af7bcc144d36da708d2464063b3bb3e5"
LABELS={"Total assets":"assets","Securities held outright":"securities","U.S. Treasury securities":"treasury",
        "Federal agency debt securities":"agency","Mortgage-backed securities":"mbs","Loans":"loans",
        "Central bank liquidity swaps":"swaps"}

def sha(b):return sha256(b).hexdigest()

def extract(raw,wed):
    text=raw.decode(errors="replace")
    matches=[]
    for table in re.findall(r"<table\b[^>]*>.*?</table>",text,re.S|re.I):
        p=plain(table)
        if p.startswith("Assets, liabilities, and capital Eliminations from consolidation") and "Total assets" in p:
            matches.append(table)
    if len(matches)!=1:raise ValueError("ambiguous table 5")
    tab=matches[0]
    if f"Wednesday {wed:%b} {wed.day}, {wed:%Y}" not in plain(tab)[:800]:
        raise ValueError("wrong Wednesday")
    out={}
    for row in re.findall(r"<tr\b[^>]*>(.*?)</tr>",tab,re.S|re.I):
        c=[plain(x) for x in re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>",row,re.S|re.I)]
        if not c:continue
        label=re.sub(r" \d+$","",c[0])
        if label not in LABELS:continue
        k=LABELS[label]
        if len(c)!=5 or k in out:raise ValueError("invalid row width or duplicate")
        out[k]=number(c[2])
    if set(out)!=set(LABELS.values()):raise ValueError("missing row")
    check(out)
    return out

def check(x):
    delta=x["treasury"]+x["agency"]+x["mbs"]-x["securities"]
    if abs(delta)>2:raise ValueError("securities decomposition failed")
    if min(x.values())<0 or sum(x[k] for k in ("securities","loans","swaps"))>x["assets"]:
        raise ValueError("invalid disjoint totals")
    return delta

def check_fixture():
    a=dict(assets=100,securities=72,treasury=52,agency=0,mbs=20,loans=11,swaps=4)
    assert check(a)==0
    a["mbs"]+=3
    try:check(a)
    except ValueError:pass
    else:raise AssertionError("decomposition accepted")

def run(root):
    check_fixture()
    audits={k:json.loads((root/f"daily{k}/metrics.json").read_bytes()) for k in (346,357,359)}
    march=audits[357]["pages"].copy()
    assert audits[359]["pages"]["20200319"]["passed"]
    assert march["20200319"]["sha256"]==audits[359]["pages"]["20200319"]["sha256"]
    march["20200319"]=audits[359]["pages"]["20200319"]
    sept={k.replace("-",""):v for k,v in audits[346]["editions"].items()}
    report={}
    for label,index,meta in (("crisis",357,march),("september_2021",346,sept)):
        qualified={};states={}
        for d,j in sorted(meta.items()):
            assert j.get("passed",True)
            f=(root/f"daily{index}/private/{d}.htm"); b=f.read_bytes();assert sha(b)==j["sha256"]
            wed=datetime.fromisoformat(j.get("wednesday") or j["observation_wednesday"])
            p=dict(source=j["source"],sha256=sha(b),date_eligible_utc=(datetime.strptime(d,"%Y%m%d")+timedelta(days=2)).date().isoformat())
            try:
                x=extract(b,wed);qualified[d]=x;p.update(passed=True,securities_residual_usd_millions=check(x))
            except ValueError as e:p.update(passed=False,reason=str(e))
            states[d]=p
        first,last=min(meta),max(meta);out=dict(pages=states,n=len(qualified))
        if first in qualified and last in qualified:
            a,b=qualified[first],qualified[last]; keys=("securities","loans","swaps")
            overall=b["assets"]-a["assets"]
            d={k:b[k]-a[k] for k in keys}
            d["remainder"]=overall-sum(d.values())
            out["asset_change_relative"]=b["assets"]/a["assets"]-1
            if overall:
                out["fraction_of_asset_variation"]={k:v/overall for k,v in d.items()}
            out["share_of_assets_points"]={k:100*(b[k]/b["assets"]-a[k]/a["assets"]) for k in keys}
        report[label]=out
    return dict(cycle="D1-365",fit=False,protocol=PROTOCOL,cohorts=report,implementation_sha256=sha(Path(__file__).read_bytes()))

if __name__=="__main__":
    print(json.dumps(run(Path(".")),indent=2,sort_keys=True))
