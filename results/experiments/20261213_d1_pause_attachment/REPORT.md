# J+1 — Les pauses de corps horaires sont trop rares pour tester le motif

Sur 1 096 cibles communes BTC (2019–21), seulement **4 fenêtres** ont une pause intérieure close, et seulement **2** valeurs du champ diffèrent du témoin de longueurs inversées. Les corps horaires nuls ne sont pas un proxy dense des temps d’attente. De nouvelles décisions peuvent tout de même apparaître sur d’autres jours parce que les coefficients des champs communs sont réajustés en présence de ce champ. Attribuer l’ensemble des quatre différences de décision au motif serait donc erroné.

| Lecture | BA équilibrée |
|---|---:|
| TWIN | 55,103 % |
| Statique seul | 53,077 % |
| Statique + association réelle | 52,992 % |
| Statique + pauses inversées | 52,783 % |

L’association réelle vaut **+0,209 point** vs inversée, sur trois corrections et une dégradation (IC mensuel [0 ; +0,516] point). Elle reste sous le témoin statique et **−2,111 points** sous TWIN. Aucun gain directionnel attribuable aux pauses à H1. Pour J+1, on peut examiner le même motif sur une horloge minute au sein de la journée, ou arrêter si le motif est encore trop rare à marge commune ; il ne faut pas le faire porter par les coefficients des témoins. Code et réserve inchangés.

[Protocole avant score](PROTOCOL.md), version `ddcd8249ef70be9ded09d516d8008a90db31cae4`. Précontrôle UTC à trois dates passé. Aucun prix ni prévision par cas publié.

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
def features(w):
    a=np.flatnonzero(w); n=len(w)
    head=int(a[0]) if a.size else n
    tail=n-1-int(a[-1]) if a.size else 0
    z=np.diff(a)-1;total=int(z.sum())
    s=w[a[:-1]]
    return [w[:12].mean(),w[12:].mean(),total/n,z.max(initial=0)/n,head/n,tail/n,
            s@z/max(1,total),s@z[::-1]/max(1,total)]
toy=np.zeros(24,dtype=int);toy[[2,5,6]]=[1,-1,1]
v=features(toy);assert v[6:]==[1,-1] and features(-toy)[6:]==[-1,1]
X=np.array([features(row) for row in w]);assert np.isfinite(X).all()
ev=t>=MON; train=(t<MON-3*D)&ok; matched=ev&ok
assert train.sum()>600 and matched.sum()>1000
yy=y[ev].astype(bool); base=q[ev]>p[ev]; baseline=q[ev]
pred={'twin':base}
for tag,d in dict(static=range(6),real=range(7),reversed=[0,1,2,3,4,5,7]).items():
    cols=list(d); tr=X[train][:,cols]; mu=tr.mean(0);sd=np.maximum(1e-8,tr.std(0));u=(tr-mu)/sd
    target=y[train]-q[train]
    beta=np.linalg.solve(u.T@u/len(u)+.1*np.eye(len(cols)),u.T@(target-target.mean())/len(u))
    score=baseline.copy(); score[ok[ev]]=np.clip(score[ok[ev]]+.5*((X[matched][:,cols]-mu)/sd)@beta,0,1)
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

print(json.dumps(dict(train=int(train.sum()),matched=int(matched.sum()),n=len(yy),res=res,marginal=contrast(pred['real'],pred['reversed']),emission=int((X[matched,2]>0).sum()), different_measure=int((X[matched,6]!=X[matched,7]).sum())),sort_keys=True))
```
