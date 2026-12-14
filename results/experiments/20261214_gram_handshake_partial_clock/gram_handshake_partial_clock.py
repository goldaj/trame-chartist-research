from itertools import product
from collections import Counter
import json
INIT=(0,0,0,0,None)
def step(s,a,b,t,rev):
    old,k,reply,side,event=s
    if event:return s
    if k and t-k>4:k=reply=side=0
    for which in ((1,0) if rev else (0,1)):
        if which==0 and a:
            if old*a<0:k=t;reply=0;side=a
            elif k and reply and a==side:return old,k,reply,side,(t,a,k,reply)
            old=a
        if which==1 and b and k:reply=t if b==side else 0
    return old,k,reply,side,None
def line(p,choice):
    s=INIT
    for t,((a,b),c) in enumerate(zip(p,choice),1):s=step(s,a,b,t,c)
    return s[-1]
def run():
    C=Counter();E={}
    symbols=tuple(product((-1,0,1),repeat=2))
    for p in product(symbols,repeat=5):
        S={INIT};choice=[]
        for t,(a,b) in enumerate(p,1):
            c=(False,True) if a and b else (False,)
            choice.append(c);S={step(x,a,b,t,k) for k in c for x in S}
        F={s[-1] for s in S}
        assert F=={line(p,c) for c in product(*choice)}
        C['cases']+=1
        H={line(p,(False,)*5),line(p,(True,)*5)}
        C['uniform_incomplete']+=H!=F
        C['uniform_false_no_event']+=H=={None} and F!=H
        C['uniform_false_exact']+=len(H)==1 and None not in H and len(F)>1
        C['uniform_false_guaranteed_event']+=None not in H and None in F
        C['guaranteed_event']+=None not in F
        R={e[:2] if e else None for e in F}
        rh={e[:2] if e else None for e in H}
        C['uniform_false_guaranteed_sign_time']+=len(rh)==1 and None not in rh and len(R)>1
        C['guaranteed_sign_time']+=len(R)==1 and None not in R
        C['all_strict']+=None not in F and all(k<r<t for t,a,k,r in F)
        if H!=F:E.setdefault('missing',dict(word=p,uniform=sorted(map(str,H)),possible=sorted(map(str,F))))
        if H=={None} and F!=H:E.setdefault('false_none',dict(word=p,uniform=sorted(map(str,H)),possible=sorted(map(str,F))))
        if len(H)==1 and None not in H and len(F)>1:E.setdefault('false_exact',dict(word=p,uniform=sorted(map(str,H)),possible=sorted(map(str,F))))
    return dict(counts=C,examples=E)
if __name__=='__main__':print(json.dumps(run(),indent=2))
