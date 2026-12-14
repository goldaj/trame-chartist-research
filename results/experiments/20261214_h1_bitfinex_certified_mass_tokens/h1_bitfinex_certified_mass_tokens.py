from datetime import datetime,timezone
from decimal import Decimal
from collections import Counter
import math,hashlib,json,sys
from pathlib import Path
import numpy as np
PRED_SHA='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
def digest(s):return hashlib.sha256(s).hexdigest()
def measure(rows,cut):
    bags={}
    for _,t,v,_ in rows:
        if t>=cut:continue
        P,N=bags.get(t,(Decimal(0),Decimal(0)))
        bags[t]=(P+max(v,0),N+max(-v,0))
    def vote(s):return int(s>=Decimal('.55'))-int(s<=Decimal('.45'))
    total=Decimal(0); p=lo=hi=ab=ba=Decimal(0)
    n=ambiguous=bursts=lastv=lastA=lastB=0
    last=None
    for t,(P,N) in sorted(bags.items()):
        r=P+N;a=Decimal(0);total+=r
        while a<r:
            u=min(r-a,1-p);z=a+u
            lo+=max(0,u-N);hi+=min(u,P)
            ab+=max(0,min(z,P)-a)
            ba+=max(0,z-max(a,N))
            a=z;p+=u
            if p==1:
                assert lo<=ab<=hi and lo<=ba<=hi
                n+=1;bursts+=int(last==t);last=t
                vl=vote(lo);vu=vote(hi)
                ambiguous+=int(vl!=vu)
                lastv=vl if vl==vu else 0
                lastA,lastB=vote(ab),vote(ba)
                p=lo=hi=ab=ba=Decimal(0)
    assert total==n+p
    raw=sum(P-N for P,N in bags.values())
    return n,ambiguous,bursts,lastv,lastA,lastB,int(raw>=1)-int(raw<=-1)
def main(directory,manifest,ref):
    root,manifest,ref=map(Path,(directory,manifest,ref))
    m=json.loads(manifest.read_text())
    for f in sorted(root.glob('lot*.json')):m.update(json.loads(f.read_text())['lot'])
    assert len(m)==432
    D=Decimal
    assert measure([(1,1,D('.7'),0),(2,1,D('-.7'),0)],2)[:6]==(1,1,0,0,1,-1)
    assert measure([(1,1,D('2.25'),0),(2,3,D('-10'),0)],3)[:6]==(2,0,1,1,1,1)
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
        obs.append((t,measure(data,(t-5*60)*1000),measure(data,(t-10*60)*1000)))
    counts=Counter(k[:4] for k in pinned)
    assert counts=={'2019':109,'2020':104,'2021':116}
    assert digest(ref.read_bytes())==PRED_SHA
    with np.load(ref,allow_pickle=False) as g:
        tt=g['t'];assert tt.max()<1640995200 and np.all(np.diff(tt)>0)
        t=np.array([r[0] for r in obs])
        z,i,j=np.intersect1d(tt,t+3600,return_indices=True)
        assert len(z)==329
        labels=g['y'].astype(bool); base=g['cut']>g['prior']
    keep=t[j]>=1577836800
    i,j=i[keep],j[keep]
    Y=labels[i];B=base[i];ok=B==Y
    ww=.5/np.bincount(labels.astype(int))[labels.astype(int)]
    w=.5/np.bincount(Y.astype(int))[Y.astype(int)]
    G=np.unique(t[j]//86400,return_inverse=True)[1]
    den=np.stack([np.bincount(G,weights=Y==v) for v in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def assess(m,z):
        p=np.where(m&(z!=0),z>0,B)
        d=(p==Y).astype(int)-ok.astype(int)
        sums=np.stack([np.bincount(G,weights=d*(Y==v)) for v in (False,True)])
        return dict(n=int(m.sum()),repairs=int((d>0).sum()),harms=int((d<0).sum()),ba=float(w@ok+w@d),
           glo=float(ww@(base==labels)+ww[i]@d),oracle=float(ww@(base==labels)+ww[i]@(m&~ok)),
           ci=np.quantile(.5*(sums[:,boot].sum(-1)/den[:,boot].sum(-1)).sum(axis=0),[.025,.975]).tolist())
    out=dict(verified=dict(counts),pin=digest(json.dumps(pinned,sort_keys=True).encode()),n=len(j),days=int(den.shape[1]),cut=float(w@ok))
    for k,i0 in (('5',1),('10',2)):
        n,amb,bursts,V,A,C,Z=np.asarray([obs[k][i0] for k in j]).T
        m=V!=0
        out[k]=dict(tokens=int(n.sum()),ambiguity=int(amb.sum()),same_millisecond=int(bursts.sum()),origin_has_token=int((n>0).sum()),
            cert=assess(m,V),AB=assess(A!=0,A),BA=assess(C!=0,C),net=assess(Z!=0,Z),
            net_matched=assess(m,Z),witness_disagrees=int((A!=C).sum()),
            witnesses_agree_noncert=int(((A==C)&(A!=0)&~m).sum()))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main(*sys.argv[1:])
