from itertools import product
from collections import Counter
import json

def canonical(pages,n):
    h={}
    for page in pages:
        for i,t,v in page:
            if i in h and h[i]!=(t,v):return None
            h[i]=(t,v)
    if set(h)!=set(range(n)):return None
    r=[(i,*h[i]) for i in range(n)]
    if not all(a[1]<=b[1] for a,b in zip(r,r[1:])):return None
    return r
def cut(rows):
    s=0
    for _,t,v in rows:
        s+=v
        if abs(s)>=3:return t,(1 if s>0 else -1)
    return None

def run():
    assert canonical([[(0,1,1)],[(0,1,-1)]],1) is None
    assert canonical([[(0,1,1)],[(2,3,-1)]],3) is None
    out=Counter();examples={}
    for word in product((-1,1),repeat=8):
        r=[(i,i+1,x) for i,x in enumerate(word)]
        expected=cut(r)
        for k in range(1,8):
            for d in range(min(k,3)+1):
                a,b=r[:k],r[k-d:]
                f=canonical((a,b),len(r));assert f==r
                out['cases']+=1
                got=cut(a+b)
                key=None
                if got and not expected:key='false_cut'
                elif expected and not got:key='lost_cut'
                elif got and expected and got[1]!=expected[1]:key='different_sign'
                elif got and expected and got[0]!=expected[0]:key='different_clock'
                if key:
                    examples.setdefault(key,dict(word=word,cut=k,overlap=d,correct=expected,naive=got))
                    out[key]+=1
    return dict(counts=out,fixtures=examples)
if __name__=='__main__':print(json.dumps(run(),indent=2))
