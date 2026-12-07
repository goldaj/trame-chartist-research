"""CALNET: paired width and optimization duration on unchanged daily margins."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_d1.anchormark_d1 import record
PROTOCOL="11bda96ea1750bfd5b176fcdd3dcbec3a843d31d"
CONTROLS=("additive","linear","w4_t30","w4_t120","w32_t30")


def overlay(x,q,train,score,eligible,y):
    base=q[score].copy()
    a=train&eligible
    b=score&eligible
    if a.sum()<90 or not b.any():
        return base
    scale=np.maximum(1.,x[a].std(0))
    mean=x[a].mean(0)
    design=(x[a]-mean)/scale
    fit=np.linalg.solve(design.T@design/a.sum()+.1*np.eye(x.shape[1]),design.T@(y[a]-q[a])/a.sum())
    z=(x[b]-mean)/scale
    base[eligible[score]]=np.clip(q[b]+.5*(z@fit),0,1)
    return base


def check():
    t=np.arange(102)
    x=np.c_[np.sin(t),np.cos(t)]
    q=.5+np.sin(t)*.05
    y=t%3==0
    use=t!=101
    p=overlay(x,q,t<95,t>=95,use,y)
    assert p[-1]==q[-1]
    y[95:]=~y[95:]
    np.testing.assert_array_equal(p,overlay(x,q,t<95,t>=95,use,y))
    np.testing.assert_array_equal(q[95:],overlay(x,q,t<10,t>=95,use,y))


SEEDS=(41,73)


def net(train,test,target,width,seed):
    rng=np.random.default_rng(seed)
    w=rng.normal(0,.2,(3,width))
    u=rng.normal(0,.2,width)
    b=np.zeros(width)
    saved={}
    for step in range(1,121):
        h=np.tanh(train@w+b)
        e=(h@u-target)/len(train)
        m=e[:,None]*u[None,:]*(1-h*h)
        du=h.T@e+.01*u
        dw=train.T@m+.01*w
        db=m.sum(0)
        w-=.15*dw
        u-=.15*du
        b-=.15*db
        if step in (30,120):
            saved[step]=np.tanh(test@w+b)@u
    return saved


def arms(x,base,train,score,eligible,y):
    base0=base[score]
    tr=train&eligible
    sc=score&eligible
    pred={f"w{w}_t{n}":base0.copy() for w in (4,32) for n in (30,120)}
    if tr.sum()<90 or not sc.any():
        return pred
    for w in (4,32):
        p=[net(x[tr],x[sc],y[tr]-base[tr],w,seed) for seed in SEEDS]
        for n in (30,120):
            pred[f"w{w}_t{n}"][eligible[score]]=np.clip(base[sc]+.5*(p[0][n]+p[1][n])/2,0,1)
    return pred


def check_arms():
    x=np.random.default_rng(42).uniform(-1,1,(200,3))
    y=x[:,0]>0
    q=np.full(200,.5)
    tr=np.arange(200)<160
    pred=arms(x,q,tr,~tr,q>0,y)
    assert np.mean((pred["w32_t120"]-y[~tr])**2)<.25
    y[~tr]=~y[~tr]
    compare=arms(x,q,tr,~tr,q>0,y)
    for k,out in pred.items(): np.testing.assert_array_equal(out,compare[k])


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
    out["paired_month"]={k:dict(delta=score["w32_t120"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["w32_t120"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["w32_t120"]-boot[k],.05/5)))
          for k in CONTROLS}
    return out


def run(folder,out,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    fields=np.column_stack([stored[k]-p_all for k in ("additive","daily","compass")])
    eligible=np.isfinite(fields).all(1)
    x=np.clip(10*fields,-1,1)
    names=("linear","w4_t30","w4_t120","w32_t30","w32_t120")
    adjust=np.zeros(len(when),dtype=bool)
    all_preds={k:[] for k in ("constant","additive",*names)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for ym in np.unique(month(when)):
        a,b=[int(v.astype("datetime64[s]").astype(int)) for v in (ym,ym+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        n=int((train&eligible).sum())
        if n>=90:
            adjust |= score&eligible
        prior=p_all[score]
        pp={"constant":prior.copy(),"additive":base[score]}
        pp["linear"]=overlay(x,base,train,score,eligible,full_y)
        pp.update(arms(x,base,train,score,eligible,full_y))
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
    for k in names:
        np.testing.assert_array_equal(pp[k][~adjust],pp["additive"][~adjust])
    usable={k:v for k,v in folds.items() if v["matched_training_n"]>=90 and v["matched_test_n"]>0}
    wins={k:sum(f["scores"]["w32_t120"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["w32_t120"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,seeds=SEEDS,params={4:20,32:160},numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
