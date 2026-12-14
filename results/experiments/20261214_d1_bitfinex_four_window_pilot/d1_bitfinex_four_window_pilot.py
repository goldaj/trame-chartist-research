from h1_bitfinex_first_passage_pilot import gate,passage
from datetime import datetime,timezone
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import numpy as np,json,sys
def vote(xs):
    return int(xs.count(1)>=3)-int(xs.count(-1)>=3)
def run(archive,ref):
    C,G=gate(archive);assert G['admitted']
    assert sha256(ref.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    D=defaultdict(dict)
    for k,(t,P) in C.items():D[k[:8]][int(k[-2:])]=passage(P,(t-300)*1000)
    with np.load(ref,allow_pickle=False) as g:
        t=g['t'];assert t.max()<1640995200 and np.all(t%86400==0) and np.all(np.diff(t)>0)
        y0=g['y'].astype(bool);cut=g['additive']>g['prior']
    R=[]
    for d,H in sorted(D.items()):
        if set(H)!={1,7,13,19}:continue
        origin=int(datetime.strptime(d,'%Y%m%d').replace(tzinfo=timezone.utc).timestamp())+86400
        assert origin%86400==0
        j=np.searchsorted(t,origin+86400)
        if j==len(t) or t[j]!=origin+86400:continue
        a,b=zip(*H.values())
        R.append((int(d[:4]),origin,j,vote(list(a)),vote(list(b))))
    P=np.asarray(R,dtype='int64');pools={}
    for y in (2019,2020,2021,'2020–21'):
        X=P[(P[:,0]>=2020) if y=='2020–21' else (P[:,0]==y)]
        i=X[:,2];a,b=X[:,3:].T;y1=y0[i];q=cut[i]
        _,g=np.unique((X[:,1]+3*86400)//604800,return_inverse=True)
        K=g.max()+1;r=np.random.default_rng(20261214).integers(K,size=(4096,K))
        w=lambda v:np.bincount(g,weights=v,minlength=K)[r].sum(axis=1)
        n1,n0=w(y1),w(~y1);ok=(n1>0)&(n0>0)
        def s(f,b):
            d=(f==y1).astype(int)-(b==y1).astype(int)
            return dict(BA=float((f[y1].mean()+(~f[~y1]).mean())/2),repair=int((d==1).sum()),harm=int((d==-1).sum()),
                        ci95_delta=np.quantile(.5*(w(d*y1)[ok]/n1[ok]+w(d*~y1)[ok]/n0[ok]),[.025,.975]).tolist())
        shared=(a!=0)&(b!=0)
        O={}
        for tag,M in (('native',np.ones(len(X),bool)),('shared',shared)):
            u=np.where(M&(a!=0),a>0,q);v=np.where(M&(b!=0),b>0,q)
            O[tag]=dict(first=s(u,q),terminal=s(v,q),first_vs_terminal=s(u,v))
        pools[str(y)]=dict(n=len(X),weeks=int(K),valid_bootstrap=int(ok.sum()),n_up=int(y1.sum()),TWIN=s(q,q)['BA'],first_count=int(np.count_nonzero(a)),terminal_count=int(np.count_nonzero(b)),
                            shared=int(shared.sum()),opposed=int((a*b<0).sum()),arms=O)
    gl=[]
    for k in (3,4):
        q=cut.copy();X=P[(P[:,0]>=2020)&(P[:,k]!=0)];q[X[:,2]]=X[:,k]>0
        gl.append(float((q[y0].mean()+(~q[~y0]).mean())/2))
    return dict(manifest_sha256=G['manifest_sha256'],years=pools,global_fallback=gl)
if __name__=='__main__':print(json.dumps(run(*map(Path,sys.argv[1:])),indent=2))
