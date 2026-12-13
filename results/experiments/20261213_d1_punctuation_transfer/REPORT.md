# J+1 — Le découpage imbriqué ne bat pas TWIN en transfert

Sur **1 096 cibles communes BTC** 2019–21, avec 727 jours TRAIN purgés, **52,122 % contre 55,103 % TWIN**. Les signes proviennent de 24 corps horaires réellement clôturés, avec une heure de garde avant l’origine et aucun prix de la réserve.

| Lecture | Précision directionnelle équilibrée |
|---|---:|
| TWIN | 55,103 % |
| Directions statiques par demi-journée | 52,992 % |
| + comptes et résidus | 51,022 % |
| + dernière coupure ±2 | 51,585 % |
| + dernière coupure ±3 (principal) | 52,122 % |
| + signes des coupures | 50,712 % |

L’horodatage du second parseur ajoute **+0,537 point** au premier, mais IC 95 % mensuel **[−1,127 ; +2,164] points**, 40 corrections et 34 dégradations. Le bras complet en temps, sans signes ajoutés, reste **−2,981 points** sous TWIN [−5,242 ; −0,827] ; aucune année au-dessus de TWIN. Même direction qualitative qu’à [H+1](../20261213_h1_nested_punctuation_replay/REPORT.md) : le second temps peut améliorer une famille sous-performante sans produire une amélioration contre le repère.

[Protocole avant score](PROTOCOL.md), version `e0a111357004b05aec717fcc20a3ddcd7167b252`. Précontrôle UTC à trois dates passé. Deux exécutions, agrégats reproduits ; aucun prix ni prévision par cas publié.

```python
import csv,gzip,json
from array import array
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.triscope import SOURCE
H=3600;D=24*H;END=1640995200;MON=int(np.datetime64('2019','s').astype(int))
f=Path('daily39/private_predictions.npz')
assert sha256(f.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(f) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
assert len(t)==1826 and (np.diff(t)==D).all() and (t%D==0).all() and t.max()<END
src=Path('input/BTCUSD_bitstamp_hourly_2012-2026.csv.gz')
assert sha256(src.read_bytes()).hexdigest()==SOURCE
tt=array('q'); ss=array('b')
with gzip.open(src,'rt') as f:
    rd=csv.reader(f);assert next(rd)[:6]==['datetime_utc','open','high','low','close','volume']
    for row in rd:
        z=int(datetime.fromisoformat(row[0]).timestamp())+H
        if z>=END:break
        assert z%H==0 and row[0].endswith('+00:00') and (not tt or z>tt[-1])
        o,c,v=float(row[1]),float(row[4]),float(row[5])
        assert min(o,c)>0 and v>=0
        tt.append(z);ss.append(((c>o)-(c<o)) if v else 0)
tt=np.asarray(tt);ss=np.asarray(ss)
want=t[:,None]-D-H-np.arange(23,-1,-1)*H
j=np.minimum(np.searchsorted(tt,want),len(tt)-1)
ok=(tt[j]==want).all(1);w=ss[j]
assert np.all(want[:,-1]<t-D) and (want%H==0).all()
def encode(w):
    stat=[w[:,:12].mean(1),w[:,12:].mean(1),(w==0).mean(1)]
    count=[];times=[];last=[]
    for k in (2,3):
        residue=np.zeros(len(w)); n=np.zeros(len(w)); end=np.zeros(len(w)); s=np.zeros(len(w))
        for i,col in enumerate(w.T,1):
            residue+=col; hit=abs(residue)==k
            n+=hit; end[hit]=i/24; s[hit]=np.sign(residue[hit]);residue[hit]=0
        count.extend([n,residue]);times.append(end);last.append(s)
    return np.column_stack(stat+count+times+last)

toy=np.zeros((1,24),dtype=int);toy[0,:4]=[1,0,1,1]
assert encode(toy)[0,3:9].tolist()==[1,1,1,0,3/24,4/24]
X=encode(w)
ev=t>=MON; train=(t<MON-3*D)&ok; matched=ev&ok
assert train.sum()>600 and matched.sum()>1000
yy=y[ev].astype(bool); base=q[ev]>p[ev]; baseline=q[ev]
pred={'twin':base}
for tag,d in dict(static=3,counts=7,first=8,both_time=9,also_sign=11).items():
    tr=X[train,:d]; mu=tr.mean(0);sd=np.maximum(1e-8,tr.std(0));u=(tr-mu)/sd
    target=y[train]-q[train]
    beta=np.linalg.solve(u.T@u/len(u)+.1*np.eye(d),u.T@(target-target.mean())/len(u))
    score=baseline.copy(); score[ok[ev]]=np.clip(score[ok[ev]]+.5*((X[matched,:d]-mu)/sd)@beta,0,1)
    pred[tag]=score>p[ev]
_,g=np.unique(t[ev].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213); sample=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=yy==v)[sample].sum(axis=1) for v in (0,1)])
assert (den>0).all()
def ba(d,z):return float((d[z].mean()+(~d[~z]).mean())/2)
def contrast(d,b):
    delta=(d==yy).astype(int)-(b==yy).astype(int)
    s=np.array([np.bincount(g,weights=(yy==v)*delta)[sample].sum(axis=1) for v in (0,1)])
    return dict(correct=int((delta==1).sum()),harm=int((delta==-1).sum()),ci=np.quantile((s/den).mean(axis=0),[.025,.975]).tolist())
res={k:dict(pooled=ba(d,yy),matched=ba(d[ok[ev]],yy[ok[ev]]),**contrast(d,base)) for k,d in pred.items()}
yrs=t[ev].astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
for k,d in pred.items():res[k]['annual']=[ba(d[yrs==i],yy[yrs==i]) for i in [2019,2020,2021]]

print(json.dumps(dict(train=int(train.sum()),matched=int(matched.sum()),n=len(yy),res=res,marginal=contrast(pred['both_time'],pred['first'])),sort_keys=True))
```
