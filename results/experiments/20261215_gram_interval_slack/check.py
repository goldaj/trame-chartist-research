from itertools import product
from collections import Counter
import json
WIDTHS={'uniform':(3,3,3),'high_tail':(1,2,6),'low_tail':(6,2,1)}
names=list(WIDTHS)
def sign(x):return (x>0)-(x<0)
def new(word,verbose=False):
    a=0
    count=[0,0,0];plus=minus=0
    C={k:(0,0,0) for k in names}
    first={k:(None,None) for k in names}
    for i,x in enumerate(word,1):
        a+=10*x
        if x:count[abs(x)-1]+=1;plus+=x>0;minus+=x<0
        if not (plus and minus and plus+minus>=3):continue
        for k,r in WIDTHS.items():
            B=sum(h*w for h,w in zip(count,r))
            cap=30+r[-1]
            lo,hi=a-B,a+B
            s=int(lo>0)-int(hi<0)
            s1=int(lo>cap)-int(hi< -cap)
            # The extrema are realizable, also if the next move is ±max.
            assert s==((sign(lo)) if sign(lo)==sign(hi) else 0)
            assert s1==((sign(lo-cap)) if sign(lo-cap)==sign(hi+cap) else 0)
            C[k]=(s,s1,B)
            p,q=first[k]
            first[k]=(p or ((i,s) if s else None),q or ((i,s1) if s1 else None))
    return C,first,bool(plus and minus and plus+minus>=3)
R={k:Counter() for k in names};cross=Counter();examples={}
for w in product(range(-3,4),repeat=6):
    f,a,eligible=new(w)
    if not eligible:continue
    cross['qualified']+=1
    inv,inv_a,_=new(tuple(-x for x in w))
    for k in names:
        s,h,b=f[k]
        assert inv[k]==(-s,-h,b)
        assert not h or h==s
        e,j=a[k]
        assert not j or (e and e[0]<=j[0])
        if e:assert new(w[:e[0]]+(3,)*(6-e[0]))[1][k][0]==e
        if j:assert new(w[:j[0]]+(-3,)*(6-j[0]))[1][k][1]==j
        z=R[k]
        z['final_sign_cert']+=bool(s);z['final_persistence_1']+=bool(h)
        z['emit_sign_cert']+=bool(e);z['emit_persistence_1']+=bool(j)
        z['final_sign_unset_after_early']+=bool(e and not s)
    budgets={f[k][2] for k in names}
    if len(budgets)==1:
        cross['same_consumed_budget']+=1
        assert len({f[k][0] for k in names})==1
    cross['any_final_cert_diff']+=len({f[k][0] for k in names})>1
    cross['any_final_horizon_diff']+=len({f[k][1] for k in names})>1
    cross['any_prefix_time_or_sign_diff']+=len({a[k][0] for k in names})>1
    if len({f[k][0] for k in names})>1 and 'budget_shift' not in examples:
        examples['budget_shift']=[w,f]
print(json.dumps(dict(metrics=R,compare=cross,examples=examples),indent=2))
