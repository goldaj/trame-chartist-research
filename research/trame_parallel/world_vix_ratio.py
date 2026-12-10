"""When absolute and relative term-structure changes disagree."""
from pathlib import Path
from datetime import date
from collections import Counter
import json,sys
from research.trame_parallel.world_vix_curve import read,PINS

def sign(x):
    return int(x>0)-int(x<0)

def marks(a,b,c,d):
    net0=a-b;net1=c-d
    raw=sign(net1-net0)
    ratio=sign(c*b-a*d)
    return raw,ratio,sign(net0),sign(net1)

def run(a,b):
    dates=sorted(a.keys()&b.keys());counts=Counter()
    for prev,t in zip(dates,dates[1:]):
        if t<"2017-01-01":continue
        x,y,u,v=(round(a[prev]*100),round(b[prev]*100),round(a[t]*100),round(b[t]*100))
        raw,ratio,old,cur=marks(x,y,u,v)
        age=(date.fromisoformat(t)-date.fromisoformat(prev)).days
        for g in ("all","one" if age==1 else "gap"):
            counts[g,"n"]+=1
            counts[g,"discordant"]+=raw!=ratio
            counts[g,"opposite_nonz"]+=raw*ratio<0
            counts[g,"discordant_without_regime_change"]+=(raw!=ratio and old==cur)
            counts[g,"strict_discordant_vix_up"]+=(raw*ratio<0 and u>x)
    return {k:{name:j for (g,name),j in counts.items() if g==k} for k in ("all","one","gap")}

if __name__=="__main__":
    assert marks(1000,800,2300,2000)==(1,-1,1,1)
    assert marks(1300,1000,2600,2000)==(1,0,1,1)
    p=Path(sys.argv[1])
    print(json.dumps(dict(metrics=run(read(p,"VIXCLS"),read(p,"VXVCLS")),pins=PINS),sort_keys=True,indent=2))
