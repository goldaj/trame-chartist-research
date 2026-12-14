from itertools import product
from collections import Counter
import json
def path(w):
    x=y=a=0;z=[]
    for u,v in w:
        a+=x*v-y*u;x+=u;y+=v;z.append((x,y,a))
    return z
def combine(a,b):
    x,y,A=a;u,v,B=b
    return x+u,y+v,A+B+x*v-y*u
def event(p,step):
    return next(((i,int(x>0)-int(x<0)) for i,(_,_,x) in p if abs(x)>=2),None)
def run():
    C=Counter();E={};W={}
    for p in product(((0,0),(-1,0),(1,0),(0,-1),(0,1)),repeat=6):
        F=path(p);a,b,c=(path(p[i:i+2])[-1] for i in (0,2,4));q=(a,b,c)
        z=combine(combine(a,b),c);assert z==combine(a,combine(b,c))==F[-1] and combine(a,b)==F[3] and a==F[1]
        f=event(enumerate(F,1),1);g=event(zip((2,4,6),(a,combine(a,b),z)),2)
        C['cases']+=1;C['fine_emits']+=bool(f);C['boundary_emits']+=bool(g)
        C['omitted']+=bool(f and not g);C['sign_changed']+=bool(g and f[1]!=g[1]);C['date_changed']+=bool(g and f[0]!=g[0])
        assert not g or (f and f[0]<=g[0])
        old=W.setdefault(q,(p,f))
        if (old[1] is None)!=(f is None):E.setdefault('same_blocks_different_emission',dict(blocks=q,first=old,other=(p,f)))
        if f and old[1] and f[1]!=old[1][1]:E.setdefault('same_blocks_opposite_first_side',dict(blocks=q,first=old,other=(p,f)))
    assert 'same_blocks_different_emission' in E
    return dict(counts=C,examples=E)
if __name__=='__main__':print(json.dumps(run(),indent=2))
