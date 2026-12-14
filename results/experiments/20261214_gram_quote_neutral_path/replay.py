from itertools import product
from collections import Counter
import json

def parse(q,s):
    Q=S=0
    nq=ns=False
    lo=hi=first=0
    for i,(a,b) in enumerate(zip(q,s),1):
        Q+=a; S+=b; nq |= Q!=0; ns |= S!=0
        z=Q-S
        if not first and z: first=1 if z>0 else -1
        lo=min(lo,z); hi=max(hi,z)
        if i>=2 and first and z==0 and nq and ns:
            return (i,first,lo,hi,(Q>0)-(Q<0))
    return None

def main():
    n=Counter(); ex=None
    for f in product((-1,0,1), repeat=8):
        q,s=f[:4],f[4:]; w=s[::-1]
        a,b=parse(q,s),parse(q,w)
        n["pairs"]+=1
        n["live_closures"]+=int(a is not None)
        n["reflected_closures"]+=int(b is not None)
        n["status_changed"]+=int((a is None)!=(b is None))
        for x,r in ((s,a),(w,b)):
            if r:
                k=r[0]
                assert parse(q[:k],x[:k])==r
                assert all(parse(q[:j],x[:j]) is None for j in range(k))
        if a and b and a[0]==b[0]:
            k=a[0]
            assert sum(q[:k])==sum(s[:k])==sum(w[:k])
            n["same_duration_content"]+=1
            if a!=b:
                n["distinct_on_matched"]+=1
                ex=ex or (q,s,w,a,b)
    print(json.dumps(dict(count=n,collision=ex),indent=2))
if __name__=="__main__":main()
