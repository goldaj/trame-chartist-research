"""Audit whether Treasury shape conflicts require the post-Dec-6 method."""
from collections import Counter,defaultdict
from hashlib import sha256
from pathlib import Path
import json,sys
import xml.etree.ElementTree as ET
from research.trame_parallel.world_rates_vix import FROZEN,NS
from research.trame_parallel.world_treasury_twobends import shape

SWITCH="2021-12-06"
def run(folder):
    raw=(folder/"yield-2021.xml").read_bytes()
    assert sha256(raw).hexdigest()==FROZEN[4]
    sums=defaultdict(Counter);dates=set()
    for p in ET.fromstring(raw).findall(".//{*}properties"):
        name=lambda k:p.findtext("{"+NS+"}"+k)
        day=name("NEW_DATE")[:10]
        assert day.startswith("2021-") and day not in dates
        dates.add(day)
        v=[name(f"BC_{j}YEAR") for j in (2,3,5,7,10)]
        if not all(v):continue
        u,w,g=shape(v)
        q=(int(day[5:7])-1)//3+1
        for key in ("total","avant" if day<SWITCH else "depuis",f"T{q}"):
            c=sums[key]
            c["sessions"]+=1
            c["conflict"]+=u*w<0
            c["local_only"]+=g==0 and bool(u or w)
            c["global_only"]+=g!=0 and u==w==0
    assert sums["total"]["sessions"]==251 and sums["total"]["conflict"]==39
    assert sums["avant"]+sums["depuis"]==sums["total"]
    return sums
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
