"""Audit shared-calendar local versus global Treasury curve shape."""
from collections import Counter
from decimal import Decimal as D
from hashlib import sha256
from pathlib import Path
import json,sys
import xml.etree.ElementTree as ET
from research.trame_parallel.world_rates_vix import FROZEN,NS
from research.trame_parallel.world_treasury_curvebend import state

def shape(xs):
    a,b,c,d,e=map(D,xs)
    return state(b-(2*a+c)/3),state(d-(3*c+2*e)/5),state(c-(5*a+3*e)/8)

def run(folder):
    assert shape([".2",".3",".5",".7","1"])==(0,0,0)
    assert shape([0,1,0,1,0])==(1,1,0)
    assert shape([0,1,0,-1,0])==(1,-1,0)
    assert shape([2,3,2,1,2])==(1,-1,0)
    counts={str(y):Counter() for y in range(2017,2022)}
    seen=set()
    for year,pin in enumerate(FROZEN,2017):
        raw=(folder/f"yield-{year}.xml").read_bytes()
        assert sha256(raw).hexdigest()==pin
        for p in ET.fromstring(raw).findall(".//{*}properties"):
            name=lambda k:p.findtext("{"+NS+"}"+k)
            day=name("NEW_DATE")[:10]
            assert day.startswith(str(year)) and day not in seen;seen.add(day)
            v=[name(f"BC_{k}YEAR") for k in (2,3,5,7,10)]
            if not all(v):continue
            u,w,g=shape(v); c=counts[str(year)]
            c["sessions"]+=1
            c["global_neutral_with_local"]+=g==0 and bool(u or w)
            c["global_nonneutral_without_local"]+=g!=0 and u==w==0
            c["local_conflict"]+=u*w<0
            c["unanimous_local_inverted_global"]+=u==w and u*g<0
            c[f"state_{u}/{w}/{g}"]+=1
    counts["all"]=sum(counts.values(),Counter())
    return counts

if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
