from itertools import product
import json
INF=99
def interval(w):
    seen=set()
    n=0
    a=b=INF
    for j,k in enumerate(w,1):
        if k==3: n+=1
        else: seen.add(k)
        if a==INF and len(seen)+n>=3:a=j
        if b==INF and len(seen)==3:b=j
    return a,b

def closure(w):
    return interval(w)[1]

def run():
    totals=dict(words=0,ambiguous=0,early_fill=0,early_extremes=0,stutter_checks=0)
    for w in product(range(4),repeat=7):
        a,b=interval(w)
        i=[n for n,k in enumerate(w) if k==3]
        completions=[]
        for f in product(range(3),repeat=len(i)):
            u=list(w)
            for n,k in zip(i,f):u[n]=k
            completions.append(closure(u))
        assert (a,b)==(min(completions),max(completions))
        for j in range(8):
            assert interval(w[:j])==tuple(s if s<=j else INF for s in (a,b))
        fill=closure([1 if k==3 else k for k in w])
        extremes=next((j for j in range(1,8) if {0,2}<=set(w[:j])),INF)
        totals['words']+=1
        totals['ambiguous']+=int(a!=b)
        totals['early_fill']+=int(fill<b)
        totals['early_extremes']+=int(extremes<b)
        if not i:
            u=[k for k in w for _ in range(2)]
            d=closure(u)
            assert d==(2*b-1 if b!=INF else INF)
            if b!=INF:
                assert sum(w[j]!=w[j-1] for j in range(1,b))==sum(u[j]!=u[j-1] for j in range(1,d))
            totals['stutter_checks']+=1
    return totals
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
