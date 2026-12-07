"""Small historically dated financial-conditions lookup."""
import argparse,csv,io,json,math
from datetime import date
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlencode
from research.token_grammar.dealerstamp_d1 import acquire

PROTOCOL="e57ebf4f5b3f7796dcaf6ae328b8c270d675572a"
BASE="https://alfred.stlouisfed.org/graph/alfredgraph.csv?"
V=("2020-03-18","2020-03-25")
START="2020-03-01";END="2020-03-20"

def parse(body,d):
    r=csv.DictReader(io.StringIO(body.decode("utf-8-sig")))
    want={"NFCI_"+d.replace("-",""),"NFCI_"+d}
    assert r.fieldnames and len(r.fieldnames)==2 and r.fieldnames[1] in want
    assert r.fieldnames[0].lower() in ("date","observation_date")
    obs={}
    for row in r:
        k=row[r.fieldnames[0]]
        v=row[r.fieldnames[1]]
        assert START<=k<=END and date.fromisoformat(k).weekday()==4
        if v in ("","."):continue
        assert k<d and k not in obs
        val=float(v);assert math.isfinite(val)
        obs[k]=val
    assert obs
    return obs

def check():
    good=b"observation_date,NFCI_20200318\n2020-03-13,-0.25\n"
    assert len(parse(good,V[0]))==1
    for bad,d in [(good,V[1]),(good+b"2020-03-13,-0.5\n",V[0])]:
        try:parse(bad,d)
        except AssertionError:pass
        else:raise AssertionError("invalid input accepted")
    return 3

def run(root,fetch):
    passed=check()
    root.mkdir(exist_ok=True,parents=True)
    rep={};vals={}
    for d in V:
        pm=root/(d+".meta"); pb=root/(d+".body")
        if fetch and not pm.exists():
            u=BASE+urlencode(dict(id="NFCI",cosd=START,coed=END,vintage_date=d))
            pm.write_text(json.dumps(acquire(u,pb,65536)))
        z=rep[d]=json.loads(pm.read_text())
        if z.get("status")==200 and pb.exists():
            b=pb.read_bytes();z.update(bytes=len(b),source_sha256=sha256(b).hexdigest())
            try:
                obs=parse(b,d);vals[d]=obs;z.update(dates=sorted(obs),n=len(obs))
            except (ValueError,TypeError,AssertionError) as e:
                z["qualification_error"]=type(e).__name__
                if b and len(b.splitlines()[0])<=120:
                    first=b.splitlines()[0].decode("utf-8",errors="replace")
                    if "," in first and "<" not in first:z["observed_columns"]=first.split(",")
    out=dict(protocol=PROTOCOL,btc_fit=False,fixture_assertions=passed,vintages=rep)
    if len(vals)==2:
        a,b=[vals[d] for d in V]
        out["new_dates"]=sorted(b.keys()-a.keys())
        out["revisions_index_units"]={d:round(b[d]-a[d],6) for d in sorted(a.keys()&b.keys())}
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    print(json.dumps(run(a.private,a.fetch),indent=2,sort_keys=True))
