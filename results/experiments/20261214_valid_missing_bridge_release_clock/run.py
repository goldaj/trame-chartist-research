from itertools import product,combinations
from collections import Counter
import json

def at(w):
    n=len(w);s=e=sw=ew=0
    for i,x in enumerate(w,1):
        a=2*i-n-1
        if x is None:e+=1;ew+=abs(a)
        else:s+=x;sw+=a*x
    if s>e and sw< -ew:return -1
    if s< -e and sw>ew:return 1
    return 0
def parse(w):
    for n in range(4,len(w)+1):
        s=at(w[:n])
        if s:return n,s
    return 0,0
def fills(w):
    j=[i for i,x in enumerate(w) if x is None]
    for vs in product((-1,0,1),repeat=len(j)):
        u=list(w)
        for i,v in zip(j,vs):u[i]=v
        yield tuple(u)
def bound(w,j,b,n,premature=False):
    if n<=j:return at(w[:n])
    if n==j+1 and not premature:return at(w[:n])
    pairs=[(x,b-x) for x in (-1,0,1) if abs(b-x)<=1]
    S=sum(x for x in w[:n] if x is not None)
    W=sum((2*i-n-1)*x for i,x in enumerate(w[:n],1) if x is not None)
    ps=[x+(y if n>j+1 else 0) for x,y in pairs]
    ws=[(2*(j+1)-n-1)*x+((2*(j+2)-n-1)*y if n>j+1 else 0) for x,y in pairs]
    if S+min(ps)>0 and W+max(ws)<0:return -1
    if S+max(ps)<0 and W+min(ws)>0:return 1
    return 0
def first(w,j,b,pr):
    return next(((n,s) for n in range(4,9) if (s:=bound(w,j,b,n,pr))), (0,0))
def main():
    c=Counter();fixture=None
    for j in range(7):
        for other in product((-1,0,1),repeat=6):
            w=other[:j]+(None,None)+other[j:]
            indep=parse(w)
            for b in range(-2,3):
                candidates=[z for z in fills(w) if sum(z[j:j+2])==b]
                c['cases']+=1
                for n in range(4,9):
                    live=candidates if n>=j+2 else tuple(fills(w))
                    signs={at(z[:n]) for z in live}
                    assert bound(w,j,b,n)==(next(iter(signs)) if len(signs)==1 else 0)
                br=first(w,j,b,False);leak=first(w,j,b,True)
                c['bridge_closes']+=bool(br[0])
                c['independent_closes']+=bool(indep[0])
                c['bridge_recovers']+=bool(br[0]) and not indep[0]
                c['bridge_earlier']+=0<br[0]<indep[0]
                c['premature_only_or_earlier']+=bool(leak[0]) and (not br[0] or leak[0]<br[0])
                if leak[0] and (not br[0] or leak[0]<br[0]) and fixture is None:
                    fixture=dict(w=w,joined_sum=b,join_at=j+2,causal=br,noncausal=leak)
                assert not indep[0] or 0<br[0]<=indep[0]
    print(json.dumps(dict(metrics=c,fixture=fixture),indent=2))
if __name__=="__main__":main()
