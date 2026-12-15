from pathlib import Path
import sys,hashlib,io,contextlib,json
import numpy as np
from research.token_grammar.triscope import fit
f=Path(sys.argv[1]);pin="4a01093a41267656ae22c7558d4813ac5e9dca253eec63b7463f0e9f2b5aa124"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
s=f.read_text();ns={};saved=sys.argv
try:
    sys.argv=[sys.argv[0],sys.argv[2]]
    exec(compile(s[:s.index(';L={}')],str(f),'exec'),ns)
finally:sys.argv=saved
mask=ns['dates']>=np.datetime64('2012-06-11')
date=ns['dates'][mask].astype(int)
V=ns['M'][mask]
assert np.all(V[:,:,0]>0) and np.all(V[:,:,1]>0)
M=np.log(V[:,:,1]/V[:,:,0])
D=86400
f=Path("exotic54/private_predictions.npz");fpin="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
assert hashlib.sha256(f.read_bytes()).hexdigest()==fpin
with np.load(f) as z:t,y,p,q=[z[k] for k in ('t','y','prior','cut')]
assert len(t)==43800 and t.max()<1640995200 and np.all(t%3600==0)
o=(t-3600)//D
U,inv=np.unique(o,return_inverse=True)
def tok(a,M):
    i=np.searchsorted(date,a-2,side='right')-1
    if i<21 or a>date[-1]+2 or a-date[i]>7 or np.any(np.diff(date[i-21:i+1])>5):return None
    def d(k):
        x=M[k]-np.median(M[k-20:k],axis=0)
        return x[0],x[2]-x[1],x[3]-x[1]
    total,b,c=d(i);_,e,f=d(i-1)
    return np.array([a-date[i],total,b,c,e,f])
raw=[tok(a,M) for a in U]
okday=np.array([v is not None for v in raw]);Z=np.array([v if v is not None else np.zeros(6) for v in raw]);ok=okday[inv];X=Z[inv]
for i in np.flatnonzero(okday)[::57]:
    alt=M.copy();alt[date>U[i]-2,:]*=3
    np.testing.assert_equal(tok(U[i],alt),Z[i])
feat={'age':X[:,:1],'total':X[:,:2],'rotation':X[:,:4],'delay':np.c_[X[:,:2],X[:,4:]]}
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
    c=hit['CUT'];age=hit['total']
    scores[k]=dict(ba=ba(h,y),active_ba=ba(h[ok],y[ok]),brier=float(np.square(P[k]-y).mean()),repair=int(sum(h&~c)),harm=int(sum(~h&c)),
       ci_vs_total=np.quantile([100*(ba(h[x],y[x])-ba(age[x],y[x])) for x in draws],[.025,.975]).tolist(),
       by_year={str(j):ba(h[Y==j],y[Y==j]) for j in range(2017,2022)})
print(json.dumps(dict(reference=fpin,n=len(t),active=int(sum(ok)),future_checks=len(np.flatnonzero(okday)[::57]),scores=scores),indent=2))
