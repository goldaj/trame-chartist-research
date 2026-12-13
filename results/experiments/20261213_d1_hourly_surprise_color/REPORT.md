# J+1 — Les surprises horaires déjà connues ne battent pas TWIN

Sur **1 096 cibles quotidiennes**, **1 093** ont deux fenêtres horaires complètes (réelle et témoin retardé), et **541** montrent des surprises moyennes de signes opposés entre les deux moitiés de la fenêtre récente. TRAIN : 724 jours après purge et masques.

| Variante | Sur les 1 093 mêmes jours | Avec repli, 1 096 jours |
|---|---:|---:|
| TWIN | **55,164 %** | **55,103 %** |
| Retournement des surprises horaires | 54,895 % | 54,835 % |
| Différence sans exiger retournement | 54,379 % | 54,319 % |
| Retournement du jour antérieur | 53,890 % | 53,833 % |
| Moyenne non ordonnée | 53,487 % | 53,431 % |

Contre TWIN, le candidat fait **quatre corrections et sept torts** ; IC mensuel de l’écart **[−0,978 ; +0,498] point**. Il fait mieux que les trois témoins numériquement, mais les écarts ordonné vs moyenne et vs retardé restent incertains (IC couvrant zéro). Les nombreuses émissions ne se transforment qu’en **11 décisions nouvelles** face à TWIN. Il ne faut pas augmenter la correction à la vue de ce résultat : ce serait une nouvelle hypothèse sur une cohorte déjà lue.

[Protocole avant score](PROTOCOL.md), version `91be10057e04f7b083697ca72c81df960fae8b99`. Précontrôle UTC à trois dates passé. La première exécution a arrêté avant ajustement sur une assertion de couverture totale trop stricte ; trois replis déjà prévus sont conservés sans changer la cible. Horloges, empreintes et invariance au suffixe contrôlées. Ni réserve, ni prix ou résultats par cas publiés.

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
X=np.c_[enc(s),enc(r)[:,2]]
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
for label,k in dict(flat=0,all_delta=1,flip=2,delayed_flip=3).items():
    sd=max(1e-8,X[train,k].std());z=X[train,k]/sd
    beta=np.mean(z*res)/(np.mean(z*z)+.1)
    w=baseline.copy(); w[ok[ev]]=np.clip(w[ok[ev]]+.5*X[matched,k]/sd*beta,0,1)
    pred[label]=w>p[ev]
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

print(json.dumps(dict(train=int(train.sum()),matched=int(matched.sum()),n=len(yy),nflip=int((X[matched,2]!=0).sum()),res=res,
    ordered=contrast(pred['flip'],pred['flat']),lagged=contrast(pred['flip'],pred['delayed_flip'])),sort_keys=True))
```