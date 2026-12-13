from collections import defaultdict
from datetime import datetime, timezone
from decimal import Decimal
from hashlib import sha256
import csv, io, json, sys, zipfile
from pathlib import Path

PIN="5f13993f85d76c1c37b12898b4d77adae43842296a0e283ffc6cd78aa53b6455"
START=int(datetime(2021,11,15,tzinfo=timezone.utc).timestamp()*1000)
WIDTHS=(1,100,1000,60000)
BPS=(1,5,10,20)
FIVE=300000

def scan(times,px,anchor,bp):
    hi=anchor*(10000+bp)
    lo=anchor*(10000-bp)
    exits=[(t,1 if p*10000>=hi else -1) for t,p in zip(times,px) if p*10000>=hi or p*10000<=lo]
    if not exits:return None
    t,side=exits[0]
    out={}
    for unit in WIDTHS:
        edge=(t//unit+1)*unit
        sides={s for d,s in exits if d<edge}
        assert side in sides
        out[unit]=(len(sides)==2,edge-t,edge-(t//WIDTHS[0]+1)*WIDTHS[0])
    return out

assert scan([10,10],[10001,9999],10000,1)[1][0]
assert not scan([10,11],[10001,9999],10000,1)[1][0]
assert scan([10,11],[10001,9999],10000,1)[100][0]
assert scan([10],[10000],10000,1) is None
assert scan([10],[9999],10000,1)[1]==(False,1,0)

def main(path):
    assert sha256(Path(path).read_bytes()).hexdigest()==PIN
    series=defaultdict(lambda:([],[]))
    i0=t0=0;n=0
    with zipfile.ZipFile(path) as z:
        names=z.namelist();assert len(names)==1
        with z.open(names[0]) as blob:
            for i,p,v,q,t,*_ in csv.reader(io.TextIOWrapper(blob,encoding="utf-8")):
                if i.lower() in ("id","trade_id"):continue
                t=int(t);i=int(i)
                assert i>i0 and t>=t0 and START<=t<START+FIVE*288
                if n:assert i==i0+1
                n+=1;i0,t0=i,t
                a,b=series[(t-START)//FIVE]
                scaled=Decimal(p)*10**8
                assert scaled==int(scaled) and scaled>0
                a.append(t);b.append(int(scaled))
    out={};cohort=[k for k in range(1,288) if k in series and k-1 in series]
    for bp in BPS:
        obs=[]
        for k in cohort:
            T,P=series[k];anchor=series[k-1][1][-1]
            val=scan(T,P,anchor,bp)
            if val is not None:obs.append(val)
        out[bp]={"exits":len(obs),"no_exit":len(cohort)-len(obs),"clocks":{}}
        for u in WIDTHS:
            b=sorted(o[u][1] for o in obs)
            out[bp]["clocks"][u]={"ambiguous":sum(o[u][0] for o in obs),
                "median_elapsed_ms":b[len(b)//2] if b else None,
                "max_extra_ms":max((o[u][2] for o in obs),default=None)}
    print(json.dumps({"qualified_windows":len(cohort),"source_sha256":PIN,"trades":n,"results":out},indent=2))
if __name__=="__main__":main(sys.argv[1])
