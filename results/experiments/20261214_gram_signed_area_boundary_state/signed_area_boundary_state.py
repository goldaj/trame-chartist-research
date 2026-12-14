from collections import Counter, defaultdict
from itertools import product
import json

STEPS=((1,0),(-1,0),(0,1),(0,-1))
N=8
def state(w):
    x=y=s=0
    for i in w:
        a,b=STEPS[i];s+=x*b-y*a;x+=a;y+=b
        if abs(s)>=4:return None
    return x,y,s

def token(s):
    return int(s>=4)-int(s<=-4)

def run():
    groups={k:defaultdict(Counter) for k in ("plain","magnitude","signed","state")}
    witness={}
    seen={}
    quiet=Counter()
    for n in range(1,N+1):
        for w in product(range(4),repeat=n):
            z=state(w)
            if z is None:continue
            quiet[n]+=1
            x,y,s=z
            c=tuple(w.count(k) for k in range(4))
            k=(n,*c,w[0],w[-1],sum((a//2)!=(b//2) for a,b in zip(w,w[1:])))
            for i,(a,b) in enumerate(STEPS):
                v=token(s+x*b-y*a)
                assert (v==0)==(state(w+(i,)) is not None)
                keys=(k+(i,),k+(abs(s),i),k+(s,i),(n,x,y,s,i))
                for label,key in zip(groups,keys):
                    g=groups[label][key]
                    if label in ("plain","magnitude") and label not in witness:
                        old=seen.get((label,key),None)
                        if old is None:
                            seen[label,key]=(w,s,v)
                        elif (old[2]==0)!=(v==0):
                            witness[label]=dict(old=old,new=(w,s,v),new_step=i)
                    g[v]+=1
    summary={}
    for label,G in groups.items():
        counts=dict(groups=len(G),boundary_collision=0,signed_collision=0,boundary_errors=0,token_errors=0)
        assert sum(sum(c.values()) for c in G.values())==4*sum(quiet.values())
        for c in G.values():
            n=sum(c.values()); no=c[0]
            counts["boundary_collision"]+=int(0<no<n)
            counts["signed_collision"]+=int(len(c)>1)
            counts["boundary_errors"]+=min(no,n-no)
            counts["token_errors"]+=n-max(c.values())
        summary[label]=counts
    assert quiet[8]==35792
    assert summary["signed"]["signed_collision"]==summary["state"]["signed_collision"]==0
    return dict(quiet_prefixes=sum(quiet.values()),trials=4*sum(quiet.values()),summary=summary,first_witness=witness)

if __name__=="__main__":
    print(json.dumps(run(),indent=2))
