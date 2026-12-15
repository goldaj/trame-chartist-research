import sys,json,hashlib
from pathlib import Path
import numpy as np
H=3600;D=24*H;MID=1577836800;END=1640995200
def read(f,h):
    f=Path(f);assert hashlib.sha256(f.read_bytes()).hexdigest()==h
    return np.load(f)
d=read(sys.argv[1],'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')
h=read(sys.argv[2],'a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01')
t=d['t'];y=d['y'].astype(bool);p=d['prior'];B=d['additive'];o=t-D
q=h['t'];hy=h['y'].astype(bool);hp=h['prior'];hb=h['cut']>hp
hv=np.column_stack([h[k]>hp for k in ('min15','min5','only_h1')])
ha=np.any(hv!=hb[:,None],axis=1)
assert len(o)==1826 and len(q)==43800 and max(t)<END and max(q)<END
assert np.all(o%D==0) and np.all(q%H==0) and np.all(np.diff(o)>0) and np.all(np.diff(q)>0)
def state(t1,Q,Y,R,A):
    req=t1-H*np.arange(48,0,-1)
    assert req[-1]<t1
    k=np.minimum(np.searchsorted(Q,req),len(Q)-1)
    if not np.array_equal(Q[k],req):return None
    h=((Y[k]!=R[k])*2-1)*A[k]
    return (h[-24:].sum(),h[:24].sum(),sum(Y[k][-24:]!=R[k][-24:]))
oo=1609459200
assert state(oo,q,hy,hb,ha)==state(oo,q,np.where(q>=oo,~hy,hy),hb,ha)
s=B>p
expected={'additive':.5452056249238236,'only_volume':.5346139411514126,'only_price':.5176705053525593,'hours3':.5117393072505427}
for k,z in expected.items():
    c=(d[k]>p)==y;assert abs((c[y].mean()+c[~y].mean())/2-z)<1e-14
V=np.column_stack([d[k] for k in ('only_volume','only_price','hours3')])
opp=(V>p[:,None])!=s[:,None];cnt=opp.sum(1)
alt=V[np.arange(len(o)),np.argmax(opp,axis=1)]
F=[state(k,q,hy,hb,ha) for k in o];ok=np.array([v is not None for v in F]);e=np.array([v or [0]*3 for v in F])
use=ok&(cnt>0);tr=use&(t<MID)
a={'mask':np.zeros(len(s),int)}
edges={};tr_all=ok&(t<MID)
for k,i in [('recent',0),('daylag',1),('error',2)]:
    cut=np.quantile(e[tr_all,i],[1/3,2/3])
    a[k]=np.searchsorted(cut,e[:,i],side='right');edges[k]=cut.tolist()
M={'TWIN':B};tab={};best={}
for name,extra in a.items():
    K=np.column_stack([s,cnt>1,extra])
    w=np.where(y,.5/sum(y[tr]),.5/sum(~y[tr]))
    sels=np.zeros(len(y),bool);nb=[];supported=[]
    for k in np.unique(K[tr],axis=0):
        m=np.all(K==k,axis=1);train=tr&m;n=sum(train);r=s!=y
        prec=w[train&r].sum()/w[train].sum()
        if n>=20:supported.append(float(prec))
        if n>=20 and prec>.55:
            sels|=m&use;nb.append(dict(state=k.tolist(),train=int(n),precision=float(prec)))
    M[name]=np.where(sels,alt,B)
    tab[name]=nb;best[name]=max(supported) if supported else None
out={'n_train_candidates':int(sum(tr)),'terciles':edges,'accepted_train_groups':tab,'best_supported_group':best,'parts':{}}
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    Y=y[m];base_hit=s[m]==Y;wt=np.where(Y,.5/sum(Y),.5/sum(~Y))
    _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,Q in M.items():
        w=Q[m];hit=(w>p[m])==Y;diff=hit.astype(int)-base_hit.astype(int)
        num=np.stack([np.bincount(g,weights=diff*Y),np.bincount(g,weights=diff*~Y)],axis=1)
        R[k]=dict(ba=float(wt@hit),brier=float(np.square(w-Y).mean()),fix=int(sum(diff==1)),harm=int(sum(diff==-1)),
                ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['parts'][yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),disagreements=int(sum(m&use)),
       oracle_limit=float(wt@(base_hit|use[m])),arms=R)
print(json.dumps(out,indent=2))
