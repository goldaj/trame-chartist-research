# J+1 — Le retour des erreurs horaires n’ajoute pas de valeur établie

Même 1 096 cibles, 1 093 fenêtres valides, 724 TRAIN. La bascule des moyennes apparaît **541 fois** avec le résidu CUT, **311** avec les directions observées et **444** avec les probabilités CUT seules ; résidu et observation diffèrent de signe ou d’activation **230 fois**. La somme algébrique des deux sources est vérifiée avant le parseur, mais le seuil de bascule est non linéaire : une différence de représentation est possible.

| Source du mot « surprise » | BA sur 1 096 origines |
|---|---:|
| TWIN | **55,103 %** |
| Résidu complet | 54,835 % |
| Direction réalisée seulement | 54,506 % |
| Probabilité CUT seulement | 55,005 % |

Le résidu fait **+0,329 point** sur la direction seule, huit corrections et quatre torts, IC par mois **[−0,285 ; +0,906]**. Il ne bat ni la probabilité seule ni TWIN. La différence de quelques décisions ne qualifie pas un nouveau canal directionnel. La seule information non contenue dans les deux briques est la façon de les combiner dans le parseur ; ne pas présenter le résidu comme une source extérieure aux données de prix. Aucun fit supplémentaire prévu sur ce lot.

[Protocole avant score](PROTOCOL.md), version `5304b67a6d7f79bcdf690b04da19346ba3537f79`. Même garde UTC et mêmes empreintes, repli mathématiquement vérifié pour motif nul, aucune cible future ni réserve.

```python
import csv,gzip,json
from array import array
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.triscope import validate_minute_sources
H=3600; END=1640995200
root=Path('input')

p=Path('daily39/private_predictions.npz')
assert sha256(p.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(p) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
D=86400
assert len(t)==1826 and (np.diff(t)==D).all() and (t%D==0).all() and t.max()<END
f=Path('exotic54/private_predictions.npz')
assert sha256(f.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
with np.load(f) as a:ht,hy,hq=[a[k] for k in ('t','y','cut')]
assert len(ht)==43800 and ht.max()<END
def gather(end,signal):
    want=end[:,None]-H*np.arange(23,-1,-1)
    i=np.minimum(np.searchsorted(ht,want),len(ht)-1)
    assert (want[:,-1]==end).all()
    return signal[i],(ht[i]==want).all(1)
def enc(x):
    first=x[:,:12].mean(1);last=x[:,12:].mean(1); delta=last-first
    return np.c_[x.mean(1),delta,delta*(first*last<0)]
end=t-D-H; rh=hy.astype(float)-hq
s,ok=gather(end,rh);r,delay=gather(end-D,rh)
ok&=delay
ybar,py=gather(end,hy.astype(float)-.5)
pbar,pp=gather(end,.5-hq); assert np.allclose(ybar[ok]+pbar[ok],s[ok],rtol=0,atol=2e-16)
assert (py[ok]&pp[ok]).all()
X=np.c_[enc(s)[:,2],enc(ybar)[:,2],enc(pbar)[:,2]]
demo=np.r_[np.ones(12),-np.ones(12)][None,:]; assert enc(demo).tolist()==[[0,-2,-2]]
if ok.any():
    j=np.flatnonzero(ok)[0]
    tampered=np.where(ht>end[j],999.,rh)
    assert np.array_equal(gather(end[j:j+1],tampered)[0],s[j:j+1])
MON=int(np.datetime64('2019','s').astype(int))
ev=t>=MON;train=(t<MON-3*D)&ok;matched=ev&ok
assert train.sum()>600 and matched.sum()>1000
yy=y[ev].astype(bool); base=q[ev]>p[ev]; baseline=q[ev]
pred={'twin':base}
res=y[train]-q[train]
for label,k in dict(residual=0,observed_only=1,forecast_only=2).items():
    sd=max(1e-8,X[train,k].std());z=X[train,k]/sd
    beta=np.mean(z*res)/(np.mean(z*z)+.1)
    w=baseline.copy(); w[ok[ev]]=np.clip(w[ok[ev]]+.5*X[matched,k]/sd*beta,0,1)
    pred[label]=w>p[ev]; assert np.array_equal(pred[label][ok[ev]][X[matched,k]==0],base[ok[ev]][X[matched,k]==0])
_,g=np.unique(t[ev].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213); sample=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=yy==v)[sample].sum(axis=1) for v in (0,1)])
assert (den>0).all()
def ba(d,z):return float((d[z].mean()+(~d[~z]).mean())/2)
def contrast(d,b):
    delta=(d==yy).astype(int)-(b==yy).astype(int)
    s=np.array([np.bincount(g,weights=(yy==v)*delta)[sample].sum(axis=1) for v in (0,1)])
    return dict(correct=int((delta==1).sum()),harm=int((delta==-1).sum()),byclass=[{'correct':int(((delta==1)&(yy==k)).sum()),'harm':int(((delta==-1)&(yy==k)).sum())} for k in (0,1)],ci=np.quantile((s/den).mean(axis=0),[.025,.975]).tolist())
res={k:dict(pooled=ba(d,yy),matched=ba(d[ok[ev]],yy[ok[ev]]),**contrast(d,base)) for k,d in pred.items()}
yrs=t[ev].astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
for k,d in pred.items():res[k]['annual']=[ba(d[yrs==i],yy[yrs==i]) for i in [2019,2020,2021]]

print(json.dumps(dict(train=int(train.sum()),matched=int(matched.sum()),n=len(yy),nflip=[int((X[matched,k]!=0).sum()) for k in range(3)], res=res,
    main=contrast(pred['residual'],pred['observed_only']),different_modes=int((np.sign(X[matched,0])!=np.sign(X[matched,1])).sum())),sort_keys=True))
```
