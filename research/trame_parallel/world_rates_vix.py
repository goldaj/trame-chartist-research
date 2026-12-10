"""Measure dated co-occurrence of US Treasury and VIX curve inversions."""
from collections import Counter
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import json
import sys
import xml.etree.ElementTree as ET
from research.trame_parallel.world_vix_curve import read

FROZEN=(
    "ab84933e840ff4772b1e34a8998f60dc69533533bc16cba4df3e3dbd6de1fbec",
    "7a5d05e7425195784ffb6108f87bdcfe79fc6c54c38a0bd39890b5e17d03e062",
    "526ee267e36f080d5519445b711a09683dcd01df2f71775424280d126cff0561",
    "59444366e710574c87cce249192d24dcb688915df77533757d0786e6f3cc9736",
    "879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef")
NS="http://schemas.microsoft.com/ado/2007/08/dataservices"

def load_treasury(path):
    out={}
    for i,expected in enumerate(FROZEN,2017):
        raw=(path/f"yield-{i}.xml").read_bytes()
        assert sha256(raw).hexdigest()==expected
        for p in ET.fromstring(raw).findall(".//{*}properties"):
            name=lambda k:p.findtext("{"+NS+"}"+k)
            d=name("NEW_DATE")[:10]
            assert d.startswith(str(i)) and d not in out
            v=tuple(name(k) for k in ("BC_10YEAR","BC_3MONTH","BC_2YEAR"))
            if not all(v):continue
            ten,three,two=map(Decimal,v)
            out[d]=(ten<three,ten<two)
    return out

def audit(v,s):
    dates=sorted(v.keys()&s.keys());tab=Counter();m=set();prev=False;lag=0;entry=0
    z=None
    for d in dates:
        a,b=v[d],s[d]
        tab[f"{int(a)}{int(b)}"]+=1
        joint=a and b
        if joint:m.add(d[:4])
        entry+=joint and not prev
        if z is not None:lag+=joint!=(a and z)
        z=b;prev=joint
    return dict(n=len(dates),table=dict(tab),years=len(m),entries=entry,changes_with_lag=lag)

if __name__=="__main__":
    path=Path(sys.argv[1])
    a=read(path,"VIXCLS");b=read(path,"VXVCLS")
    v={d:a[d]>b[d] for d in a.keys()&b.keys() if d>="2017"}
    rates=load_treasury(Path(sys.argv[2]))
    print(json.dumps({k:audit(v,{d:z[i] for d,z in rates.items()}) for i,k in enumerate(("ten_three","ten_two"))},sort_keys=True,indent=2))
