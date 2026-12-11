from itertools import product, permutations
from collections import Counter

def opt(x,y):
    # Orders in y are temporal; x labels never looked forward past the prefix.
    edges=[[j for j,t in enumerate(y) if abs(t-v)<=1] for v in x]
    states={0:0}
    for E in edges:
        nxt=dict(states)
        for mask,c in states.items():
            for j in E:
                if mask>>j&1==0:nxt[mask|(1<<j)]=max(nxt.get(mask|(1<<j),0),c+1)
        states=nxt
    return max(states.values())

def min_changes(x,y):
    # Compare one deterministic optimal matching before/after the new right endpoint.
    # Among all maximum post-matchings count how many old left-link assignments must change.
    n=len(x); m=len(y)
    def possibilities(k):
        for a in product(range(-1,k),repeat=n):
            ids=[j for j in a if j>=0]
            if len(set(ids))!=len(ids) or any(j>=0 and abs(x[i]-y[j])>1 for i,j in enumerate(a)):continue
            yield a,len(ids)
    old=max(possibilities(m-1),key=lambda q:(q[1],q[0]))
    new=opt(x,y)
    if new!=old[1]+1:return new-old[1],0
    return 1,min(sum(j>=0 and j!=a[i] for i,j in enumerate(old[0])) for a,s in possibilities(m) if s==new)

if __name__=="__main__":
    counts=Counter(); first_example=None; first_zero=None
    for z in product(range(4),repeat=7):
        x,y=z[:3],z[3:]
        for k in range(2,5):
            d,n=min_changes(x,y[:k]); assert d in (0,1)
            if d and n>=2:
                counts["first_avalanche"]+=1
                if first_example is None:first_example=(x,y[:k],n)
                break
        else:counts["no_avalanche"]+=1
    print(dict(counts),first_example)
