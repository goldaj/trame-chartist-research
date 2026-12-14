from itertools import product
from collections import Counter,defaultdict
import json

STEPS=tuple(product((-1,0,1),repeat=2))
def echo(w):
    p=None;c=0
    for i,(a,b) in enumerate(w,1):
        q=(a,b)
        if p:
            k,j,s=p
            if -s in q:p=None;c+=1
            elif q[1-j]==s:return i,j,s,i-k,c
            elif i-k==2:p=None
        elif (a==0)!=(b==0):
            j=0 if a else 1;p=i,j,q[j]
    return 0,-1,0,0,c
def main():
    c=Counter();groups=defaultdict(set);seen=set()
    for w in product(STEPS,repeat=5):
        d,j,s,lag,k=echo(w)
        swap=echo(tuple((v,u) for u,v in w))
        inv=echo(tuple((-u,-v) for u,v in w))
        assert swap==(d,1-j if d else -1,s,lag,k)
        assert inv==(d,j,-s,lag,k)
        c["words"]+=1;c["closes"]+=bool(d);c["cancel_words"]+=bool(k)
        if not d:continue
        assert echo(w[:d])==(d,j,s,lag,k) and not echo(w[:d-1])[0]
        assert w[d-1][1-j]==s
        u=w[:d]
        if u in seen:continue
        seen.add(u)
        c["lag_"+str(lag)]+=1
        concurrence=next((i for i,(u,v) in enumerate(u,1) if u==v and u!=0),0)
        c["first_simultaneous_same_date"]+=concurrence==d
        c["no_simultaneous_through_close"]+=not concurrence
        first=next((x or y for x,y in u if (x==0)!=(y==0)),0)
        c["opp_first_lone"]+=first*s<0
        key=(d,*(tuple(sorted(Counter(z).items())) for z in zip(*u)))
        groups[key].add((j,s))
    c["distinct_closed_prefixes"]=len(seen);c["groups"]=len(groups)
    c["mixed_groups"]=sum(len(g)>1 for g in groups.values())
    print(json.dumps(c,indent=2))
if __name__=="__main__":main()
