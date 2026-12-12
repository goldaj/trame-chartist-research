from itertools import product
from collections import Counter
AL=(-1,0,1)
def step(st,x,i):
    a=set()
    for pos,val in st:
        if pos:
            a.add((pos,val));continue
        for z in (AL if x is None else (x,)):
            k=val+z
            a.add((i,k//2) if abs(k)==2 else (0,k))
    return frozenset(a)
def main():
    cover=Counter(); gap=Counter(); stat=Counter()
    for w in product((*AL,None),repeat=7):
        a=frozenset({(0,0)})
        dates=[None]*3
        for i,k in enumerate(w,1):
            a=step(a,k,i)
            close=all(pos for pos,v in a)
            predicates=[close,close and len({v for _,v in a})==1,close and len(a)==1]
            for j,on in enumerate(predicates):
                if dates[j] is not None:assert on
                if on and dates[j] is None:dates[j]=i
            if predicates[1] and dates[1]==i:
                p={t for t,v in a}
                stat['decision_after_latest']+=i>max(p)
                stat['decision_after_earliest']+=i>min(p)
                stat['earliest_lag_sum']+=i-min(p)
        for j,d in enumerate(dates):
            if d is not None:
                for t in (3,5,7):cover[j,t]+=d<=t
        if dates[1] is not None:gap[dates[1]-dates[0]]+=1
        if dates[0] is not None and dates[1] is None:stat['unsigned_only']+=1
    print(dict(sorted(cover.items())))
    print(dict(sorted(gap.items())),dict(stat))
if __name__=='__main__':main()
