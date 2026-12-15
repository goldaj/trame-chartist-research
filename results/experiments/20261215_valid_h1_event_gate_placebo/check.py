import sys,json,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes();s=raw.decode()
exec(compile(s[:s.index('R={}')],str(src),'exec'))
D={}
T=np.quantile(mar[z['tr']],[1/3,2/3])
rng=np.random.default_rng(20261215)
for year in (2020,2021):
    m=yr==year
    Y=y[m];B=base[m]>pr[m];Q=pref[m]>pr[m];ref=B==Y;h=Q==Y;d=B!=Q
    ww=np.where(Y,.5/Y.sum(),.5/(~Y).sum());old=float(ww@ref)
    gate=v[m].sum(1)>=2;a=gate&d
    G=o[m].astype('datetime64[s]').astype('datetime64[M]')
    tier=np.digitize(mar[m],T)
    def score(p0):return float(ww@(ref^(p0&d)))
    actual=score(gate);R={}
    for mode,c,eligible in [('activation',gate,np.ones(len(Y),bool)),('switch',a,d)]:
        cells=[np.flatnonzero(eligible&(G==q)&(B==b)&(tier==j)) for q in np.unique(G) for b in (True,False) for j in range(3)]
        cells=[j for j in cells if len(j)];assert sum(map(len,cells))==sum(eligible)
        pool=[]
        for _ in range(256):
            p0=np.zeros(len(Y),bool)
            for i in cells:p0[i]=np.roll(c[i],int(rng.integers(len(i))));assert sum(c[i])==sum(p0[i])
            pool.append(score(p0))
        v0=np.asarray(pool)
        R[mode]=dict(nontrivial=int(sum(0<sum(c[i])<len(i) for i in cells)),med=float(np.median(v0)),
             range90=np.quantile(v0,[.05,.95]).tolist(),as_good=int(sum(v0>=actual-1e-12)))
    D[year]=dict(base=old,actual=actual,activated=int(sum(gate)),switched=int(sum(a)),results=R)
print(json.dumps(dict(R=D,thresholds=T.tolist()),indent=2))
