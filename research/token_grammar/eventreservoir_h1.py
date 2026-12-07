"""Non-Bayesian reservoir factorial for causal event grammar."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.twopulse_h1 import encode,readings,fixture as twopulse_fixture

PROTOCOL="5be6669f5f2ff09406571334cfabb0a6ca29e674"
SEEDS=(13,29,71)
H=tr.H1

def maps(seed):
    rng=np.random.default_rng(seed)
    projection=rng.normal(0,.7,(3,6,24))
    transition,_=np.linalg.qr(rng.normal(size=(24,24)))
    return projection,.8*transition

def hidden(x,v,w,recurrent):
    u=x[:,::-1]
    chunks=[v[j][u[:,j]] for j in range(u.shape[1])]
    if not recurrent: return np.mean(np.tanh(chunks),axis=0)
    z=np.zeros_like(chunks[0])
    for c in chunks: z=np.tanh(z@w+c)
    return z

def sigmoid(x):
    return 1/(1+np.exp(-np.clip(x,-40,40)))

def estimate(x,y,z):
    a=np.c_[np.ones(len(x)),x]; b=np.c_[np.ones(len(z)),z]
    prior=float(y.mean()); beta=np.zeros(a.shape[1])
    beta[0]=np.log(prior/(1-prior))
    penalty=np.full(len(beta),.05);penalty[0]=0
    for _ in range(10):
        p=sigmoid(a@beta)
        g=a.T@(p-y)/len(a)+penalty*beta
        u=a.T@((p*(1-p))[:,None]*a)/len(a)+np.diag(penalty)
        beta-=np.linalg.solve(u,g)
    return sigmoid(b@beta)

def check():
    twopulse_fixture()
    x=np.array([[0,1,2],[0,2,1]])
    v,w=maps(13)
    np.testing.assert_array_equal(hidden(x[:,:1],v,w,True),hidden(x[:,:1],v,w,False))
    assert not np.array_equal(hidden(x,v,w,True),hidden(x,v,w,False))
    u=np.tile([-1.,1],48)[:,None]
    p=estimate(u,(u[:,0]>0),u)
    assert p[0]<.3 and p[1]>.7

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
    c="adaptive_reservoir"
    pairs={}
    for k in pred.keys()-{c}:
        z=boot[c]-boot[k]
        pairs[k]=dict(delta=scores[c]["ba"]-scores[k]["ba"],ci95=np.quantile(z,[.025,.975]).tolist(),
                      lower_corrected=float(np.quantile(z,.05/(len(pred)-1))))
    it=(boot[c]-boot["fixed_reservoir"])-(boot["adaptive_flat"]-boot["fixed_flat"])
    point=(scores[c]["ba"]-scores["fixed_reservoir"]["ba"])-(scores["adaptive_flat"]["ba"]-scores["fixed_flat"]["ba"])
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
    for k,j in (("fixed",6),("adaptive",0)):
        a,_,valid,_=encode(z,ok,j)
        cover&=valid[ix]
        x=a[ix]
        for kind,is_recurrent in (("reservoir",True),("flat",False)):
            obs[k+"_"+kind]=[hidden(x,*maps(s),is_recurrent) for s in SEEDS]
    pred={k:q.copy() for k in ("cut",*obs)}; th={k:p.copy() for k in pred}
    adjust=np.zeros(len(t),bool)
    m=tr.month(t)
    for w in np.unique(m):
        now=int(w.astype("datetime64[s]").astype(int))
        train=(t<now-20*H)&cover; ev=(m==w)&cover
        if train.sum()<720 or not ev.any(): continue
        adjust|=ev
        for k,arrays in obs.items():
            pred[k][ev]=np.mean([estimate(a[train],y[train],a[ev]) for a in arrays],axis=0)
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
