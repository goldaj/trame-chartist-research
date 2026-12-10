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
            for z in ("all",str(i)):
                counts[z,"n"]+=1
                counts[z,"lin_index_diff"]+=lin!=index
                counts[z,"lin_log_diff"]+=lin!=log
                counts[z,"index_log_diff"]+=index!=log
                counts[z,"lin_log_opposite"]+=lin*log<0
                counts[z,"lin_index_opposite"]+=lin*index<0
    return {i:{k:v for (z,k),v in counts.items() if z==i} for i in ("all","2017","2018","2019","2020","2021")}
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),sort_keys=True,indent=2))
