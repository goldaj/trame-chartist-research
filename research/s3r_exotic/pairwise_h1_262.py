"""PAIRWISE: class-pair ranking loss as a closed-form residual decoder."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_exotic.reckon import record
PROTOCOL="b27e9ac6af21aa0bcccbdda8db436d90c5db960c"
CONTROLS=("additive","ordinary","balanced")



def moments(z,e,y,mode):
    a,b=z[y],z[~y]
    u,v=e[y],e[~y]
    aa,bb=a.T@a/len(a),b.T@b/len(b)
    au,bv=a.T@u/len(a),b.T@v/len(b)
    if mode=="balanced":
        return .5*(aa+bb),.5*(au+bv)
    if mode=="ordinary":
        return z.T@z/len(z),z.T@e/len(z)
    am,bm=a.mean(0),b.mean(0)
    return aa+bb-np.outer(am,bm)-np.outer(bm,am),au+bv-am*v.mean()-bm*u.mean()


def overlay(x,q,train,score,eligible,y,mode):
    base=q[score].copy()
    a=train&eligible
    b=score&eligible
    if a.sum()<720 or not b.any():
        return base
    scale=np.maximum(1.,x[a].std(0))
    mean=x[a].mean(0)
    design=(x[a]-mean)/scale
    h,r=moments(design,y[a]-q[a],y[a],mode)
    fit=np.linalg.solve(h+.1*np.eye(x.shape[1]),r)
    z=(x[b]-mean)/scale
    base[eligible[score]]=np.clip(q[b]+.5*(z@fit),0,1)
    return base


def check():
    rng=np.random.default_rng(42)
    z=rng.normal(size=(11,3))
    y=np.arange(11)%3==0
    e=y-rng.random(len(y))
    p=(z[y,None,:]-z[None,~y,:]).reshape(-1,3)
    r=(e[y,None]-e[None,~y]).ravel()
    h,x=moments(z,e,y,"pairwise")
    np.testing.assert_allclose(h,p.T@p/len(p),atol=1e-14)
    np.testing.assert_allclose(x,p.T@r/len(p),atol=1e-14)
    t=np.arange(900)
    z=rng.normal(size=(len(t),3))
    y=t%3==0
    q=.5+np.sin(t)*.05
    use=t!=899
    for mode in ("pairwise","balanced","ordinary"):
        bef=overlay(z,q,t<800,t>=800,use,y,mode)
        future=y.copy()
        future[800:]=~future[800:]
        np.testing.assert_array_equal(bef,overlay(z,q,t<800,t>=800,use,future,mode))
        assert bef[-1]==q[-1]


def features(stored):
    q,c,h=[10*(stored[k]-stored["prior"]) for k in ("cut","whole","hour")]
    return np.c_[q,c,h,q*c,q*h]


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
    out["paired_month"]={k:dict(delta=score["pairwise"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["pairwise"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["pairwise"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(out,root):
    check()
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    x=features(stored)
    eligible=np.isfinite(x).all(axis=1)
    inp={k:x for k in ("pairwise","ordinary","balanced")}
    adjust=np.zeros(len(when),dtype=bool)
    all_preds={k:[] for k in ("constant","additive",*inp)}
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
        for k,f in inp.items():
            pp[k]=overlay(f,base,train,score,eligible,full_y,k)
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
    for k in inp:
        np.testing.assert_array_equal(pp[k][~adjust],pp["additive"][~adjust])
    usable={k:v for k,v in folds.items() if v["matched_training_n"]>=720 and v["matched_test_n"]>0}
    wins={k:sum(f["scores"]["pairwise"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["pairwise"]>p0)!=(pp["additive"]>p0)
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
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.out,cli.root)
