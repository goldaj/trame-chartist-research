from collections import Counter, defaultdict
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import json,sys

def sign(x):
    return int(x>0)-int(x<0)

def pkt(rows,w,phase=0):
    D=defaultdict(list)
    for t,x in rows:D[(t+phase)//w].append(x)
    sums=[sum(s) for s in D.values()]
    assert sum(sums)==sum(x for _,x in rows)
    return sign(sum(map(sign,sums))),len(D),sum(min(s)<0<max(s) for s in D.values())

def flags(rows):
    v=sign(sum(x for _,x in rows));c=sign(sum(sign(x) for _,x in rows))
    W={'ticket':(c,len(rows),0),'ms':pkt(rows,1),'sec':pkt(rows,1000),'offset':pkt(rows,1000,500)}
    out=Counter(n=1)
    for name,(sg,n,mix) in W.items():
        out.update({name+'_count':n,name+'_mixed':mix,name+'_zero':int(not sg),
            name+'_diff_volume':int(sg!=v),name+'_opp_volume':int(sg*v<0),name+'_diff_ticket':int(sg!=c)})
    out.update(sec_diff_offset=int(W['sec'][0]!=W['offset'][0]),sec_opp_offset=int(W['sec'][0]*W['offset'][0]<0))
    return out

assert flags([(1,4),(2,-1),(3,-1)])['ticket_opp_volume']==1
original=[(1,4),(2,-1),(3,-1)]
split=[(1,1)]*4+original[1:]
assert flags(split)['ticket_opp_volume']==0
for w,o in ((1,0),(1000,0),(1000,500)):assert pkt(original,w,o)==pkt(split,w,o)

def main(path):
    P=Path(path); J=list(json.loads((P/'manifest.json').read_text()).items())[:48];assert len(J)==48
    stats=Counter();years=defaultdict(Counter)
    for k,j in J:
        if not j['valid']:continue
        r=(P/(k+'.json')).read_bytes();assert sha256(r).hexdigest()==j['sha256']
        a=json.loads(r,parse_float=Decimal); assert len(a)==j['rows']
        z=flags([(t,x) for _,t,x,_ in a]);stats.update(z);years[k[:4]].update(z)
    assert stats['n']==44
    print(json.dumps(dict(stats=stats,years=years),indent=2))
if __name__=='__main__':main(sys.argv[1])
