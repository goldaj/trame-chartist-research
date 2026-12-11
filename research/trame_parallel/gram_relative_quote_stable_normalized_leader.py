"""Relative-quote reversal while the volatility-normalized leader is unchanged."""
import itertools,json
from collections import Counter
STEP=(-3,-2,-1,1,2,3)
def sign(x):return (x>0)-(x<0)
def event(w,kind="main",vol=(1,2)):
    last=None
    for i,(a,b) in enumerate(w,1):
        sa,sb=sign(a),sign(b)
        common=sa if sa==sb else 0
        actual=sign(a-b);norm=sign(a*vol[1]-b*vol[0])
        if last is not None:
            c,r,n=last
            actual_flip=r*actual<0;norm_flip=n*norm<0
            ok=actual_flip and c==common!=0 and n==norm!=0
            if kind=="raw":ok=actual_flip
            if kind=="same":ok=actual_flip and c==common!=0
            if kind=="norm":ok=norm_flip and c==common!=0
            if ok:return i,common,actual,norm
        last=(common,actual,norm)
    return 0,0,0,0
def run():
    counts={k:Counter() for k in ("main","raw","same","norm","equal_vol")};opp=0
    for w in itertools.product(tuple(itertools.product(STEP,repeat=2)),repeat=3):
        for k,r in counts.items():
            z=event(w,"main",(1,1)) if k=="equal_vol" else event(w,k)
            r[z[0]]+=1
        z=event(w);v=event(tuple((-x,-y) for x,y in w))
        assert z[0]==v[0]
        if z[0]:
            assert z[1:]==tuple(-x for x in v[1:])
            assert event(w[:z[0]])==z
    x=((2,3),(2,1)); y=((2,1),(2,3))
    assert event(x)==(2,1,1,1) and event(y)==(2,1,-1,1)
    print(json.dumps(dict(hist=counts,fixture=[x,y],fixture_results=[event(x),event(y)]),sort_keys=True,indent=2))
if __name__=="__main__":run()
