"""Trainable embedding/decay network on strictly observed event ages."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.twopulse_h1 import encode,readings,fixture as twopulse_fixture
from research.token_grammar.eventreservoir_h1 import sigmoid

PROTOCOL="8b70cbb9b183e8f256e4f680a7c737727006f4c7"
SEEDS=(13,29)
H=tr.H1

def gaps(lengths, valid, ended):
    dates=np.arange(len(valid))
    elapsed=dates-np.maximum.accumulate(np.where(ended|~valid,dates,0))
    return np.c_[np.zeros(len(valid)),elapsed,elapsed+lengths[:,0]]

def initial(rng,prior):
    return [rng.normal(0,.25,(3,6,12)),rng.normal(0,.25,12),np.full(12,-2.),np.array(np.log(prior/(1-prior)))]

def network(par,x,t):
    e,v,a,b=par
    tag=t[:,:,None]*np.exp(a)
    w=np.exp(-tag)
    vec=e[np.arange(3)[None,:],x]
    h=np.tanh(np.sum(w*vec,axis=1))
    return h@v+b,h,tag,w,vec

def lossgrad(par,x,t,y):
    e,v,a,b=par
    raw,h,tag,w,vec=network(par,x,t)
    g=(sigmoid(raw)-y)/len(x)
    u=g[:,None]*v*(1-h*h)
    de=.001*e.copy()
    for j in range(3): np.add.at(de[j],x[:,j],u*w[:,j])
    dv=h.T@g+.001*v
    da=np.sum(u*(-tag*w*vec).sum(1),axis=0)
    return [de,dv,da,np.array(g.sum())]

def estimate(x,t,y,ev,dt,seed):
    rng=np.random.default_rng(seed)
    par=initial(rng,y.mean())
    for _ in range(48):
        ix=rng.integers(len(x),size=384)
        gr=lossgrad(par,x[ix],t[ix],y[ix])
        for a,b in zip(par,gr): a-=.15*b
        np.clip(par[2],-5,1,out=par[2])
    return sigmoid(network(par,ev,dt)[0])

def check():
    twopulse_fixture()
    rng=np.random.default_rng(42)
    par=initial(rng,.5)
    x=np.array([[0,1,2],[1,2,3],[2,3,4]])
    t=np.array([[0.]*3,[1.,2.,3.],[0.,5.,8.]])
    z=network(par,x,t)
    np.testing.assert_array_equal(z[3][0],np.ones((3,12)))
    assert np.all(z[3][1,0]>z[3][1,1])
    y=np.array([0,1,0])
    def value(p):
        logits=network(p,x,t)[0]
        return (np.logaddexp(0,logits)-y*logits).mean()+.0005*sum((v*v).sum() for v in p[:2])
    g=lossgrad(par,x,t,y)
    for k,j in ((0,(1,1,2)),(1,(4,)),(2,(3,)),(3,())):
        a=[v.copy() for v in par]; b=[v.copy() for v in par]
        a[k][j]+=1e-5; b[k][j]-=1e-5
        np.testing.assert_allclose((value(a)-value(b))/2e-5,g[k][j],atol=1e-8)

def summarize(t,y,pred,th,mask):
    indices,inv=np.unique(tr.month(t[mask]),return_inverse=True)
    draws=np.random.default_rng(20261207).integers(len(indices),size=(2000,len(indices)))
    scores={}; boot={}
    for k,v in pred.items():
        tab=tr.confusion(y[mask],v[mask],th[k][mask])
        blocks=np.array([tab[inv==i].sum(0) for i in range(len(indices))])
        boot[k]=tr.ba(blocks[draws].sum(1))
        scores[k]=dict(ba=float(tr.ba(tab.sum(0))),brier=float(np.mean((v[mask]-y[mask])**2)),
                       changed=int(np.count_nonzero(((v>th[k])!=(pred["cut"]>th["cut"]))&mask)))
    c="adaptive_real"
    pairs={}
    for k in pred.keys()-{c}:
        z=boot[c]-boot[k]
        pairs[k]=dict(delta=scores[c]["ba"]-scores[k]["ba"],ci95=np.quantile(z,[.025,.975]).tolist(),
                      lower_corrected=float(np.quantile(z,.05/(len(pred)-1))))
    it=(boot[c]-boot["fixed_real"])-(boot["adaptive_clock"]-boot["fixed_clock"])
    point=(scores[c]["ba"]-scores["fixed_real"]["ba"])-(scores["adaptive_clock"]["ba"]-scores["fixed_clock"]["ba"])
    return dict(n=int(mask.sum()),scores=scores,paired=pairs,
                interaction=dict(delta=point,ci95=np.quantile(it,[.025,.975]).tolist()))

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dat[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hp,_=tr.read("H1",folder); ht+=H
    z,ok=readings(ht,hp)
    ix=np.searchsorted(ht,t-H)
    assert (ht[ix]==t-H).all()
    obs={}
    cover=np.ones(len(t),bool)
    for k,w in (("fixed",6),("adaptive",0)):
        a,ln,valid,ended=encode(z,ok,w)
        cover&=valid[ix]
        d=gaps(ln,ok,ended)[ix]
        obs[k+"_real"]=(a[ix],d)
        obs[k+"_clock"]=(a[ix],np.broadcast_to([0,6,12],d.shape))
    pred={k:q.copy() for k in ("cut",*obs)}; th={k:p.copy() for k in pred}
    adjust=np.zeros(len(t),bool)
    m=tr.month(t)
    for w in np.unique(m):
        now=int(w.astype("datetime64[s]").astype(int))
        train=(t<now-20*H)&cover; ev=(m==w)&cover
        if train.sum()<720 or not ev.any(): continue
        adjust|=ev
        for k,(a,d) in obs.items():
            pred[k][ev]=np.mean([estimate(a[train],d[train],y[train],a[ev],d[ev],s) for s in SEEDS],axis=0)
            th[k][ev]=y[train].mean()
    assert adjust.any() and all(np.array_equal(v[~adjust],q[~adjust]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,reference_sha256=ref,
           adjustable=int(adjust.sum()),seeds=SEEDS,
           pooled=summarize(t,y,pred,th,np.ones(len(t),bool)),matched=summarize(t,y,pred,th,adjust))
    out.mkdir(exist_ok=True,parents=True)
    (out/"metrics.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,adjustable=adjust,**pred,**{"threshold_"+k:v for k,v in th.items()})
    print(json.dumps(result["pooled"]))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--data",type=Path,default=Path("input"))
    args=p.parse_args()
    run(args.data,args.out)
