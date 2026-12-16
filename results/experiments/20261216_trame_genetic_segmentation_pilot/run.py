import itertools as it,json
import numpy as np
from functools import lru_cache
GRID=(range(3),range(4,17),range(4,17),range(3),range(3))
G=list(it.product(*GRID))
IX={g:i for i,g in enumerate(G)}
P=(2,11,14,2,2)
CAP=(0,999,8,0,0)
def predict(data,g):
    metric,a,cap,context,decoder=g
    size=len(data)
    tot=np.zeros(size,dtype=int);mov=tot.copy();hi=tot.copy();lo=tot.copy();age=tot.copy()
    last=tot.copy(); prev=tot.copy(); bound=tot.copy()+a
    for bit in data.T:
        tot+=bit; hi=np.maximum(hi,tot);lo=np.minimum(lo,tot);mov+=np.abs(bit);age+=1
        val=np.abs(tot) if metric==0 else mov if metric==1 else hi-lo
        close=(val>=bound)|(age>=cap)
        prev[close]=last[close];last[close]=np.sign(tot[close])
        if context:
            bound[close]=np.maximum(2,a+(2 if context==2 else -2)*last[close])
        for z in (tot,mov,hi,lo,age):z[close]=0
    return (last if decoder==0 else last+prev if decoder==1 else last-prev)>=0
def ba(p,y):
    return float((p[y].mean()+(~p[~y]).mean())*.5)
def complexity(g):
    m,a,c,k,d=g
    return (int(k!=0)+int(d!=0),a,c,g)
def read(s):
    rng=np.random.default_rng(s)
    vals=np.array([-3,-2,-1,1,2,3])
    tr=vals[rng.integers(6,size=(384,64))]
    mo=vals[rng.integers(6,size=(1536,64))]
    planted=predict(tr,P),predict(mo,P)
    yt=planted[0]^(rng.random(len(tr))<.2)
    ym=planted[1]^(rng.random(len(mo))<.2)
    yn=rng.integers(2,size=len(tr)).astype(bool),rng.integers(2,size=len(mo)).astype(bool)
    @lru_cache(maxsize=None)
    def tok(i):return predict(tr,G[i])
    @lru_cache(maxsize=None)
    def mon(i):return predict(mo,G[i])
    def choose(y,gen,seed):
        @lru_cache(maxsize=None)
        def rk(i): return -ba(tok(i),y),complexity(G[i])
        rg=np.random.default_rng(seed)
        perm=rg.permutation(len(G))
        seen={int(i):None for i in perm[:12]};cursor=12
        def unseen():
            nonlocal cursor
            while int(perm[cursor]) in seen:cursor+=1
            r=int(perm[cursor]);cursor+=1
            return r
        while len(seen)<72:
            c=None
            if gen:
                vis=list(seen)
                for _ in range(32):
                    a,b=[G[min(rg.choice(vis,3,replace=False),key=rk)] for _ in range(2)]
                    z=[a[k] if rg.integers(2)==0 else b[k] for k in range(5)]
                    j=int(rg.integers(5))
                    z[j]=int(rg.choice([q for q in GRID[j] if q!=z[j]]))
                    c=IX[tuple(z)]
                    if c not in seen:break
            if c is None or c in seen:c=unseen()
            seen[c]=None
        return min(seen,key=rk)
    out={}
    for mode,Y,hy in [('stable',yt,ym),('null',yn[0],yn[1])]:
        arms={}
        for name,gen in [('random',False),('genetic',True)]:
            p=[choose(Y,gen,seed) for seed in range(16)]
            vals=[ba(mon(i),hy) for i in p]
            z={'ba':vals,'median':float(np.median(vals)),'best':max(vals),
               'genomes':len(set(p)),'exact':[sum(G[i]==P for i in p),
                   sum(np.array_equal(tok(i),planted[0]) and np.array_equal(mon(i),planted[1]) for i in p)]}
            if mode=='stable':z['reverse_median']=float(np.median([ba(mon(i),~hy) for i in p]))
            arms[name]=z
        out[mode]=arms
    out['reference']={'cap':ba(predict(mo,CAP),ym),'plant':ba(planted[1],ym),
                      'stable_positive':int(ym.sum()),'null_positive':int(yn[1].sum())}
    return out
# On an open final interval, no unconfirmed residual is emitted.
assert predict(np.array([[1,-1,2],[-1,-1,-1]]),(0,16,16,0,0)).all()
assert not predict(np.array([[-1,-1,-1,-1,2]]),(0,16,4,0,0))[0]
print(json.dumps({s:read(s) for s in [20261216,20261217]},indent=2,sort_keys=True))
