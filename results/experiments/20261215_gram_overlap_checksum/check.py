from itertools import product,combinations
from collections import Counter
import json
words=list(product((-1,0,1),repeat=8))
def signalt(w):return sum((-1)**i*v for i,v in enumerate(w))
def base(w,mask):return (w[0],w[-1])+tuple(w[i]+w[i+1] for i in range(7) if i not in mask)
M={}
for a,b in combinations(range(7),2):
    n=b-a
    stats=[Counter() for _ in range(5)]
    for w in words:
        s=base(w,(a,b))
        x=sum(w);y=signalt(w)
        z=x if n%2 else y if n%3 else y-(-1)**(a+1)*w[a+1]
        args=[(),(x%3,),(y%3,),(x%3,y%3),(z%3,)]
        for st,r in zip(stats,args):st[s+r]+=1
    row=M.setdefault(n,dict(masks=0,unique=[0]*5,largest=[0]*5))
    row['masks']+=1
    for i,st in enumerate(stats):
        row['unique'][i]+=sum(v==1 for v in st.values())
        row['largest'][i]=max(row['largest'][i],max(st.values()))
    assert max(stats[-1].values())==1
    if n==6:assert max(stats[-2].values())>1
print(json.dumps(dict(words=len(words),arms=['endpoints','sum_mod3','alternating_mod3','both_mod3','adaptive_mod3'],by_length=M),indent=2))
