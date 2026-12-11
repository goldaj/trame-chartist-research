"""Independent projection-extrema and phase checks of diameter witnesses."""
import itertools,json
from functools import lru_cache
import numpy as np
from research.trame_parallel.gram_diameter_norm_witness_break import endpoint,event

@lru_cache(None)
def pts(w):
    x=y=0;p=[(x,y)]
    for j in w:
        x+=1 if j>=2 else -1
        y+=1 if j in (0,3) else -1
        p.append((x,y))
    return p
def witness(p,mode):
    best=-1;ans=set()
    for i,j in itertools.combinations(range(len(p)),2):
        a,b=(p[i][k]-p[j][k] for k in (0,1))
        v=a*a+b*b if mode=="e" else abs(a)+abs(b) if mode=="m" else max(abs(a),abs(b))
        if v>best:best=v;ans={(i,j)}
        elif v==best:ans.add((i,j))
    return ans
@lru_cache(None)
def verify(w):
    p=pts(w);q=[(a+b,a-b) for a,b in p]
    ea=witness(p,"e"); en=witness(q,"e")
    man=witness(p,"m"); zoom=witness(p,"i")
    assert ea==en and man==witness(q,"i") and zoom==witness(q,"m")
    for mode,z in (("L1",man),("Linf",zoom)):
        e,t,*_=endpoint(w,mode)
        assert e==ea and t==z
    return bool(ea&man),bool(ea&zoom)
def cut(w,k):
    for n in range(4,len(w)+1):
        if verify(w[:n-1])[k] and not verify(w[:n])[k]: return n
    return 0
def run():
    hits=[0,0];common=0;direct={};cross={};shift=0
    for w in itertools.product(range(4),repeat=8):
        a,b=cut(w,0),cut(w,1)
        assert a==event(w)[0] and b==event(w,"Linf")[0]
        hits[0]+=bool(a);hits[1]+=bool(b);common+=bool(a and b)
        if a:
            _,_,x,y=endpoint(w[:a]);_,_,i,j=endpoint(w[:a-1]);k=str((x-i,y-j));direct[k]=direct.get(k,0)+1
        if b:
            _,_,x,y=endpoint(w[:b],"Linf");_,_,i,j=endpoint(w[:b-1],"Linf");k=str((x-i,y-j));cross[k]=cross.get(k,0)+1
    print(json.dumps(dict(hits=hits,both=common,increment_l1=direct,increment_linf=cross),sort_keys=True,indent=2))
if __name__=="__main__":run()
