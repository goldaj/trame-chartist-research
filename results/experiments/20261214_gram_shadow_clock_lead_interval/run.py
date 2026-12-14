from itertools import product,accumulate
from collections import Counter,defaultdict
import json

def hit(w):
    for i,x in enumerate(accumulate(w),1):
        if abs(x)>=2:return i,1 if x>0 else -1
    return (0,0)
def sg(x):return (x>0)-(x<0)
def order(a,b,d=2):return -1 if a+d<b else 1 if b+d<a else 0
def main():
    H=Counter();bags=defaultdict(dict)
    for w in product((-1,0,1),repeat=6):
        t,s=hit(w); H[t,s]+=1
        assert hit(tuple(-z for z in w))==(t,-s)
        assert all(hit(w[:k])==((t,s) if 0<t<=k else (0,0)) for k in range(7))
        if t:
            bags[tuple(w.count(q) for q in (-1,0,1))].setdefault((t,s),w)
    out=Counter()
    for (a,x),na in H.items():
        for (b,y),nb in H.items():
            n=na*nb;out["total"]+=n
            if not a or not b:continue
            outcomes={sg(a+i-b-j) for i in range(3) for j in range(3)}
            q=order(a,b)
            assert q==(next(iter(outcomes)) if len(outcomes)==1 else 0)
            assert order(b,a)==-q
            out["both"]+=n
            out["agrees"]+=n*(x==y)
            out["common_lead"]+=n*(a!=b)
            out["independent_lead"]+=n*(q!=0)
            out["common_only"]+=n*(a!=b and q==0)
            out["unresolved_even_no_ties"]+=n*(a!=b and q==0 and all(abs(i)<=2 for i in [b-a]))
    fixture=[]
    for group in bags.values():
        for (a,x),u in group.items():
            for (b,y),v in group.items():
                if a<b and x==y and order(a,b)!=0:
                    fixture=[u,v,a,b]
                    break
            if fixture:break
        if fixture:break
    out.pop("unresolved_even_no_ties",None)
    print(json.dumps(dict(metrics=dict(out),fixture=fixture),indent=2))
if __name__=="__main__":main()
