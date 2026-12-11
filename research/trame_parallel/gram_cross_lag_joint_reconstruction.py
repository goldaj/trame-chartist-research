"""Two lead-lag counts reconstruct order that neither direction explains alone."""
import itertools,json
from functools import lru_cache
from collections import Counter
@lru_cache(None)
def sig(w):
    d=tuple(x>=2 for x in w);f=tuple(x in (0,3) for x in w)
    out=lambda a,b:sum(x and y for x,y in zip(a,b))
    # Row and column margins are determined by total counts and endpoints.
    key=(w[0],w[-1],*(w.count(x) for x in range(4)),out(d,d[1:]),out(f,f[1:]))
    return key,out(d,f[1:]),out(f,d[1:])
def build():
    m={}
    for n in range(3,9):
        cc=[Counter() for _ in range(4)]
        for w in itertools.product(range(4),repeat=n):
            t,a,b=sig(w)
            for j,u in enumerate((t,(t,a),(t,b),(t,a,b))):cc[j][u]+=1
        m[n]=cc
    return m
def classes(m,w):
    t,a,b=sig(w);c=m[len(w)]
    return c[0][t],c[1][t,a],c[2][t,b],c[3][t,a,b]
def event(m,w,mode="main"):
    old=classes(m,w[:3])[-1]
    for n in range(4,9):
        a,b,c,d=classes(m,w[:n])
        ok=d==1 and min(b,c)>1
        if mode=="either":ok=d==1 and a>1
        if mode=="leading":ok=b==1 and a>1
        if mode=="trailing":ok=c==1 and a>1
        if mode=="instant":
            if ok:return n,a,b,c
        elif ok and old>1:return n,a,b,c
        old=d
    return 0,0,0,0
def run():
    m=build();h={k:Counter() for k in ("main","either","leading","trailing","instant")};ex=None
    for w in itertools.product(range(4),repeat=8):
        for k in h:h[k][event(m,w,k)[0]]+=1
        n,a,b,c=event(m,w)
        if n and ex is None:
            v=w[:n];s=sig(v);example=[None,None]
            for u in itertools.product(range(4),repeat=n):
                q=sig(u)
                if u==v or q[0]!=s[0]:continue
                if q[1]==s[1]:example[0]=u
                if q[2]==s[2]:example[1]=u
            ex=dict(w=v,first_only_match=example[0],last_only_match=example[1],counts=classes(m,v),prior=classes(m,v[:-1]))
    print(json.dumps(dict(hist=h,example=ex),sort_keys=True,indent=2))
if __name__=="__main__":run()
