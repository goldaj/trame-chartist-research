"""Reconcile 2019 scheduled ECB meetings to decision declarations."""
from datetime import date,timedelta
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from research.token_grammar.ecbfork_d1 import body,validated
from research.token_grammar.ecbclock_h1 import Metadata

PROTOCOL="0608c561535e7fb3e00cb9462f5271aed7760035"
BASE="https://www.ecb.europa.eu/press/pr/date/2019/html/"
ENTRIES=[
    ("ecb.mp190124~5c00d09d5d.en.html",None),
    ("ecb.mp190307~7d8a9d2665.en.html","unchanged"),
    ("ecb.mp190410~3df2ed8a4c.en.html",None),
    ("ecb.mp190606~1876cad9a5.en.html",None),
    ("ecb.mp190725~52d3766c9e.en.html",None),
    ("ecb.mp190912~08de50b4d2.en.html","cut"),
    ("ecb.mp191024~438769bd4f.en.html",None),
    ("ecb.mp191212~06d84240ae.en.html",None),
]

def bp(s):
    return int(100*Decimal(s.removesuffix("%")))

def rates(s):
    cut=re.search(r"interest rate on the deposit facility will be decreased by [0-9]+ basis points to (-?\d+\.\d+%).",s,re.I)
    normal=re.search(r"main refinancing operations.{0,185}?(-?\d+\.\d+%),\s*(-?\d+\.\d+%)\s+and\s+(-?\d+\.\d+%)",s,re.I)
    if cut:
        levels=re.search(r"main refinancing operations.{0,185}?(-?\d+\.\d+%)\s+and\s+(-?\d+\.\d+%)",s,re.I)
        if levels: return tuple(map(bp,(*levels.groups(),cut.group(1))))
    if normal:
        return tuple(map(bp,normal.groups()))
    raise ValueError("unresolved")
def qualified(raw,d):
    s=body(raw)
    validated(s,f"{d.day} {d.strftime('%B %Y')}",["Monetary policy decisions","PRESS RELEASE"])
    p=Metadata();p.feed(raw.decode("utf-8"))
    if ("article:published_time",str(d)) not in p.fields: raise ValueError("wrong meta")
    return s
def check():
    assert rates("main refinancing operations and the two other rates at 0.00%, 0.25% and -0.40%")== (0,25,-40)
    assert bp("-0.50%")==-50
    try: qualified(b"4 June 2020 Monetary policy decisions PRESS RELEASE",date(2020,6,14))
    except ValueError: pass
    else: raise AssertionError("incorrectly valid")

def run(out):
    check()
    prior_manifest=Path("daily326/metrics.json")
    cal=json.loads(prior_manifest.read_text())["editions"]["19"]["2019"]
    rows={}
    prev=None
    for i,(slug,cached) in enumerate(ENTRIES,1):
        d=date.fromisoformat(cal[str(i)][0])
        assert d.strftime("%y%m%d") in slug
        source=Path("daily325/private")/(cached+".html") if cached else out.parent/"private"/f"{i}.html"
        raw=source.read_bytes()
        s=qualified(raw,d)
        try: q=rates(s)
        except ValueError: q=None
        rows[str(d)]=dict(source=BASE+slug,sha256=sha256(raw).hexdigest(),
                     rate_triplet_mro_mlf_deposit_bp=q,deposit_difference_bp=None if prev is None or q is None else q[-1]-prev,
                     mentions={k:bool(re.search(v,s,re.I)) for k,v in {"TLTRO":r"\bTLTRO\b","APP":r"asset purchase programme","tiering":r"two-tier"}.items()},
                     first_simulated_origin=(d+timedelta(days=2)).isoformat()+"T00:00Z")
        prev=q[-1] if q is not None else None
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                calendar_sha256=sha256(prior_manifest.read_bytes()).hexdigest(),rows=rows,
                verified_triplets=sum(v["rate_triplet_mro_mlf_deposit_bp"] is not None for v in rows.values()),fit=False)
if __name__=="__main__":
    if sys.argv[1]=="urls":
        for i,(slug,cached) in enumerate(ENTRIES,1):
            if not cached: print(i,BASE+slug)
    else:
        o=Path(sys.argv[1]);o.write_text(json.dumps(run(o),sort_keys=True,indent=2)+"\n")
