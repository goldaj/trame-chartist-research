from datetime import datetime,timezone
from decimal import Decimal
from collections import Counter
import math,hashlib,json,sys
from pathlib import Path
import numpy as np
PRED_SHA='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
def digest(s):return hashlib.sha256(s).hexdigest()
def measure(rows,cut):
    picks=[r for r in rows if r[1]<cut]
    if not picks:return (0,0.)
    flow=sum(r[2] for r in picks)
    t0=min(r[1] for r in picks); t1=max(r[1] for r in picks)
    P0=[r[3] for r in picks if r[1]==t0];P1=[r[3] for r in picks if r[1]==t1]
    d=math.log(float((min(P1)+max(P1))/(min(P0)+max(P0))))
    return (int(flow>=1)-int(flow<=-1),d)
def quorum(x,k):
    return int(x.count(1)>=k)-int(x.count(-1)>=k)
def main(directory,manifest,ref):
    root,manifest,ref=map(Path,(directory,manifest,ref))
    m=json.loads(manifest.read_text())
    for f in sorted(root.glob('lot*.json')):m.update(json.loads(f.read_text())['lot'])
    assert len(m)==432
    assert quorum([1,1,1],3)==1 and quorum([1,1,-1],3)==0 and quorum([1,1,-1],2)==1
    assert measure([(1,1,1,100),(2,2,1,101)],3)[0]==1 and measure([(1,1,1,100),(2,2,1,101)],2)[1]==0
    obs=[]; pinned={}
    for f in sorted((root/'cache').glob('*.json')):
        k=f.stem
        if k not in m or not m[k]['valid']:continue
        X=f.read_bytes()
        if digest(X)!=m[k]['sha256']:continue
        t=int(datetime.strptime(k,'%Y%m%dT%H').replace(tzinfo=timezone.utc).timestamp())
        assert 1546300800<t<1640995200
        data=json.loads(X,parse_float=Decimal)
        assert len(data)==m[k]['rows'] and len({r[0] for r in data})==len(data)
        assert all((t-17*60)*1000<=r[1]<(t-5*60)*1000 and r[2]!=0 and r[3]>0 for r in data)
        pinned[k]=m[k]['sha256']
        obs.append((k[:8],int(k[-2:]),measure(data,(t-5*60)*1000)))
    counts=Counter(k[:4] for k in pinned)
    assert counts=={'2019':109,'2020':104,'2021':116}
    H={}
    for d,h,v in obs:
        assert h in (1,7,13,19)
        H.setdefault(d,{})[h]=v
    C=[]
    from itertools import product
    for yr,mo,day in product((2020,2021),range(1,13),(4,14,24)):
        d=f'{yr}{mo:02}{day:02}'
        origin=int(datetime.strptime(d,'%Y%m%d').replace(tzinfo=timezone.utc).timestamp())+86400
        assert origin%86400==0 and origin+86400<1640995200
        s=list(H.get(d,{}).values());n=len(s);a=[x[0] for x in s]
        q=quorum(a,3) if n>=3 else 0
        C.append((origin,n,q if n==4 else 0,q if n==3 else 0,quorum(a,2) if n==3 else 0,np.sign(sum(x[1] for x in s))))
    assert digest(ref.read_bytes())==PRED_SHA
    with np.load(ref,allow_pickle=False) as g:
        tt=g['t'];assert tt.max()<1640995200 and np.all(tt%86400==0) and np.all(np.diff(tt)>0)
        t=np.array([r[0] for r in C])
        z,i,j=np.intersect1d(tt,t+86400,return_indices=True)
        assert len(z)==len(C)==72
        labels=g['y'].astype(bool); base=g['additive']>g['prior']
    Y=labels[i];B=base[i];ok=B==Y
    ww=.5/np.bincount(labels.astype(int))[labels.astype(int)]
    w=.5/np.bincount(Y.astype(int))[Y.astype(int)]
    G=np.unique((t[j]+3*86400)//604800,return_inverse=True)[1]
    den=np.stack([np.bincount(G,weights=Y==v) for v in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def assess(m,z):
        p=np.where(m&(z!=0),z>0,B)
        d=(p==Y).astype(int)-ok.astype(int)
        sums=np.stack([np.bincount(G,weights=d*(Y==v)) for v in (False,True)])
        return dict(n=int(m.sum()),repairs=int((d>0).sum()),harms=int((d<0).sum()),ba=float(w@ok+w@d),
           glo=float(ww@(base==labels)+ww[i]@d),oracle=float(ww@(base==labels)+ww[i]@(m&~ok)),
           ci=np.quantile(.5*(sums[:,boot].sum(-1)/den[:,boot].sum(-1)).sum(axis=0),[.025,.975]).tolist())
    n,complete,partial,loose,price=np.asarray([C[k][1:] for k in j]).T
    assert np.all((complete==0)|(partial==0))
    union=complete+partial
    out=dict(verified=dict(counts),pin=digest(json.dumps(pinned,sort_keys=True).encode()),n=len(j),weeks=int(den.shape[1]),local_twin=float(w@ok),
             coverage=np.bincount(n.astype(int),minlength=5).tolist(),complete=assess(complete!=0,complete),partial=assess(partial!=0,partial),
             extended=assess(union!=0,union),loose=assess(loose!=0,loose),same_price=assess(union!=0,price),
             price_partial=assess(partial!=0,price),same_price_loose=assess(loose!=0,price))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main(*sys.argv[1:])
