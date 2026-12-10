"""Decode the 5y Treasury curve bend from end-point slope as a control."""
from collections import Counter,defaultdict
from decimal import Decimal as D
from hashlib import sha256
from pathlib import Path
import json
import sys
import xml.etree.ElementTree as ET
from research.trame_parallel.world_rates_vix import FROZEN,NS

def state(a):
    return int(a>D(".05"))-int(a<D("-.05"))

def read(folder):
    for i,pin in enumerate(FROZEN,2017):
        raw=(folder/f"yield-{i}.xml").read_bytes()
        assert sha256(raw).hexdigest()==pin
        for p in ET.fromstring(raw).findall(".//{*}properties"):
            name=lambda k:p.findtext("{"+NS+"}"+k)
            day=name("NEW_DATE")[:10];assert day.startswith(str(i))
            v=[name(k) for k in ("BC_2YEAR","BC_5YEAR","BC_10YEAR")]
            if not all(v):continue
            u,m,l=map(D,v)
            yield day,state(l-u),state(m-(5*u+3*l)/8)

def mode(c):
    return min(c,key=lambda x:(-c[x],x))

def audit(path):
    t=defaultdict(Counter);pri=Counter();conf=defaultdict(Counter)
    n=0;last=None
    dates=set()
    for day,s,c in sorted(read(path)):
        assert day not in dates;dates.add(day)
        if day<"2020":
            t[s][c]+=1;pri[c]+=1
        else:
            assert last is not None
            n+=1
            base=mode(pri)
            a=mode(t[s]) if s in t else base
            for key,guess in (("freq",base),("slope",a),("last",last)):
                conf[key][(c,guess)]+=1
            conf["joint"][(s,c)]+=1
        last=c
    return dict(n=n,training=pri.total(),tables={k:{f"{a}/{b}":v for (a,b),v in c.items()} for k,c in conf.items()})
if __name__=="__main__":print(json.dumps(audit(Path(sys.argv[1])),sort_keys=True,indent=2))
