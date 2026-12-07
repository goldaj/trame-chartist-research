"""COVWORD: class-conditional Gaussian covariance of relative return words."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import END
from research.s3r_exotic.reckon import record

from research.s3r_exotic.parallax_h1_207 import encode

PROTOCOL="6c1053bdfb75ea486d3c1293be5ff0cdfa5cc216"
def arms(x,z,up):
    mean=x.mean(0)
    scale=np.maximum(.001,x.std(0))
    x,z=(x-mean)/scale,(z-mean)/scale
    cross=[];diff=[]
    eye=np.eye(x.shape[1])
    prior=float(up.mean())
    assert 0<prior<1
    for cls in (~up,up):
        a=x[cls]
        mu=a.mean(0)
        q=a-mu
        cross.append(.8*(q.T@q/len(q))+.2*eye)
        diff.append(z-mu)
    diag=[np.diag(np.diag(c)) for c in cross]
    pooled=diag[0]*(1-prior)+diag[1]*prior
    out={}
    for name,pair in (("covword",cross),("diagonal",diag),("common",(pooled,pooled))):
        vals=[]
        for c,d in zip(pair,diff):
            l=np.linalg.cholesky(c)
            w=np.linalg.solve(l,d.T)
            vals.append(-.5*np.square(w).sum(0)-np.log(np.diag(l)).sum())
        logratio=np.clip(vals[1]-vals[0]+np.log(prior/(1-prior)),-30.,30.)
        out[name]=1./(1.+np.exp(-logratio))
    return out


def check():
    t=np.arange(80)*H1
    p=np.exp(np.cumsum(.01*np.sin(np.arange(80)*.8)))
    orig=t[70:71]
    q,ok=encode(orig,t,p)
    assert ok.all()
    p[71:]*=30.
    k,n=encode(orig,t,p*17)
    assert n.all()
    np.testing.assert_array_equal(q,k)
    keep=t!=t[62]
    assert not encode(orig,t[keep],p[keep])[1].any()
    w=np.tile([1.,-1.],16)
    a=np.r_[np.c_[w,-w],np.c_[w,w]]
    cls=np.arange(len(a))>=len(w)
    z=np.array([[1.,-1.],[1.,1.]])
    out=arms(a,z,cls)
    assert out["covword"][0]<.5<out["covword"][1]
    for k in ("diagonal","common"):
        np.testing.assert_allclose(out[k],.5,atol=1e-14)
    for v in out.values():
        assert ((v>=0)&(v<=1)).all()


def run(folder,root,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder); closed=ts+H1
    f,pin=record(root,54)
    t,y,prior,q=(f[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<END
    x,ok=encode(t-H1,closed,p)
    x=np.c_[x,q-prior]
    outputs={"cut":q.copy(),**{k:q.copy() for k in ("covword","diagonal","common")}}
    years=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    folds={}
    for year in range(2017,2022):
        a=int(np.datetime64(str(year),"s").astype(int))
        train=ok&(t<a-20*H1)
        test=ok&(years==year)
        folds[str(year)]={"train_n":int(train.sum()),"test_n":int(test.sum()) if train.sum()>=720 else 0,
                          "last_training_label":int(t[train].max()) if train.any() else None}
        if train.sum()<720:
            continue
        model=arms(x[train],x[test],y[train])
        for name,val in model.items():
            outputs[name][test]=(q[test]+val)/2
    assert folds["2017"]["test_n"]==0 and folds["2018"]["test_n"]>0
    months,inv=np.unique(month(t),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    boot={}; pooled={}; annual={}
    for n,v in outputs.items():
        co=confusion(y,v,prior)
        blocks=np.array([co[inv==i].sum(0) for i in range(len(months))])
        boot[n]=ba(blocks[draws].sum(1))
        ch=(v>prior)!=(q>prior)
        pooled[n]=dict(ba=float(ba(co.sum(0))),brier=float(np.mean((v-y)**2)),
            changes=int(ch.sum()),mass=float(.5*(ch[y].mean()+ch[~y].mean())))
        annual[n]=[float(ba(co[years==year].sum(0))) for year in range(2017,2022)]
    paired={}
    for n in ("cut","diagonal","common"):
        d=boot["covword"]-boot[n]
        paired[n]=dict(ci95=np.quantile(d,[.025,.975]).tolist(),
              lower=float(np.quantile(d,.05/3)),years_won=int((np.array(annual["covword"])>annual[n]).sum()))
    proof={"t":t,"y":y,"prior":prior,**outputs}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,upstream_content_sha256=pin,numpy=np.__version__,
        folds=folds,annual=annual,pooled=pooled,paired=paired,
        parameter_counts_including_class_prior={"covword":341,"diagonal":69,"common":52},
        passes=all(s["lower"]>0 and s["years_won"]>=3 for s in paired.values()),
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True,allow_nan=False)+"\n")
    np.savez_compressed(out/"private_predictions.npz",**proof)
    print(json.dumps({"pooled":pooled,"paired":paired,"folds":folds},sort_keys=True))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.data,a.root,a.out)
