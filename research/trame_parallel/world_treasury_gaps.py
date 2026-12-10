"""Separate curvature transitions from calendar gaps, not a BTC forecast."""
import sys,json
from pathlib import Path
from datetime import date
from collections import Counter
from research.trame_parallel.world_treasury_curvebend import read

def compare(rows):
    c=Counter()
    for (x,u,v),(y,s,b) in zip(rows,rows[1:]):
        if not y.startswith(("2020","2021")):continue
        d=(date.fromisoformat(y)-date.fromisoformat(x)).days
        assert d>=1
        g="adjacent" if d==1 else "gap"
        c[g+":pairs"]+=1
        c[g+":bend_change"]+=v!=b
        c[g+":slope_change"]+=u!=s
        c[g+":hidden_bend_change"]+=(u==s and v!=b)
        c[g+":max_gap"]=max(c[g+":max_gap"],d)
    return dict(c)

if __name__=="__main__":
    assert compare([("2021-01-08",1,1),("2021-01-11",1,0),("2021-01-12",1,-1)])["gap:hidden_bend_change"]==1
    print(json.dumps(compare(sorted(read(Path(sys.argv[1])))),sort_keys=True,indent=2))
