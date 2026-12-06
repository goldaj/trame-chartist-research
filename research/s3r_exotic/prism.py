"""PRISM: chronological convex mixture of archived, paired H1 forecasts."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,month,confusion,ba

PROTOCOL="c94fb2241fd2993f7099aa1fd716f07e4b4765af"
HASHES={"26":"d52060ef1e2b643ecd9faffa2ca59bbefbbadf29e3291fabaf6c374175ca05d7","33":"d92494d510998cb5d925b920bfbe88795632bd8f142584ffd009ed2c46e9c8e9","35":"8b6f00baf32ff5879787f41a2b431577b9805a1698e45e0b72354ceb9bc670f0","40":"dff271c29348b182b273462f7e7d5ac9f9f9766230f73dc09365d2b0b103d32e","44":"d7e77469f72df5a0bbf889ea3068dbe531219f5ca38dee2af665899d4ca63737","48":"35165906c51769fcf7f500c3d8d23f2260a117897ea95bc17a4df7a4ad8fd938"}
SOURCES=(("mooring",35,"mooring"),("suffix",33,"l4"),("rift",26,"sorted"),
         ("wick",48,"wick"),("gate",40,"main"),("enamel",44,"small"))
BASE=("uniform","pair","wick")


def project(v):
    u=np.sort(v)[::-1]
    shift=(np.cumsum(u)-1)/np.arange(1,len(u)+1)
    i=np.flatnonzero(u>shift)[-1]
    return np.maximum(v-shift[i],0.)


def weights(a,y):
    prior=np.full(a.shape[1],1/a.shape[1])
    if not len(y):
        return prior
    m=a.mean(1)
    x=a-m[:,None]
    gram=x.T@x/len(y)+.001*np.eye(a.shape[1])
    rhs=x.T@(y-m)/len(y)+.001*prior
    lip=np.linalg.eigvalsh(gram)[-1]
    w=prior.copy()
    for _ in range(400):
        w=project(w-(gram@w-rhs)/lip)
    return w


def before(t,a):
    return t<a-20*H1


def check():
    rng=np.random.default_rng(20261206)
    q=rng.random(200)
    y=rng.random(200)>.5
    np.testing.assert_allclose(weights(np.repeat(q[:,None],6,1),y),1/6)
    a=rng.random((200,6))
    t=np.arange(200)*H1
    date=100*H1
    ix=before(t,date)
    assert t[ix].max()+20*H1<date and not ix[80]
    w=weights(a[ix],y[ix])
    assert (w>=0).all() and np.isclose(w.sum(),1)
    q=a@w
    assert np.all(q>=a.min(1)-1e-14) and np.all(q<=a.max(1)+1e-14)
    y[~ix]=~y[~ix]
    np.testing.assert_array_equal(w,weights(a[ix],y[ix]))


def data(root,n):
    with np.load(root/f"exotic{n}"/"private_predictions.npz",allow_pickle=False) as z:
        a={k:z[k] for k in z.files}
    h=sha256()
    for k,v in a.items():
        h.update(k.encode())
        h.update(v.tobytes())
    assert h.hexdigest()==HASHES[str(n)]
    return a


def summary(t,y,prior,pred):
    months,g=np.unique(month(t),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    score={}
    boot={}
    for k,p in pred.items():
        c=confusion(y,p,prior)
        blocks=np.array([c[g==i].sum(axis=0) for i in range(len(months))])
        boot[k]=ba(blocks[draws].sum(axis=1))
        score[k]=dict(ba=float(ba(c.sum(axis=0))),brier=float(np.mean((p-y)**2)),
                      ci95=np.quantile(boot[k],[.025,.975]).tolist())
    delta={b:np.quantile(boot["prism"]-boot[b],[.025,.975]).tolist() for b in (*BASE,"hour","pivot")}
    lower={b:float(np.quantile(boot["prism"]-boot[b],.05/len(BASE))) for b in BASE}
    return dict(scores=score,prism_delta_ci95=delta,lower_corrected=lower,n=len(y),months=len(months))


def run(root,out):
    check()
    seed=data(root,48)
    t,y,prior=(seed[x] for x in ("t","y","prior"))
    assert len(y)==43800 and np.all(t[:-1]<t[1:])
    pp={"hour":seed["hour"],"pivot":seed["whole"],"constant":seed["constant"]}
    for name,i,key in SOURCES:
        d=seed if i==48 else data(root,i)
        for k in ("t","y","prior","hour"):
            np.testing.assert_array_equal(d[k],seed[k])
        pp[name]=d[key]
    aa=np.column_stack([pp[name] for name,_,_ in SOURCES])
    pp["uniform"]=aa.mean(1)
    pp["pair"]=.5*(pp["wick"]+pp["gate"])
    pp["prism"]=np.zeros(len(t))
    folds={}
    weights_history={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=before(t,a)
        score=(t>=a)&(t<b)
        assert not (train&score).any() and score.sum()==8760
        w=weights(aa[train],y[train])
        pp["prism"][score]=aa[score]@w
        assert np.all(pp["prism"][score]>=aa[score].min(1)-1e-12)
        assert np.all(pp["prism"][score]<=aa[score].max(1)+1e-12)
        folds[str(year)]=summary(t[score],y[score],prior[score],{k:v[score] for k,v in pp.items()})
        folds[str(year)].update(meta_n=int(train.sum()),last_training_label=int(t[train].max()) if train.any() else None)
        weights_history[str(year)]={name:float(v) for (name,_,_),v in zip(SOURCES,w)}
    pooled=summary(t,y,prior,pp)
    years={name:int(sum(f["scores"]["prism"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"][name]>0 for name in BASE) and years["uniform"]>=4))
    proof=dict(t=t,y=y,prior=prior,**pp)
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode())
        h.update(v.tobytes())
    manifest=dict(folds=folds,pooled=pooled,protocol=PROTOCOL,weights=weights_history,
                  upstream_predictions_content_sha256=HASHES,
                  implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  predictions_content_sha256=h.hexdigest(),numpy=np.__version__)
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n")
    for name,f in list(folds.items())+[("pooled",pooled)]:
        print(name,f["n"],{k:round(s["ba"]*100,4) for k,s in f["scores"].items()},f.get("diagnostic",{}))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    run(args.root,args.out)
