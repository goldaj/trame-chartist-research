# J+1 — Le jour de semaine ne corrige pas TWIN de façon stable

Sur les **1 095 mêmes cibles BTC** 2019–21, ajouter le résidu des jours homonymes, centré sur les 364 clôtures strictement passées, donne **51,642 % contre 55,062 % TWIN**. Les 227 corrections coûtent 263 erreurs nouvelles. L’écart de **−3,420 points** a un IC 95 % apparié par mois **[−7,357 ; +0,628] points** ; aucun gain établi.

| Règle | Global | 2019 | 2020 | 2021 |
|---|---:|---:|---:|---:|
| TWIN | 55,062 % | 52,218 % | 56,696 % | 55,838 % |
| Même jour UTC | 51,642 % | 56,207 % | 49,057 % | 49,707 % |
| Jour suivant dans les archives passées | 52,368 % | 52,102 % | 52,656 % | 52,259 % |
| Résidu global seul | 50,630 % | 48,376 % | 53,639 % | 51,299 % |

2019 seul inciterait à retenir le filtre, sans transfert aux deux années suivantes. Le jour calendaire est utile comme **témoin** pour les éditions COT, pas comme correcteur établi. Les 1 095 cas se rapportent aux origines de prévision, non à des jours sélectionnés. Seuil annuel de TWIN inchangé, contrôle du suffixe futur passé, archive 2017–21 vérifiée. Ce test n’utilise aucun contenu COT et n’ouvre pas la réserve.

[Protocole préalable](PROTOCOL.md), version `6a03208791bd30003aaf8f83f0ad2daeecdd6bd0`.

```python
import numpy as np,json
from pathlib import Path
from hashlib import sha256
f=Path('daily39/private_predictions.npz')
assert sha256(f.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(f) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
D=86400
assert len(t)==1826 and (np.diff(t)==D).all() and (t%D==0).all() and t.max()<1640995200
assert set(y)=={0,1}
dates=(t//D-1).astype('datetime64[D]'); yrs=dates.astype('datetime64[Y]').astype(int)+1970
wd=(t//D-1+3)%7; ix=np.flatnonzero(yrs>=2019)
def adjust(t,wd,r,ix):
    out=[]
    for i in ix:
        js=np.arange(i-365,i-1); assert len(js)==364 and t[js[-1]]<t[i]-D
        g=r[js].mean(); same=r[js[wd[js]==wd[i]]]; off=r[js[wd[js]==(wd[i]+1)%7]]
        assert len(same)==len(off)==52
        out.append((same.mean()-g,g,off.mean()-g))
    return np.array(out)
a=adjust(t,wd,y-q,ix); reverse=y.copy();reverse[-9:]=1-reverse[-9:]
assert np.array_equal(a[:-9],adjust(t,wd,reverse-q,ix)[:-9])
m=q[ix]-p[ix]; yy=y[ix].astype(bool); base=m>0
_,g=np.unique(dates[ix].astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213); sample=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=yy==v)[sample].sum(axis=1) for v in (0,1)])
assert (den>0).all()
def ba(d,z):return float((d[z].mean()+(~d[~z]).mean())/2)
def stat(change):
    d=m+change>0
    delta=(d==yy).astype(int)-(base==yy).astype(int)
    s=np.array([np.bincount(g,weights=(yy==v)*delta)[sample].sum(axis=1) for v in (0,1)])
    return dict(ba=ba(d,yy),corrected=int((delta==1).sum()),harmed=int((delta==-1).sum()),
        ci=np.quantile((s/den).mean(axis=0),[.025,.975]).tolist(),
        annual=[ba(d[yrs[ix]==k],yy[yrs[ix]==k]) for k in (2019,2020,2021)])
print(json.dumps(dict(n=len(ix),base=stat(0),weekday=stat(a[:,0]),global_only=stat(a[:,1]),shifted=stat(a[:,2])),sort_keys=True))
```
