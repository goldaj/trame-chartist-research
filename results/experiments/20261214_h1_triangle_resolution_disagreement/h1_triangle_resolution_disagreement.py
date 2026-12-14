from valid_gold_numeraire_area import load,area,emit
from pathlib import Path
import numpy as np,json,sys
def build(dirs):
    GS=[load(x,dirs) for x in ('BTCUSDT','ETHUSDT','PAXGUSDT')]
    T=set.intersection(*(set(g) for g in GS))
    W=[k for k in sorted(T) if all(k-i*3600 in T for i in range(7))]
    P=np.log(np.asarray([[[g[k-h*3600] for h in range(6,-1,-1)] for k in W] for g in GS]))*1e4
    A,B,C=np.diff(P,axis=2);X=A-C;Y=B-C
    exact=area(X,Y)
    X2=X.reshape(-1,3,2);Y2=Y.reshape(-1,3,2)
    outer=area(X2.sum(axis=2),Y2.sum(axis=2))
    inc=X2[:,:,0]*Y2[:,:,1]-Y2[:,:,0]*X2[:,:,1]
    end=outer+np.cumsum(inc,axis=1)
    assert np.allclose(end,exact[:,1::2],rtol=0,atol=1e-8)
    return np.asarray(W),exact,end,outer,np.sign((A-B).sum(axis=1))
from hashlib import sha256
def run(ref,dirs):
    hours,F,G,H,ratio=build(dirs)
    assert sha256(ref.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(ref,allow_pickle=False) as g:
        tt=g['t'];assert tt.max()<1640995200 and np.all(np.diff(tt)>0)
        i=np.searchsorted(tt,hours+7200);j=np.minimum(i,len(tt)-1);keep=(i<len(tt))&(tt[j]==hours+7200);k=j[keep]
        t=tt[k];y=g['y'][k].astype(bool);cut=g['cut'][k]>g['prior'][k]
    _,b=np.unique(t//604800,return_inverse=True)
    K=b.max()+1;i=np.random.default_rng(20261214).integers(K,size=(2048,K));w=lambda v:np.bincount(b,weights=v,minlength=K)[i].sum(axis=1)
    def score(p,q):
        d=(p==y).astype(int)-(q==y).astype(int)
        return dict(BA=float((p[y].mean()+(~p[~y]).mean())/2),repair=int((d==1).sum()),harm=int((d==-1).sum()),
                    ci95_delta=np.quantile(.5*(w(d*y)/w(y)+w(d*~y)/w(~y)),[.025,.975]).tolist())
    _,f=emit(F[keep],400);_,g=emit(G[keep],400);_,h=emit(H[keep],400)
    Q={}
    for k,m in (('opposed',f*h<0),('exact_confirms_fine',(f*h<0)&(f==g))):
        V={k:np.where(m&(u!=0),u>0,cut) for k,u in (('fine',f),('approx',h),('ratio',ratio[keep]))}
        Q[k]=dict(active=int(m.sum()),arms={k:score(v,cut) for k,v in V.items()},fine_vs_approx=score(V['fine'],V['approx']),fine_vs_ratio=score(V['fine'],V['ratio']))
    return dict(n=len(t),cut=score(cut,cut)['BA'],scores=Q)
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1]),list(map(Path,sys.argv[2:]))),indent=2))
