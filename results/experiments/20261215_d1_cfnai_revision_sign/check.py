from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path
from hashlib import sha256
import numpy as np,sys,json
from scipy.special import expit,logit
D=86400
pins=['f8d82d487c08e0fb9cfdc10b960e338c7233b9b30e4f6bb2fc5d7f114f094111','1c5970c8c8350edb0d637da62a312884884e818d0faf7f5e71de22dc13a23b31','7fa4b7474f1d860b09b7ecb4a24cb16dd842303ae20fe56adfd0c0b2e4a727c7']
a=[]
for yr,s,pin in zip((2019,2020,2021),sys.argv[2:],pins,strict=True):
    b=Path(s).read_bytes();assert sha256(b).hexdigest()==pin
    v=json.loads(b)['releases'];assert len(v)==12
    for row in v:
        p=datetime.fromisoformat(row['release']+'T'+row['scheduled_utc']).replace(tzinfo=timezone.utc)
        assert p.year==yr and p.hour in (12,13) and p.minute==30
        x=Decimal(row['revision']);assert x.is_finite()
        a.append((int(p.timestamp()),int(x>0)-int(x<0)))
A=np.array(a)
assert len(A)==36 and (np.diff(A[:,0])>14*D).all()
def build(A,o,lag=0,previous=False):
    first=(A[:,0]//D+1)*D
    ready=first+lag*D
    k=np.searchsorted(ready,o,side='right')-1
    j=np.maximum(k,0)
    eligible=(k>=int(previous))&(o<ready[j]+7*D)
    assert np.all(A[j[eligible],0]<o[eligible])
    return np.where(eligible,A[np.maximum(k-int(previous),0),1],0), np.where(eligible,j,-1)
p0=Path(sys.argv[1]);assert sha256(p0.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
with np.load(p0) as j:t,y,p,base=[j[k] for k in ('t','y','prior','additive')]
o=t-D
assert len(o)==1826 and max(t)<1640995200 and np.all(np.diff(o)>0) and np.all(o%D==0)
edge=(A[2,0]//D+1)*D
tt=np.array([edge-D,edge,edge+6*D,edge+7*D])
assert build(A,tt)[1].tolist()==[-1,2,2,-1]
mut=A.copy();mut[3:,1]*=-1
np.testing.assert_equal(build(A,tt),build(mut,tt))
refs={n:build(A,o,lag,prev) for n,lag,prev in [('revision',0,False),('prevsign',0,True),('lag7',7,False)]}
# Previous edition has no value for the first release, so match direct and prevsign time masks.
m=(refs['revision'][1]>=0)&(refs['prevsign'][1]>=0)
refs['revision_matched']=(np.where(m,refs['revision'][0],0),np.where(m,refs['revision'][1],-1))
yr=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
ans={}
for YR in (2019,2020,2021):
    m=yr==YR;Y=y[m];B=base[m];P=p[m]
    ref=(B>P)==Y;w=np.where(Y,.5/sum(Y),.5/sum(~Y))
    _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    b=np.random.default_rng(20261215).integers(g.max()+1,size=(4096,g.max()+1))
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)[b].sum(1)
    r=dict(n=int(m.sum()),twin=float(w@ref),twin_brier=float(np.square(B-Y).mean()))
    for n,(s,e) in refs.items():
        z=(s[m]!=0)&((B>P)!=(s[m]>0))&(B!=P)
        Q=B.copy();Q[z]=expit(2*logit(P[z])-logit(np.clip(Q[z],1e-10,1-1e-10)))
        hit=(Q>P)==Y; assert np.all((hit!=ref)==z)
        d=hit.astype(int)-ref.astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)[b].sum(1)
        r[n]=dict(n_ed=int(len(set(e[m&(s!=0)]))),n_active=int(sum(m&(s!=0))),fix=int(sum(d==1)),harm=int(sum(d==-1)),
                  ba=float(w@hit),brier=float(np.square(Q-Y).mean()),pp95=(100*np.quantile((num/den).mean(1),[.025,.975])).tolist())
    ans[YR]=r
print(json.dumps(ans,indent=2))
