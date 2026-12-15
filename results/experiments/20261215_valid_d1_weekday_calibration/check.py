from pathlib import Path
import json,hashlib
import numpy as np
from research.token_grammar.triscope import fit
f=Path('daily39/private_predictions.npz');pin="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
with np.load(f) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
assert len(t)==1826 and t.max()<1640995200 and np.all(t%86400==0)
o=t//86400-1
day=(o-int(np.datetime64('1970-01-05','D').astype(int)))%7
months=o.astype('datetime64[D]').astype('datetime64[M]')
# each offset determined only by the date identifier and fixed seed
offset=np.array([np.random.default_rng(np.random.SeedSequence([20261215,int(m)])).integers(7) for m in months.astype(int)])
X=dict(simple=np.c_[day==4,day>=5].astype(float),all_days=np.eye(7)[day],sham=np.eye(7)[(day+offset)%7])
P={'TWIN':q.copy(),**{k:q.copy() for k in X}}
Y=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
for yr in range(2017,2022):
   tr=(t<int(np.datetime64(str(yr),'s').astype(int))-20*86400);ev=Y==yr
   if sum(tr)<90:continue
   for k,v in X.items():P[k][ev]=fit(v,q,y,tr,ev)
hit={k:(v>p)==y for k,v in P.items()}
def ba(v,m):return float((v[y&m].mean()+v[~y&m].mean())/2)
def evaluation(m):
 _,g=np.unique(months[m],return_inverse=True)
 yy=y[m];B=hit['TWIN'][m];W=hit['sham'][m]
 M=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
 J=np.random.default_rng(20261215).integers(len(M),size=(1200,len(M)));Q=M[J].sum(1)
 def ci(a,b):
    d=a.astype(int)-b.astype(int)
    R=np.c_[np.bincount(g,weights=d*yy),np.bincount(g,weights=d*~yy)]
    return np.quantile(100*(R[J].sum(1)/Q).mean(1),[.025,.975]).tolist()
 S={}
 for k,h in hit.items():
    u=h[m]
    S[k]=dict(ba=ba(h,m),brier=float(np.square(P[k][m]-yy).mean()),repair=int(sum(u&~B)),harm=int(sum(~u&B)),
              ci_twin=ci(u,B),ci_sham=ci(u,W),annual={str(j):ba(h,Y==j) for j in np.unique(Y[m])})
 return S
print(json.dumps(dict(pin=pin,primary=evaluation(Y>=2018),full=evaluation(Y>=2017)),indent=2))
