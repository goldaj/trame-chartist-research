"""Audit whether supply pairs survive a conservative completion-time gate."""
from collections import Counter
from datetime import datetime,time,timedelta,timezone
from pathlib import Path
import json,sys
from research.trame_parallel.world_stable_share import FILES,read

def clock(d):
    return int(datetime.combine(d,time(),timezone.utc).timestamp())
def audit(folder):
    source=read(folder,"SplyCur");finish=read(folder,"AssetEODCompletionTime")
    released={asset:Counter() for asset in source}
    stop=clock(datetime(2022,1,1).date())
    for k,data in source.items():
        for d in data:
            c=finish[k].get(d)
            tag="missing" if c is None else "after_stop" if c>=stop else "before_stop"
            released[k][tag]+=1
    common=set.intersection(*(set(data) for data in source.values()))
    bylag={}
    for lag in (1,7,30):
        c=Counter()
        for d in sorted(common):
            prev=d-timedelta(days=lag)
            if any(d-timedelta(days=j) not in common for j in range(lag+1)):continue
            for wait in (1,2,7):
                t=clock(d+timedelta(days=wait))
                if t>=stop:continue
                c[wait,"eligible"]+=1
                available={}
                for asset in source:
                    ss=[finish[asset].get(k) for k in (d,prev)]
                    available[asset]=all(k is not None and k<=t for k in ss)
                    c[wait,asset]+=available[asset]
                c[wait,"joint"]+=all(available.values())
        bylag[lag]={w:{k:v for (t,k),v in c.items() if t==w} for w in (1,2,7)}
    return dict(per_asset=released,thresholds=bylag,pins={k:v[1] for k,v in FILES.items()})
if __name__=="__main__":print(json.dumps(audit(Path(sys.argv[1])),sort_keys=True,indent=2))
