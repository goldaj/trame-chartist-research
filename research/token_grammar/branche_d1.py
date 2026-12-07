"""Causal forest grammar and non-parametric decoder."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr

PROTOCOL="720699db309dab351483d41ad5cd8bde80becd64"

def forest(x,adaptive):
    stack=[]
    h=np.zeros(128)
    for symbol in x:
        v=int(symbol)
        stack.append((1,v,1+v))
        h[1+v]+=1
        while len(stack)>1:
            al,az,ak=stack[-2]
            bl,bz,bk=stack[-1]
            n=al+bl
            if n>8 or not (al==bl or (adaptive and az*bz>0)): break
            key=3+(n*17+31*ak+47*bk)%125
            stack[-2:]=[(n,az+bz,key)]
            h[key]+=1
    assert sum(a[0] for a in stack)==len(x)
    return h/h.sum()

def symbols(x):
    delta=np.abs(x).mean(1,keepdims=True)
    return np.where((delta>0)&(np.abs(x)>=.5*delta),np.sign(x),0).astype(np.int8)

def knn(a,y,b):
    prior=y.mean()
    overlap=np.minimum(b[:,None],a[None,:]).sum(2)
    d=1-overlap/(2-overlap)
    ix=np.argsort(np.round(d,12),axis=1,kind="stable")[:,:32]
    return (y[ix].sum(1)+8*prior)/40

def check():
    tr.check()
    u=np.array([1]*12+[-1]*12);v=np.tile([1,-1],12)
    np.testing.assert_array_equal(np.sort(u),np.sort(v))
    assert not np.array_equal(forest(np.ones(8,dtype=int),True),forest(np.ones(8,dtype=int),False))
    assert not np.array_equal(forest(u,True),forest(v,True))
    z=np.vstack([u,v])
    np.testing.assert_array_equal(symbols(z),symbols(z*17))
    t=np.arange(75)*tr.H1
    p=np.exp(np.cumsum(np.sin(np.arange(75))*.003))
    a,good=tr.take(t,p,np.array([40*tr.H1]),tr.H1,24)
    p[41:]*=41
    b,ok=tr.take(t,p,np.array([40*tr.H1]),tr.H1,24)
    assert good.all() and ok.all()
    np.testing.assert_array_equal(symbols(a),symbols(b))
    assert not tr.take(t[t!=32*tr.H1],p[t!=32*tr.H1],np.array([40*tr.H1]),tr.H1,24)[1].any()
    z=np.stack([forest(u,True),forest(v,True)])
    assert knn(np.repeat(z,32,axis=0),np.repeat([0,1],32),z)[0]<.2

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
    c="adaptive_knn"
    pairs={}
    for k in pred.keys()-{c}:
        z=boot[c]-boot[k]
        pairs[k]=dict(delta=scores[c]["ba"]-scores[k]["ba"],ci95=np.quantile(z,[.025,.975]).tolist(),
                      lower_corrected=float(np.quantile(z,.05/(len(pred)-1))))
    it=(boot[c]-boot["fixed_knn"])-(boot["adaptive_ridge"]-boot["fixed_ridge"])
    point=(scores[c]["ba"]-scores["fixed_knn"]["ba"])-(scores["adaptive_ridge"]["ba"]-scores["fixed_ridge"]["ba"])
    return dict(n=int(mask.sum()),scores=scores,paired=pairs,
                interaction=dict(delta=point,ci95=np.quantile(it,[.025,.975]).tolist()))

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hp,_=tr.read("H1",folder)
    a,ok=tr.take(ht+tr.H1,hp,t-tr.DAY,tr.H1,24)
    s=symbols(a)
    enc={}
    for k,b,adaptive in (("fixed",s,False),("adaptive",s,True),("sorted",np.sort(s,axis=1),True)):
        enc[k]=np.stack([forest(x,adaptive) for x in b])
    names=("cut","fixed_ridge","fixed_knn","adaptive_ridge","adaptive_knn","sorted_knn")
    pred={k:q.copy() for k in names}; th={k:p.copy() for k in names}
    adjust=np.zeros(len(t),bool)
    m=tr.month(t)
    for w in np.unique(m):
        now=int(w.astype("datetime64[s]").astype(int))
        train=(t<now-20*tr.DAY)&ok; ev=(m==w)&ok
        if train.sum()<90 or not ev.any(): continue
        adjust|=ev
        prior=float(y[train].mean())
        pp=np.full(len(t),prior)
        for k,x in enc.items():
            if k!="sorted": pred[k+"_ridge"][ev]=tr.fit(x,pp,y,train,ev)
            pred[k+"_knn"][ev]=knn(x[train],y[train],x[ev])
        for k in names[1:]: th[k][ev]=prior
    assert adjust.any() and all(np.array_equal(v[~adjust],q[~adjust]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,reference_sha256=ref,
           adjustable=int(adjust.sum()),pooled=summarize(t,y,pred,th,np.ones(len(t),bool)),
           matched=summarize(t,y,pred,th,adjust))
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
