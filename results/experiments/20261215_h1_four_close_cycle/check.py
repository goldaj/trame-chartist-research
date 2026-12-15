from pathlib import Path
import sys,hashlib,json
import numpy as np
from research.token_grammar.triscope import fit
f=Path(sys.argv[1]);pin="bab95be428eb8012aba9471158fa6093d53e5813e7f9fe545e5776daaa1e6821"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
s=f.read_text().replace('A=[]','A=[];ready=[]').replace('if all(P[d]==s for P in prev):A.append([np.log(f[d]/f[s])*10000 for f in Q])','if all(P[d]==s for P in prev):\n        ready.append(d);A.append([np.log(f[d]/f[s])*10000 for f in Q])')
saved=sys.argv;ns={}
try:
    sys.argv=[sys.argv[0],*saved[2:]]
    exec(compile(s[:s.index('out={}')],str(f),'exec'),ns)
finally:sys.argv=saved
c=np.rint(ns["A"]).astype(int)
dates=np.array(ns["ready"],dtype='datetime64[D]').astype(int)
D=86400
ref=Path("exotic54/private_predictions.npz");fpin="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
assert hashlib.sha256(ref.read_bytes()).hexdigest()==fpin
with np.load(ref) as z:t,y,p,q=[z[k] for k in ('t','y','prior','cut')]
assert len(t)==43800 and t.max()<1640995200 and np.all(t%3600==0)
o=(t-3600)//D
U,inv=np.unique(o,return_inverse=True)
G=ns['G'];fn=ns['decide']
def tok(a,M):
    i=np.searchsorted(dates,a-2,side='right')-1
    if i<0 or a-dates[i]>7:return None
    h=M[i];O=[]
    for k in ('chain','cycle','full','twin'):
        _,v=fn(h,G[k]);O.extend([int(v is not None),*[int(v is not None and j in v) for j in range(4)]])
    assert O[:5]==O[15:]
    return np.r_[a-dates[i],np.sign(h),O[:15]]
raw=[tok(a,c) for a in U]
okday=np.array([v is not None for v in raw]);Z=np.array([v if v is not None else np.zeros(20) for v in raw]);ok=okday[inv];X=Z[inv]
for i in np.flatnonzero(okday)[::59]:
    alt=c.copy();alt[dates>U[i]-2]=[4,-1,50,-400]
    np.testing.assert_equal(tok(U[i],alt),Z[i])
feat={'common':X[:,:5],'chain':X[:,:10],'cycle':np.c_[X[:,:5],X[:,10:15]],'full':np.c_[X[:,:5],X[:,15:20]]}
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
    c0=hit['CUT'];r=hit['chain']
    scores[k]=dict(ba=ba(h,y),brier=float(np.square(P[k]-y).mean()),repair=int(sum(h&~c0)),harm=int(sum(~h&c0)),
       ci_vs_chain=np.quantile([100*(ba(h[x],y[x])-ba(r[x],y[x])) for x in draws],[.025,.975]).tolist(),
       by_year={str(j):ba(h[Y==j],y[Y==j]) for j in range(2017,2022)})
print(json.dumps(dict(reference=fpin,n=len(t),active=int(sum(ok)),future_checks=len(np.flatnonzero(okday)[::59]),
   qualified_by_encoding=[int(X[:,i].sum()) for i in (5,10,15)],scores=scores),indent=2))
