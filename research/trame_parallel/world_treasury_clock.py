"""Sensitivity of the Treasury bend token to alternative publication clocks."""
from bisect import bisect_right
from datetime import datetime,date,time,timedelta,timezone
from zoneinfo import ZoneInfo
from collections import Counter
import json,sys
from pathlib import Path
from research.trame_parallel.world_treasury_curvebend import read

NY=ZoneInfo("America/New_York")
BACKOFF=timedelta(days=3)
def origins():
    lo=date(2020,1,1);hi=date(2021,12,31)
    return [datetime.combine(lo+timedelta(days=j), time(), timezone.utc)
            for j in range((hi-lo).days+1)]

def stamp(d,delay):
    return datetime.combine(d+timedelta(days=delay),time(23,59),NY).astimezone(timezone.utc)

def display(rows,orig,delay):
    clocks=[stamp(d,delay) for d,z in rows]
    i=bisect_right(clocks,orig)-1
    if i<0:return None
    d,z=rows[i]
    elapsed=orig-datetime.combine(d,time(),NY).astimezone(timezone.utc)
    assert elapsed>timedelta(0) and clocks[i]<=orig
    if elapsed>BACKOFF:return None
    return i,z

def audit(rows):
    c=Counter()
    for o in origins():
        a,b=[display(rows,o,delay) for delay in (0,1)]
        c["origins"]+=1
        c["availability_mask_changes"]+=(a is None)!=(b is None)
        c["covered_same_local_date_late"]+=a is not None
        c["covered_next_local_date_late"]+=b is not None
        if a is not None and b is not None:
            c["common"]+=1
            c["different_source_dates"]+=a[0]!=b[0]
            c["different_bend_states"]+=a[1]!=b[1]
    return dict(c)

if __name__=="__main__":
    assert stamp(date(2021,3,13),0).hour==4 and stamp(date(2021,3,14),0).hour==3
    r=[(date(2021,1,8),1)];o=datetime(2021,1,9,10,tzinfo=timezone.utc)
    assert display(r,o,0)==(0,1) and display(r,o,1) is None
    print(json.dumps(audit([(date.fromisoformat(d),z) for d,_,z in sorted(read(Path(sys.argv[1])))]),sort_keys=True,indent=2))
