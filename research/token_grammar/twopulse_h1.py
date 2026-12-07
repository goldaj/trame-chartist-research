"""Factorial test of online event boundaries and a backed-off categorical decoder."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr

PROTOCOL="7204717843f9732fa712744b05de6924c490538f"
H=tr.H1

def encode(z,valid,width):
    states=np.zeros((len(z),3),dtype=np.int8)
    lengths=np.zeros((len(z),2),dtype=np.int8)
    endflag=np.zeros(len(z),bool)
    good=np.zeros(len(z),bool)
    last=older=lr=ol=age=0
    pos=neg=0.
    def word(v,a,cut): return int(np.sign(v)+1)+3*(a>cut)
    for i,(r,ok) in enumerate(zip(z,valid)):
        if not ok:
            last=older=lr=ol=age=0; pos=neg=0.
            continue
        age+=1
        pos+=max(r,0.)
        neg+=max(-r,0.)
        closed=(age==width if width else max(pos,neg)>=4 or age==12)
        if closed:
            older,ol=last,lr; last,lr=word(pos-neg,age,6),age
            age=0; pos=neg=0.; endflag[i]=True
        states[i]=(word(pos-neg,age,3),last,older)
        lengths[i]=(lr,ol)
        good[i]=ol>0
    return states,lengths,good,endflag

def readings(ht,hp):
    ret=np.zeros(len(ht))
    ret[1:]=np.diff(np.log(hp))
    ret[1:][np.diff(ht)!=H]=0.
    prev=np.r_[0.,np.cumsum(np.abs(ret))]
    ix=np.arange(len(ht))
    avg=(prev[ix]-prev[np.maximum(ix-24,0)])/24
    lastbreak=np.maximum.accumulate(np.where(np.r_[True,np.diff(ht)!=H],ix,-1))
    ok=ix-lastbreak>=25
    ratio=np.divide(ret,avg,out=np.zeros_like(ret),where=avg>0)
    return np.clip(ratio,-3,3),ok

def posterior(x,y,ev):
    p=np.full(len(ev),y.mean())
    k,l=np.zeros(len(x),int),np.zeros(len(ev),int)
    for j in range(3):
        k=6*k+x[:,j]; l=6*l+ev[:,j]
        s=np.bincount(k,weights=y,minlength=6**(j+1))
        n=np.bincount(k,minlength=6**(j+1))
        p=(s[l]+16*p)/(n[l]+16)
    return p

def fixture():
    tr.check()
    u=np.array([2.,2.,-2.,-2.]*8); v=np.tile([2.,-2.],16)
    np.testing.assert_array_equal(np.sort(u),np.sort(v))
    a=encode(u,np.ones(32,bool),0)
    b=encode(v,np.ones(32,bool),0)
    assert a[-1][1] and not b[-1][1] and not np.array_equal(a[0],b[0])
    w=u.copy();w[17:]=-w[17:]
    g=encode(w,np.ones(32,bool),0)
    for a0,g0 in zip(a,g): np.testing.assert_array_equal(a0[:17],g0[:17])
    valid=np.ones(32,bool);valid[18]=False
    assert not encode(u,valid,0)[2][18:22].any()
    x=np.array([[0,1,1],[0,2,2]]*40)
    p=posterior(x,np.tile([0,1],40),x)
    assert (p[::2]<.2).all() and (p[1::2]>.8).all()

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
    c="adaptive_bayes"
    pairs={}
    for k in pred.keys()-{c}:
        z=boot[c]-boot[k]
        pairs[k]=dict(delta=scores[c]["ba"]-scores[k]["ba"],ci95=np.quantile(z,[.025,.975]).tolist(),
                      lower_corrected=float(np.quantile(z,.05/(len(pred)-1))))
    it=(boot[c]-boot["fixed_bayes"])-(boot["adaptive_ridge"]-boot["fixed_ridge"])
    point=(scores[c]["ba"]-scores["fixed_bayes"]["ba"])-(scores["adaptive_ridge"]["ba"]-scores["fixed_ridge"]["ba"])
    return dict(n=int(mask.sum()),scores=scores,paired=pairs,
                interaction=dict(delta=point,ci95=np.quantile(it,[.025,.975]).tolist()))

def run(folder,out):
    fixture()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dat[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hp,_=tr.read("H1",folder); ht+=H
    assert np.all(np.diff(ht)>0)
    z,ok=readings(ht,hp)
    ix=np.searchsorted(ht,t-H)
    assert (ht[ix]==t-H).all()
    base,ln,ad,ev=(s[ix] for s in encode(z,ok,0))
    fixed={}
    for j in range(1,13):
        f,_,valid,_=encode(z,ok,j)
        fixed[j]=(f[ix],valid[ix])
    names=("cut","fixed_ridge","fixed_bayes","adaptive_ridge","adaptive_bayes","median_bayes")
    pred={k:q.copy() for k in names}; th={k:p.copy() for k in names}
    adjust=np.zeros(len(t),bool); widths={}
    months=tr.month(t)
    for m in np.unique(months):
        now=int(m.astype("datetime64[s]").astype(int))
        train=(t<now-20*H)&ad&fixed[6][1]
        if train.sum()<720: continue
        w=int(np.clip(np.floor(np.median(ln[train])+.5),1,12))
        train&=fixed[w][1]; evl=(months==m)&ad&fixed[6][1]&fixed[w][1]
        if train.sum()<720 or not evl.any(): continue
        widths[str(m)]=w
        adjust|=evl
        prior=float(y[train].mean())
        pp=np.full(len(t),prior)
        for k,x in (("fixed",fixed[6][0]),("adaptive",base),("median",fixed[w][0])):
            if k!="median":
                pred[k+"_ridge"][evl]=tr.fit(np.eye(6)[x].reshape(-1,18),pp,y,train,evl)
            pred[k+"_bayes"][evl]=posterior(x[train],y[train],x[evl])
        for k in names[1:]: th[k][evl]=prior
    assert adjust.any() and all(np.array_equal(v[~adjust],q[~adjust]) for v in pred.values())
    m=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,reference_sha256=ref,
           adjustable=int(adjust.sum()),adaptive_endpoints_on_cohort=int(ev.sum()),
           word_duration_histogram=np.bincount(ln[adjust,0],minlength=13).tolist(),
           median_witness_width_by_month=widths,pooled=summarize(t,y,pred,th,np.ones(len(t),bool)),
           matched=summarize(t,y,pred,th,adjust))
    out.mkdir(exist_ok=True,parents=True)
    (out/"metrics.json").write_text(json.dumps(m,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,adjustable=adjust,**pred,**{"threshold_"+k:v for k,v in th.items()})
    print(json.dumps(m["pooled"]))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--data",type=Path,default=Path("input"))
    args=p.parse_args()
    run(args.data,args.out)
