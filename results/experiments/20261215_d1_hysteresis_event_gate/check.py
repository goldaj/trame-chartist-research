import sys,json,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes();s=raw.decode()
exec(compile(s[:s.index('a=P[:,2]')],str(src),'exec'))
q=P[:,3];v=obs[2][:,-2]>0
assert v.sum()==207
w=np.where(y,.5/sum(y),.5/sum(~y));assert abs(w@((q>p)==y)-.5470712672973166)<1e-12
margin=np.abs(logit(b)-logit(p));thr=np.median(margin[year<2019]);M1=np.unique(mo)
mask0=dict(TWIN=np.zeros(len(y),bool),full=np.ones(len(y),bool))
for k,a in [('event',v),('low',v&(margin<thr))]:
    t=a.copy()
    for m in M1:
        j=mo==m;t[j]=np.roll(a[j],7);assert sum(t[j])==sum(a[j])
    mask0[k]=a;mask0[k+'_rot']=t
R={}
for label,m in [('all',np.ones(len(y),bool)),('2020',year==2020),('2021',year==2021)]:
    Y=y[m];B=b[m];Q=q[m];p0=p[m];base=(B>p0)==Y
    ww=np.where(Y,.5/Y.sum(),.5/(~Y).sum());_,g=np.unique(mo[m],return_inverse=True)
    bs=np.stack([np.bincount(g,weights=~Y),np.bincount(g,weights=Y)],axis=1)
    pool=np.random.default_rng(20261213).integers(len(bs),size=(1000,len(bs)))
    den=bs[pool].sum(1)
    def score(v):
        T=np.stack([np.bincount(g,weights=v&~Y),np.bincount(g,weights=v&Y)],axis=1)
        return 100*(T[pool].sum(1)/den).mean(1)
    ref=score(base)
    R[label]={}
    for name,M in mask0.items():
        a=np.where(M[m],Q,B);good=(a>p0)==Y
        R[label][name]=dict(n=int(sum(M[m])),ba=float(ww@good),brier=float(np.mean((a-Y)**2)),
            fix=int(sum(good&~base)),harm=int(sum(~good&base)),CIpp=np.quantile(score(good)-ref,[.025,.975]).tolist())
print(json.dumps(dict(prep_sha=hashlib.sha256(raw).hexdigest(),threshold=float(thr),scores=R),indent=2))
