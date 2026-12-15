from pathlib import Path
import sys,hashlib,json
import numpy as np
from research.token_grammar.triscope import fit
f=Path(sys.argv[1]);pin="26f6b4f9e345896665b6ee9f097582cdd85b36777c68b80cac1be639b301c26a"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
s=f.read_text();ns={};saved=sys.argv
try:
    sys.argv=[sys.argv[0],sys.argv[2]]
    exec(compile(s[:s.index('direction=np.sign')],str(f),'exec'),ns)
finally:sys.argv=saved
ds=ns['ds'].astype(int);M=ns['x'];D=86400
ref=Path("daily39/private_predictions.npz");fpin="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
assert hashlib.sha256(ref.read_bytes()).hexdigest()==fpin
with np.load(ref) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
assert len(t)==1826 and t.max()<1640995200 and np.all(t%D==0)
o=t//D-1
lo,hi=[int(np.datetime64(j,'D').astype(int)) for j in ('2018-12-24','2019-03-08')]
def tok(a,M):
    i=np.searchsorted(ds,a-10)
    if i<2 or i==len(ds) or ds[i]!=a-10 or np.any(np.diff(ds[i-2:i+1])>9):return None
    if np.any((ds[i-2:i+1]>=lo)&(ds[i-2:i+1]<=hi)):return None
    w=M[i-2:i+1];v=w[:,1:]/w[:,:1]
    def d(k):
        j=2
        return np.r_[v[k,j],v[k,j]-v[k-1,j],(w[k,j+1]-w[k-1,j+1])/w[k-1,0],
                     (v[k]-v[k-1])[[0,1,3]]]
    ang=2*np.pi*float(ds[i]%365.2425)/365.2425
    return np.r_[(ds[i]-int(np.datetime64('1970-01-05','D').astype(int)))%7,ds[i]-ds[i-1],
                 np.sin(ang),np.cos(ang),d(2),d(1)]
raw=[tok(a,M) for a in o]
ok=np.array([v is not None for v in raw]);X=np.array([v if v is not None else np.zeros(16) for v in raw])
for i in np.flatnonzero(ok)[::9]:
    alt=M.copy();alt[ds>o[i]-10,1:]*=2
    np.testing.assert_equal(tok(o[i],alt),X[i])
feat={'calendar':X[:,:4],'managed':X[:,:7],'full':X[:,:10],'delay':np.c_[X[:,:4],X[:,10:]]}
P={'TWIN':q.copy(),**{k:q.copy() for k in feat}}
Y=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
for yr in range(2017,2022):
    tr=ok&(t<int(np.datetime64(str(yr),'s').astype(int))-20*D)
    ev=ok&(Y==yr)
    if sum(tr)>=35 and np.any(ev):
        for k,f in feat.items():P[k][ev]=fit(f,q,y,tr,ev)
def ba(c,z):return float((c[z].mean()+c[~z].mean())/2)
hit={k:(v>p)==y for k,v in P.items()}
mo=t.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(mo==j) for j in np.unique(mo)]
rng=np.random.default_rng(20261215)
draws=[np.concatenate([groups[x] for x in rng.integers(len(groups),size=len(groups))]) for _ in range(1200)]
scores={}
for k,h in hit.items():
    c=hit['TWIN'];age=hit['calendar']
    scores[k]=dict(ba=ba(h,y),active_ba=ba(h[ok],y[ok]),brier=float(np.square(P[k]-y).mean()),repair=int(sum(h&~c)),harm=int(sum(~h&c)),
       ci_vs_calendar=np.quantile([100*(ba(h[x],y[x])-ba(age[x],y[x])) for x in draws],[.025,.975]).tolist(),
       by_year={str(j):ba(h[Y==j],y[Y==j]) for j in range(2017,2022)})
print(json.dumps(dict(reference=fpin,n=len(t),active=int(sum(ok)),future_checks=len(np.flatnonzero(ok)[::9]),scores=scores),indent=2))
