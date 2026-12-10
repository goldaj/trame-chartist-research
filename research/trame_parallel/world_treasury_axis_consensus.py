"""Audit whether the time scale of yield maturities changes a bend token."""
from collections import Counter
from decimal import Decimal as D
from hashlib import sha256
from pathlib import Path
import math,json,sys
import xml.etree.ElementTree as ET
from research.trame_parallel.world_rates_vix import FROZEN,NS
from research.trame_parallel.world_treasury_curvebend import state

def run(folder):
    counts=Counter()
    for i,pin in enumerate(FROZEN,2017):
        raw=(folder/f"yield-{i}.xml").read_bytes()
        assert sha256(raw).hexdigest()==pin
        for p in ET.fromstring(raw).findall(".//{*}properties"):
            name=lambda k:p.findtext("{"+NS+"}"+k)
            day=name("NEW_DATE")[:10];assert day.startswith(str(i))
            v=[name(k) for k in ("BC_2YEAR","BC_5YEAR","BC_10YEAR")]
            if not all(v):continue
            u,m,l=map(D,v)
            ln=D(str(math.log(5/2)/math.log(10/2)))
            lin=state(m-u-D(3)/8*(l-u))
            index=state(m-u-(l-u)/2)
            log=state(m-u-ln*(l-u))
            samples=[state(m-u-D(str(.375+(float(ln)-.375)*i/16))*(l-u)) for i in range(17)]
            assert samples[0]==lin and samples[-1]==log
            if lin==log:assert all(s==lin for s in samples)
            retain=lin==log
            for z in ("all",str(i)):
                counts[z,"n"]+=1
                counts[z,"retained"]+=retain
                counts[z,"retained_nonzero"]+=retain and bool(lin)
                counts[z,"abstain_axis"]+=not retain
                counts[z,"linear_nonzero"]+=bool(lin)
                counts[z,"log_nonzero"]+=bool(log)
                counts[z,"slope_nonzero"]+=bool(state(l-u))
                counts[z,"retained_zero"]+=retain and not lin
    return {i:{k:v for (z,k),v in counts.items() if z==i} for i in ("all","2017","2018","2019","2020","2021")}
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),sort_keys=True,indent=2))
