"""CORRECTIONPORT: a penalty for redundant corrections across frozen challengers."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_exotic.reckon import record
PROTOCOL="ee545407181603cf04dee2445faad8f8d80d1b55"
CONTROLS=("additive","ridge","mean")


KEYS=("pegstress","covword","tickscar","appoggiatura","quotetriad","oilbasis",
      "archipelago","carrywedge","lotsize","hubercal","phasejump","damper")


def digest(d):
    h=sha256()
    for k,v in d.items():
        h.update(k.encode())
        h.update(v.tobytes())
    return h.hexdigest()


def fit(x,d,e,w):
    n=len(x)
    s=np.maximum(.01,np.sqrt(np.mean(x*x,axis=0)))
    a=x/s
    z=(d-d.mean(0))/np.maximum(.01,d.std(0))
    u=a.T@a/n+.1*np.eye(x.shape[1])
    rhs=a.T@e/n
    rep=.1*(z.T@z/n)
    return dict(correctionport=(w/s)@np.linalg.solve(u+rep,rhs),
                ridge=(w/s)@np.linalg.solve(u,rhs),mean=w.mean(1))


def overlay(x,d,q,train,score,y):
    base=q[score].copy()
    if train.sum()<720:
        return {k:base.copy() for k in ("correctionport","ridge","mean")}
    pred=fit(x[train],d[train],y[train]-q[train],x[score])
    return {k:np.clip(base+.5*p,0,1) for k,p in pred.items()}


def check():
    t=np.arange(1000)
    x=np.broadcast_to((t%3-1.)[:,None]*.01,(len(t),2))
    d=x>0
    q=np.full(len(t),.4)
    y=t%3==2
    g=overlay(x,d,q,t<900,t>=900,y)
    assert np.abs(g["correctionport"]-q[900:]).max()<np.abs(g["ridge"]-q[900:]).max()
    assert g["correctionport"][1]==q[901]
    y[900:]=~y[900:]
    for k,v in overlay(x,d,q,t<900,t>=900,y).items():
        np.testing.assert_array_equal(g[k],v)


def source(root,stored):
    vectors=[]; pins={}
    for n,key in enumerate(KEYS,238):
        folder=root/f"exotic{n}"
        info=json.loads((folder/"metrics.json").read_text())
        with np.load(folder/"private_predictions.npz",allow_pickle=False) as z:
            p={k:z[k] for k in z.files}
        h=digest(p)
        assert h==info["predictions_content_sha256"]
        for k in ("t","y","prior"):
            np.testing.assert_array_equal(stored[k],p[k])
        np.testing.assert_array_equal(stored["cut"],p["cut" if n==239 else "additive"])
        u=p[key]
        assert np.isfinite(u).all() and (u>=0.).all() and (u<=1.).all()
        vectors.append(u);pins[str(n)]=h
    return np.column_stack(vectors),pins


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
    out["paired_month"]={k:dict(delta=score["correctionport"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["correctionport"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["correctionport"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(out,root):
    check()
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    p,pins=source(root,stored)
    x=p-base[:,None]
    disagree=(p>p_all[:,None])!=(base>p_all)[:,None]
    models=("correctionport","ridge","mean")
    eligible=np.ones(len(when),dtype=bool)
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
        pp.update(overlay(x,disagree,base,train,score,full_y))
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
    wins={k:sum(f["scores"]["correctionport"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["correctionport"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    hit=disagree.any(1)
    wrong=(pp["additive"]>p0)!=y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    ceiling=float(w[hit&wrong].sum())
    joined["oracle_not_a_prediction"]=dict(n=int(hit.sum()),errors_touched=int((hit&wrong).sum()),
        added_ceiling=ceiling,ba_ceiling=joined["scores"]["additive"]["ba"]+ceiling)
    joined["fixed_vs_broken"]={}
    for k in models:
        flag=(pp[k]>p0)!=(pp["additive"]>p0)
        joined["fixed_vs_broken"][k]=[int((flag&wrong).sum()),int((flag&~wrong).sum())]
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_archive_sha256=pins,numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
