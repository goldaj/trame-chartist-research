"""Fetch and verify only 2015–16 primary Treasury archives, no BTC/cut."""
from hashlib import sha256
from pathlib import Path
import json,re,sys
import urllib.request
import xml.etree.ElementTree as ET
from research.trame_parallel.world_rates_vix import NS
BASE="https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value="
FIELDS=tuple("BC_"+str(y)+"YEAR" for y in (2,3,5,7,10))
def audit(raw,year):
    out=[]
    for node in ET.fromstring(raw).findall(".//{*}properties"):
        row=lambda k:node.findtext("{"+NS+"}"+k)
        d=row("NEW_DATE")[:10]
        if not re.fullmatch(str(year)+r"-(0[1-9]|1[0-2])-([0-2][0-9]|3[01])",d):
            raise ValueError(f"{year} feed contains observation {d}")
        vals=[row(f) for f in FIELDS]
        out.append((d,all(x is not None and x!="" for x in vals)))
    days=[x[0] for x in out]
    assert len(set(days))==len(days) and len(days)>=240
    return dict(n=len(days),complete=sum(x[1] for x in out),first=min(days),last=max(days),sha256=sha256(raw).hexdigest())
def read(folder,year):
    p=folder/f"yield-{year}.xml"
    if p.exists():raw=p.read_bytes()
    else:
        with urllib.request.urlopen(BASE+str(year),timeout=7) as f:raw=f.read(800000)
    x=audit(raw,year)
    if not p.exists():p.write_bytes(raw)
    return dict(url=BASE+str(year),**x)
def main(folder):
    folder.mkdir(parents=True,exist_ok=True)
    results={str(y):read(folder,y) for y in [2015,2016]}
    r=Path("treasury_sources/yield-2016.xml")
    if r.exists():
        raw=r.read_bytes()
        try:x=audit(raw,2016)
        except ValueError as e:x=dict(rejected=str(e),sha256=sha256(raw).hexdigest())
        results["old_cache_2016"]=x
    print(json.dumps(results,indent=2,sort_keys=True))
if __name__=="__main__":main(Path(sys.argv[1]))

