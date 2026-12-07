"""Reconcile explicit SOFR distribution gaps without imputation."""
import argparse,json
from collections import Counter
from hashlib import sha256
from pathlib import Path
from statistics import median,quantiles
from research.token_grammar.repospan_d1 import records
from research.token_grammar.repowing_h1 import KEYS

PROTOCOL="3d23579b7efdde639ff3ba6bd2951f192fc27c27"
LONG="f74e470802d92a89ea4557e5b1cfd1e5cf93c292e16510ac1d055366fa3b789d"
SMALL="5fd1854bb1d5a2a6ce65cc323ea2eba26139b288a2e10eb2bc4880bea36dcc2b"
EXPECTED={"2019-05-31","2021-08-05"}
TAILS=[k for k in KEYS if k!="percentRate"]

def split(rows,expected):
    standard=[]; gaps={}
    for x in rows:
        mask=[x[k]=="NA" for k in TAILS]
        if any(mask):
            k=x["effectiveDate"]
            assert all(mask) and k in expected and k not in gaps
            assert isinstance(x["percentRate"],(int,float))
            gaps[k]={"marker":"NA","revisionIndicator":x.get("revisionIndicator")}
        else:
            standard.append(x)
    assert set(gaps)==expected
    return standard,gaps

def check():
    x=dict.fromkeys(TAILS,"NA")
    x.update(effectiveDate="2019-05-31",percentRate=2.)
    assert split([x],{"2019-05-31"})[0]==[]
    for r,e in ((x,set()),(dict(x,percentPercentile1=.5),{"2019-05-31"})):
        try:split([r],e)
        except AssertionError:pass
        else:raise AssertionError("Unexpected missing data accepted")
    return 3

def run(full,pilot):
    checks=check()
    b=full.read_bytes();s=pilot.read_bytes()
    assert sha256(b).hexdigest()==LONG and sha256(s).hexdigest()==SMALL
    rows,gaps=split(json.loads(b)["refRates"],EXPECTED)
    a=records(json.dumps({"refRates":rows}))
    p=records(s); assert len(p)==6 and all(a.get(d)==v for d,v in p.items())
    z=[100*((r[-1]-r[2])-(r[2]-r[0])) for r,_,_ in a.values()]
    q=quantiles(z,n=4,method="inclusive")
    return dict(protocol=PROTOCOL,btc_fit=False,fixture_assertions=checks,n_eligible_values=len(a),
                exact_overlap_days=len(p),revision_flags=dict(Counter(str(x[2]) for x in a.values())),
                wings_quartiles_bp=[round(v,5) for v in (q[0],median(z),q[2])],
                gaps=gaps,cache_sha256=LONG,pilot_sha256=SMALL)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--full",type=Path,required=True)
    p.add_argument("--pilot",type=Path,required=True)
    a=p.parse_args()
    print(json.dumps(run(a.full,a.pilot),indent=2,sort_keys=True))
