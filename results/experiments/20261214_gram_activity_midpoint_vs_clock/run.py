from itertools import product
from collections import Counter,defaultdict
import json

def sg(x):return int(x>0)-int(x<0)
def token(w):
    moves=[i+1 for i,x in enumerate(w) if x]
    if len(moves)<4:return None
    n=moves[3]; a=moves[1]; b=n//2
    P=[0]
    for x in w[:n]:P.append(P[-1]+x)
    c,e=2*P[a]-P[n],2*P[b]-P[n]
    assert c-e==2*(P[a]-P[b])
    return n,c,e,sg(P[n]),w[n-1]
def main():
    stats=Counter();groups=defaultdict(dict);seen=set()
    for w in product((-1,0,1),repeat=8):
        stats["n"]+=1
        z=token(w)
        if z is None:continue
        n,a,b,c,last=z
        assert token(w[:n])==z
        assert token(tuple(-x for x in w))==(n,-a,-b,-c,-last)
        assert not any(token(w[:i]) for i in range(n))
        stats["closed"]+=1
        u=w[:n]
        if u in seen:continue
        seen.add(u)
        stats["different_contrast"]+=a!=b
        stats["different_sign"]+=sg(a)!=sg(b)
        stats["opposite_sign"]+=sg(a)*sg(b)==-1
        stats["activity_neutral"]+=a==0
        stats["time_neutral"]+=b==0
        key=(n,u.count(1),u.count(-1),last)
        groups[key].setdefault(sg(a),u)
    k=[x for x in groups.values() if len(x)>1]
    stats["unique_prefixes"]=len(seen);stats["classes"]=len(groups);stats["mixed"]=len(k)
    print(json.dumps(dict(metrics=dict(stats),example=k[0] if k else None),indent=2))
if __name__=="__main__":main()
