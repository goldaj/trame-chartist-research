from collections import Counter
from datetime import datetime, timezone
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import json,sys

def end(w):
    v=n=total=0
    opp=False
    for i,(dv,dn,k) in enumerate(w,1):
        v+=dv;n+=dn;total+=k
        if not total:continue
        if v*n<0:opp=True
        elif v*n>0 and opp:return i
    return None

a=[(8,-2,4),(0,0,0),(-8,0,2),(-3,-1,1),(20,2,6)]
assert end(a)==4 and end(a[:3]) is None and end(a[:4])==4

def main(path):
    P=Path(path); J=list(json.loads((P/'manifest.json').read_text()).items())[:48];assert len(J)==48
    stats=Counter(); phases=Counter();fills=Counter()
    for k,j in J:
        if not j['valid']:continue
        raw=(P/(k+'.json')).read_bytes();assert sha256(raw).hexdigest()==j['sha256']
        o=datetime.strptime(k,'%Y%m%dT%H').replace(tzinfo=timezone.utc)
        start=int(o.timestamp())//60-17
        m=[[0,0,0] for _ in range(12)]
        for _,t,x,_ in json.loads(raw,parse_float=Decimal):
            i=t//60000-start;assert 0<=i<12 and x
            m[i][0]+=x;m[i][1]+=int(x>0)-int(x<0);m[i][2]+=1
        z=end(m)
        if z:
            assert end(m[:z])==z and end(m[:z-1]) is None
            fills[z]+=1
        shifted=[end(m[p:]+m[:p]) is not None for p in range(1,12)]
        for p,q in enumerate(shifted,1):phases[p]+=q
        x,y=end(m[:6]),end(m[6:])
        stats.update(n=1,full=int(z is not None),first_half=int(x is not None),second_half=int(y is not None),
          half_any=int(x is not None or y is not None),half_full_mismatch=int((z is not None)!=(x is not None or y is not None)))
    assert stats['n']==44
    print(json.dumps(dict(stats=stats,closures=fills,phase_counts=phases),indent=2))
if __name__=='__main__':main(sys.argv[1])
