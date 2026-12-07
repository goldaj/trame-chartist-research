"""Differentiate comparator-aware ECB purchase-pace statements."""
from datetime import date,timedelta
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from research.token_grammar.ecbreconcile_d1 import rates, qualified

PROTOCOL="6069247635503cba5e8709d4347d741beba7fb43"
BASE="https://www.ecb.europa.eu/press/pr/date/2021/html/"
ENTRIES=[
    "ecb.mp210121~eb9154682e.en.html","ecb.mp210311~35ba71f535.en.html",
    "ecb.mp210422~f075ebe1f0.en.html","ecb.mp210610~b4d5381df0.en.html",
    "ecb.mp210722~48dc3b436b.en.html","ecb.mp210909~2c94b35639.en.html",
    "ecb.mp211028~85474438a4.en.html","ecb.mp211216~1b6d3a1fd8.en.html",
]
REG={
    "faster_vs_first_months_2021":r"significantly higher pace[^.!?]{0,110}first months of (?:this|the) year",
    "slower_vs_previous_two_quarters":r"moderately lower pace[^.!?]{0,150}previous two quarters",
    "slower_q1_2022_vs_prior_quarter":r"first quarter of 2022[^.!?]{0,160}lower pace[^.!?]{0,70}previous quarter",
}

def codes(s):
    out=[]
    for a,b in REG.items():
        for m in re.finditer(b,s,re.I):
            raw=s[max(0,m.start()-160):min(len(s),m.end()+150)]
            if "pepp" in raw.casefold():
                out.append(a);break
    return out

def check():
    assert not codes("PEPP may go at a significantly higher pace someday.")
    assert codes("PEPP at a significantly higher pace than during the first months of this year.")==["faster_vs_first_months_2021"]
    try: qualified(b"4 June 2020 Monetary policy decisions PRESS RELEASE",date(2020,6,14))
    except ValueError: pass
    else: raise AssertionError("incorrectly valid")

def run(out):
    check()
    pin=Path("daily326/metrics.json")
    cal=json.loads(pin.read_text())["editions"]["21"]["2021"]
    rows={}; previous=set()
    for i,slug in enumerate(ENTRIES,1):
        d=date.fromisoformat(cal[str(i)][0])
        assert d.strftime("%y%m%d") in slug
        raw=(out.parent/"private"/f"{i}.html").read_bytes()
        s=qualified(raw,d)
        try: q=rates(s)
        except ValueError: q=None
        got=codes(s)
        rows[str(d)]=dict(source=BASE+slug,sha256=sha256(raw).hexdigest(),
                     rate_triplet_mro_mlf_deposit_bp=q,pace_mentions=got,new_vs_previous_page=sorted(set(got)-previous),
                     uncoded_higher_or_lower_pace=bool(not got and re.search(r"higher pace|lower pace",s,re.I)),
                     first_simulated_origin=(d+timedelta(days=2)).isoformat()+"T00:00Z")
        previous=set(got)
    for k in ("2021-03-11","2021-09-09","2021-12-16"):
        assert rows[k]["pace_mentions"]
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                calendar_sha256=sha256(pin.read_bytes()).hexdigest(),regular=rows,fit=False)
if __name__=="__main__":
    if sys.argv[1]=="urls":
        for i,slug in enumerate(ENTRIES,1): print(i,BASE+slug)
    else:
        o=Path(sys.argv[1]);o.write_text(json.dumps(run(o),sort_keys=True,indent=2)+"\n")
