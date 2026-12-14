from itertools import product
import json
I=99
CLOSED=(4,0,False)
def step(s,x):
    a,r,q=s
    if s==CLOSED:return s
    if x==0:
        if a==0:return s
        return (a,1,q or r==1)
    if a==0:return x,0,False
    if x==a:return x,0,q
    return CLOSED if q else (x,0,False)

def bounds(w):
    a=b=I;states={(0,0,False)}
    for j,k in enumerate(w,1):
        states={step(s,x) for s in states for x in ((-1,0,1) if k==2 else (k,))}
        if a==I and CLOSED in states:a=j
        if b==I and states=={CLOSED}:b=j
    return a,b

def direct(w):
    prev=0;i=0; streak=loose=I
    for j,x in enumerate(w):
        if not x:continue
        if not prev:
            prev=x;i=j;continue
        if x==prev:continue
        mid=w[i+1:j]
        if loose==I and mid.count(0)>=2:loose=j+1
        if streak==I and any(a==b==0 for a,b in zip(mid,mid[1:])):streak=j+1
        prev=x;i=j
    return streak,loose

def run():
    out=dict(partial=0,ambiguous=0,observed=0,hist_early=0,dwell_closes=0,prefix_checks=0)
    for w in product((-1,0,1,2),repeat=7):
        a,b=bounds(w)
        holes=[j for j,x in enumerate(w) if x==2]
        times=[]
        for vals in product((-1,0,1),repeat=len(holes)):
            x=list(w)
            for i,z in zip(holes,vals):x[i]=z
            times.append(direct(x)[0])
        assert (a,b)==(min(times),max(times))
        out['partial']+=1
        out['ambiguous']+=int(a!=b)
        for j in range(8):
            assert bounds(w[:j])==tuple(s if s<=j else I for s in (a,b))
            out['prefix_checks']+=1
        if not holes:
            t,h=direct(w)
            assert h<=t
            out['observed']+=1
            out['hist_early']+=int(h<t)
            out['dwell_closes']+=int(t<I)
    assert direct((-1,0,-1,0,1))==(I,5)
    assert direct((-1,-1,0,0,1))==(5,5)
    return out
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
