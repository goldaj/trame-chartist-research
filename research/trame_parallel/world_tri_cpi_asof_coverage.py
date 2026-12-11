"""World: separate new CPI editions from repeating the same market snapshot."""
from bisect import bisect_right
from collections import Counter
import json,sys
from pathlib import Path
from research.trame_parallel.world_index_gold_joint_support import inputs,load,END
from research.trame_parallel.world_cpi_leader import PIN,read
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
    return dict(counts=count,unique_editions=len(seen),unique_inside_span=len(pulses),cpi_pin=PIN,paxg_pins=pins,fit=False)
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
