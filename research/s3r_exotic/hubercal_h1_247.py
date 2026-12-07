"""HUBERCAL: robust residual decoder on the same short H1 state."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_exotic.reckon import record
PROTOCOL="f1bc3519a4ec47a37c4b3999b3694592d9d8b549"
CONTROLS=("additive","squared","confidence")


from research.s3r_exotic.parallax_h1_207 import encode


def decoders(d,u,p):
    eye=.1*np.eye(d.shape[1])
    def fit(w):
        s=w.sum()
        v=d*w[:,None]
        return np.linalg.solve(v.T@d/s+eye,v.T@u/s)
    baseline=fit(np.ones(len(u)))
    f=baseline.copy()
    for _ in range(8):
        lim=np.maximum(.30,np.abs(u-d@f))
        f=fit(.30/lim)
    prior=fit(.30/np.maximum(p,1.-p))
    return dict(hubercal=f,squared=baseline,confidence=prior)


def overlay(x,q,train,score,eligible,y):
    base=q[score].copy()
    a=train&eligible; b=score&eligible
    out={k:base.copy() for k in ("hubercal","squared","confidence")}
    if a.sum()<720 or not b.any():
        return out
    scale=np.maximum(1.,x[a].std(0))
    mean=x[a].mean(0)
    design=np.c_[np.ones(a.sum()),(x[a]-mean)/scale]
    fit=decoders(design,y[a]-q[a],q[a])
    z=np.c_[np.ones(b.sum()),(x[b]-mean)/scale]
    for k,f in fit.items():
        out[k][eligible[score]]=np.clip(q[b]+.5*(z@f),0,1)
    return out


def check():
    d=np.ones((101,1))
    u=np.r_[np.zeros(100),.9]
    f=decoders(d,u,np.full(len(u),.5))
    assert 0<f["hubercal"][0]<f["squared"][0]
    h=f["hubercal"][0]
    w=.30/np.maximum(.30,np.abs(u-h))
    np.testing.assert_allclose(h,(w@u)/(1.1*w.sum()),rtol=0.,atol=1e-10)
    np.testing.assert_array_equal(f["squared"],decoders(d,u,np.full(len(u),.5))["squared"])
    t=np.arange(1000)
    x=np.c_[np.sin(t),np.cos(t)]
    q=.5+np.sin(t)*.05
    y=t%3==0
    use=t!=999
    p=overlay(x,q,t<900,t>=900,use,y)
    y[900:]=~y[900:]
    z=overlay(x,q,t<900,t>=900,use,y)
    for k in p:
        np.testing.assert_array_equal(p[k],z[k])
        assert p[k][-1]==q[-1]


def check_arms():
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


def report(t,y,prior,pred):
    months,inv=np.unique(month(t),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    score={}; boot={}
    for name,p in pred.items():
        cm=confusion(y,p,prior)
        blocks=np.array([cm[inv==i].sum(0) for i in range(len(months))])
        boot[name]=ba(blocks[draws].sum(1))
        score[name]=dict(ba=float(ba(cm.sum(0))),brier=float(np.mean((p-y)**2)),
                         ci95=np.quantile(boot[name],[.025,.975]).tolist())
    out=dict(n=len(y),scores=score)
    out["paired_month"]={k:dict(delta=score["hubercal"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["hubercal"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["hubercal"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    r,eligible=encode(when-H1,ts+H1,p)
    inp=np.c_[r,base-p_all]
    models=("hubercal","squared","confidence")
    adjust=np.zeros(len(when),dtype=bool)
    all_preds={k:[] for k in ("constant","additive",*models)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for ym in np.unique(month(when)):
        a,b=[int(v.astype("datetime64[s]").astype(int)) for v in (ym,ym+1)]
        train=when<a-20*H1
        score=(when>=a)&(when<b)
        n=int((train&eligible).sum())
        if n>=720:
            adjust |= score&eligible
        prior=p_all[score]
        pp={"constant":prior.copy(),"additive":base[score]}
        pp.update(overlay(inp,base,train,score,eligible,full_y))
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(ym)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":float(prior[0]),"matched_training_n":n,"matched_test_n":int((score&eligible).sum()),
            "last_calibration_label":int(when[train].max()) if train.any() else None,
            "scores":{k:dict(ba=float(ba(confusion(full_y[score],p,prior).sum(0))),brier=float(np.mean((p-full_y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(full_y[score]);all_prior.append(prior)
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    joined=report(when,y,p0,pp)
    focused=report(when[adjust],y[adjust],p0[adjust],{k:v[adjust] for k,v in pp.items()}) if adjust.any() else dict(n=0)
    for k in models:
        np.testing.assert_array_equal(pp[k][~adjust],pp["additive"][~adjust])
    usable={k:v for k,v in folds.items() if v["matched_training_n"]>=720 and v["matched_test_n"]>0}
    wins={k:sum(f["scores"]["hubercal"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["hubercal"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(pooled=joined,adjustable=focused,n_eligible=int(eligible.sum())),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.data,cli.out,cli.root)
