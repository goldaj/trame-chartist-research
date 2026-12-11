"""World: BLS payroll and unemployment report as a slow token."""
from bisect import bisect_right
from collections import Counter
import json,sys
from pathlib import Path
from research.trame_parallel.world_index_gold_joint_support import inputs,load,END
from hashlib import sha256
from datetime import datetime
from zoneinfo import ZoneInfo
from research.s3r_exotic.workprint_source import parse
PIN="f573955c5f975f9e3243c83acd6c516764e38aa74c1ee29b9adf7ee7fc30c315"
def read(_unused):
    root=Path("workprint_sources")
    raw=(root/"employment-headline-2017-2021.json").read_bytes()
    assert sha256(raw).hexdigest()==PIN
    z=[]
    for row in json.loads(raw)["rows"]:
        b=(root/(row["source"].rsplit("/",1)[1]+".prefix")).read_bytes()
        assert sha256(b).hexdigest()==row["prefix_sha256"]
        x,err=parse(b,row["day"]);assert err is None and x["payroll"]==row["payroll"] and x["unemployment_pct"]==row["unemployment_pct"]
        gate=datetime.fromisoformat(x["day"]+"T"+x["time_et"]).replace(tzinfo=ZoneInfo("America/New_York"))
        z.append((gate,(x["payroll"]>0)-(x["payroll"]<0), x["unemployment_pct"]))
    assert all(a[0]<b[0] for a,b in zip(z,z[1:]))
    return z
def run(path):
    R=inputs(path);x,pins,_,_,_=load(Path("gold803/source"))
    x={t:p for t,p in x.items() if t<END}
    data=read(Path("printtime_sources"))
    C=[int(row[0].timestamp()) for row in data];count=Counter();seen=set();pulses=set();old=None
    for a,b,_,_ in R:
        if not all(t in x for t in (a,b,a-3600,b-3600)):continue
        pos=bisect_right(C,b)-1;prev=bisect_right(C,a)-1
        assert pos>=0 and C[pos]<=b
        count["common"]+=1;seen.add(pos)
        count["stale_over_35d"]+=b-C[pos]>35*86400
        last24=bisect_right(C,b-86400)-1
        count["lag24_different_state"]+=pos!=last24
        count["lag24_different_payload"]+=data[pos][1:]!=data[last24][1:]
        if prev!=pos:
            count["span_contains_new_release"]+=1
            count["span_new_release_without_new_payload"]+=data[pos][1:]==data[prev][1:]
            pulses.add(pos)
        if old is not None and pos!=old and prev==pos:count["new_seen_but_release_not_inside_span"]+=1
        old=pos
    return dict(counts=count,unique_editions=len(seen),unique_inside_span=len(pulses),job_manifest_pin=PIN,paxg_pins=pins,fit=False)
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
