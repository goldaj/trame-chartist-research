from pathlib import Path
import sys,hashlib,io,contextlib,json
import numpy as np
from research.token_grammar.triscope import fit
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=="201f1245f7e4b26e1eafe4e6862bf7dabca153db740a494001d6e10fe8436a83"
s=p.read_text();ns={};before=sys.argv
try:
    sys.argv=[sys.argv[0],*sys.argv[2:]]
    exec(compile(s[:s.index('assert len(old)')],str(p),'exec'),ns)
finally:sys.argv=before
table=[(d,v[0],v[2],v[3]) for d,v in sorted(ns['V'].items()) if d>='2008-01-01' and min(v[0],v[2],v[3])>0]
date=np.asarray([u[0] for u in table],dtype='datetime64[D]').astype(int)
M=np.array([v[1:] for v in table])
D=86400
f=Path("exotic54/private_predictions.npz");fpin="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
assert hashlib.sha256(f.read_bytes()).hexdigest()==fpin
with np.load(f) as z:t,y,p,q=[z[k] for k in ('t','y','prior','cut')]
assert len(t)==43800 and t.max()<1640995200 and np.all(t%3600==0)
o=(t-3600)//D
U,inv=np.unique(o,return_inverse=True)
def tok(a,M):
    i=np.searchsorted(date,a-2,side='right')-1
    if i<21 or a-date[i]>7 or np.any(np.diff(date[i-21:i+1])>5):return None
    U=np.log(M[i-21:i+1]);v=U[:,2]-U[:,1]
    def d(k):return [v[k],v[k]-v[k-1],np.sign(v[k]-v[k-20:k]).mean()]
    return np.r_[a-date[i],U[-1,0]-U[-2,0],d(21),d(20)]
raw=[tok(a,M) for a in U]
okday=np.array([v is not None for v in raw]);Z=np.array([v if v is not None else np.zeros(8) for v in raw]);ok=okday[inv];X=Z[inv]
for i in np.flatnonzero(okday)[::57]:
    alt=M.copy();alt[date>U[i]-2,1:]*=np.array([3,5])
    np.testing.assert_equal(tok(U[i],alt),Z[i])
feat={'close_age':X[:,:2],'premium':X[:,:5],'delay':np.c_[X[:,:2],X[:,5:]]}
P={'CUT':q.copy(),**{k:q.copy() for k in feat}}
Y=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
for yr in range(2017,2022):
    tr=ok&(t<int(np.datetime64(str(yr),'s').astype(int))-20*D)
    ev=ok&(Y==yr)
    if sum(tr)>=2160 and np.any(ev):
        for k,f in feat.items():P[k][ev]=fit(f,q,y,tr,ev)
def ba(c,z):return float((c[z].mean()+c[~z].mean())/2)
hit={k:(v>p)==y for k,v in P.items()}
mo=t.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(mo==j) for j in np.unique(mo)]
rng=np.random.default_rng(20261215)
draws=[np.concatenate([groups[x] for x in rng.integers(len(groups),size=len(groups))]) for _ in range(1200)]
scores={}
for k,h in hit.items():
    c=hit['CUT'];age=hit['close_age']
    scores[k]=dict(ba=ba(h,y),brier=float(np.square(P[k]-y).mean()),repair=int(sum(h&~c)),harm=int(sum(~h&c)),
       ci_vs_age=np.quantile([100*(ba(h[x],y[x])-ba(age[x],y[x])) for x in draws],[.025,.975]).tolist(),
       by_year={str(j):ba(h[Y==j],y[Y==j]) for j in range(2017,2022)})
print(json.dumps(dict(reference=fpin,n=len(t),active=int(sum(ok)),future_checks=len(np.flatnonzero(okday)[::57]),scores=scores),indent=2))
