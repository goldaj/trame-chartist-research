from itertools import product
from collections import Counter
import json

N,K=8,2
vals=(0,1,2)
stats={j:Counter() for j in range(1,N+1)}
observed={}
for xs in product(vals, repeat=N):
    full=Counter(xs)
    threshold=sorted(xs,reverse=True)[K]
    c=Counter()
    for j,x in enumerate(xs,1):
        c[x]+=1
        tail=N-j
        for i,z in enumerate(xs[:j]):
            g=sum(c[v] for v in vals if v>=z)
            low,high=(N,N) if z==vals[0] else (g,g+tail)
            y=z>threshold
            now=g<=K
            cert=1 if high<=K else (-1 if low>K else 0)
            stats[j]["observed"]+=1
            stats[j]["final_high"]+=y
            stats[j]["final_low"]+=not y
            stats[j]["cert_high"]+=cert==1
            stats[j]["cert_low"]+=cert==-1
            stats[j]["uncertain"]+=cert==0
            stats[j]["naive_rewrites"]+=now!=y
            if cert:
                assert (cert==1)==y
            count=sum(full[v] for v in vals if v>=z)
            key=(xs[:j],i)
            a,b,l,h=observed.get(key,(N,0,low,high))
            assert (l,h)==(low,high)
            observed[key]=(min(a,count),max(b,count),l,h)
assert all((a,b)==(l,h) for a,b,l,h in observed.values())
print(json.dumps({"unique_prefix_points":len(observed),"paths":len(vals)**N,"rows":stats},indent=2))
