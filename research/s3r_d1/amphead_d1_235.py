"""AMPHEAD: matched auxiliary head predicting next-day movement size."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END,daily,cohort
from research.s3r_exotic.parallax_h1_207 import model


from research.s3r_d1.anchormark_d1 import record
PROTOCOL="3d66613c45d6c82090cfdf2f2cf70e8860cc0096"
CONTROLS=("additive","linear","independent","rotated")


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


EXTRA=("amphead","independent","rotated")

def arms(x,base,train,score,eligible,y,amp):
    tr=train&eligible;sc=score&eligible
    pred={k:base[score].copy() for k in EXTRA}
    if tr.sum()<90 or not sc.any(): return pred
    z=(amp[tr]>np.median(amp[tr])).astype(float)-.5
    for name in EXTRA:
        aux=np.roll(z,31) if name=="rotated" else z
        p=model(x[tr],x[sc],y[tr]-base[tr],aux,12,80,0. if name=="independent" else .25)
        pred[name][eligible[score]]=np.clip(base[sc]+.5*p,0,1)
    return pred

def check_arms():
    x=np.random.default_rng(42).uniform(-1,1,(200,3))
    y=x[:,0]>0
    q=np.full(200,.5)
    amp=np.abs(x[:,1])
    tr=np.arange(200)<160
    pred=arms(x,q,tr,~tr,q>0,y,amp)
    y[~tr]=~y[~tr];amp[~tr]*=100000
    compare=arms(x,q,tr,~tr,q>0,y,amp)
    for k,out in pred.items(): np.testing.assert_array_equal(out,compare[k])
    u=model(x[tr],x[~tr],y[tr]-q[tr],amp[tr],12,80,0.)
    v=model(x[tr],x[~tr],y[tr]-q[tr],-amp[tr],12,80,0.)
    np.testing.assert_array_equal(u,v)
    assert not np.array_equal(pred["amphead"],pred["rotated"])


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
    out["paired_month"]={k:dict(delta=score["amphead"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["amphead"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["amphead"]-boot[k],.05/4)))
          for k in CONTROLS}
    return out


def run(folder,out,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    ts,p,_=read("H1",folder)
    days,paths=daily(ts,p)
    ix=cohort(days)
    ix=ix[np.isin(days[ix+1],when)]
    np.testing.assert_array_equal(days[ix+1],when)
    np.testing.assert_array_equal(paths[ix+1,-1]>paths[ix,-1],full_y)
    amp=np.abs(np.log(paths[ix+1,-1]/paths[ix,-1]))
    fields=np.column_stack([stored[k]-p_all for k in ("additive","daily","compass")])
    eligible=np.isfinite(fields).all(1)
    x=np.clip(10*fields,-1,1)
    names=("linear",*EXTRA)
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
        pp.update(arms(x,base,train,score,eligible,full_y,amp))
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
    wins={k:sum(f["scores"]["amphead"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["amphead"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,seeds=[20261206],params={12:74},steps=80,numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
