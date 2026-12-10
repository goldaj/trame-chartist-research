"""Diagnose stale leg versus stale snapshot for VIX term-structure encoding."""
from datetime import date
from collections import Counter, defaultdict
from pathlib import Path
import json
import sys
from research.trame_parallel.world_vix_curve import read

def calc(a,b):
    tab=defaultdict(Counter)
    last=None
    for ds in sorted(a.keys()&b.keys()):
        l=a[ds];r=b[ds];d=date.fromisoformat(ds)
        if last and ds>="2017-01-01":
            o,x,y=last
            truth=l>r
            age=(d-o).days
            for key, guess in (("stale30",x>r),("stale90",l>y),("stale_pair",x>y)):
                for tag in ("all",str(min(age,3))):
                    tab[(key,tag)][(int(truth),int(guess))]+=1
        last=(d,l,r)
    return {f"{key}/{tag}": {f"{i}{j}":c[i,j] for i in range(2) for j in range(2)}
            for (key,tag),c in tab.items()}

if __name__=="__main__":
    p=Path(sys.argv[1])
    toy=calc({"2016-12-30":1,"2017-01-03":4},{"2016-12-30":3,"2017-01-03":2})
    assert toy["stale30/3"]["10"]==1 and toy["stale90/3"]["11"]==1
    print(json.dumps(calc(read(p,"VIXCLS"),read(p,"VXVCLS")),sort_keys=True,indent=2))
