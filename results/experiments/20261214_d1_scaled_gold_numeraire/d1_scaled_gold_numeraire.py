from valid_gold_numeraire_area import load,dt,area,emit
from pathlib import Path
from hashlib import sha256
import sys,json,numpy as np
def run(ref,dirs):
    Z=[load(x,dirs) for x in ('BTCUSDT','ETHUSDT','PAXGUSDT')]
    T=set.intersection(*(set(z) for z in Z))
    assert sha256(ref.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(ref,allow_pickle=False) as g:
        t=g['t'];assert t.max()<dt(13) and (t%86400==0).all()
        keep=np.array([all(s-86400-j*3600 in T for j in range(1,51)) for s in t])
        y=g['y'][keep].astype(bool);cut=g['additive'][keep]>g['prior'][keep];t=t[keep]
    Q=np.asarray([[[z[int(s-86400-j*3600)] for j in range(50,0,-1)] for s in t] for z in Z])
    R=np.diff(np.log(Q),axis=2);assert R.shape==(3,len(t),49)
    scale=np.abs(R[:2,:,1:25]).sum(axis=2).prod(axis=0)[:,None];assert (scale>0).all()
    A,B,C=R[:,:,25:];D=R[2,:,24:48]
    p=area(A,B)/scale;g=area(A-C,B-C)/scale;z=area(A-D,B-D)/scale
    _,b=np.unique((t+3*86400)//604800,return_inverse=True)
    K=b.max()+1;i=np.random.default_rng(20261214).integers(K,size=(2048,K));w=lambda v:np.bincount(b,weights=v,minlength=K)[i].sum(axis=1)
    def score(p,q):
        delta=(p==y).astype(int)-(q==y).astype(int)
        return dict(ba=float((p[y].mean()+(~p[~y]).mean())/2),good=int((delta==1).sum()),bad=int((delta==-1).sum()),ci95=np.quantile(.5*(w(delta*y)/w(y)+w(delta*~y)/w(~y)),[.025,.975]).tolist())
    out=dict(n=len(y),baseline=score(cut,cut)['ba'],thresholds={})
    for x in (.05,.10):
        _,a=emit(p,x);_,b0=emit(g,x);_,c=emit(z,x);d=np.sign((A-B).sum(axis=1))
        m=a*b0<0
        arms={}
        for tag,M in (('opposition',m),('stable_delay',m&(b0==c))):
            H={k:np.where(M&(v!=0),v>0,cut) for k,v in (('usdt',a),('paxg',b0),('ratio',d))}
            arms[tag]=dict(n=int(M.sum()),arms={k:score(v,cut) for k,v in H.items()},paxg_vs_ratio=score(H['paxg'],H['ratio']))
        out['thresholds'][str(x)]=arms
    return out
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1]),list(map(Path,sys.argv[2:]))),indent=2))
