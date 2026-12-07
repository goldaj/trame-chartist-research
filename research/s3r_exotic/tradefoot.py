"""TRADEFOOT: initiator imbalance relative to mean execution size."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,cohort,encode as original,DAY,END
from research.s3r_d1.quarter import check as check_base

from research.s3r_d1 import twin as base_twin

from research.s3r_exotic.binance_flows import load_flows,window,stats,check as check_flow
from research.s3r_exotic.reckon import record
from research.s3r_exotic.binance_full import MONTHS,load_month

PROTOCOL="cab870dde19ab8f6ab564974ef428d8b342d694c"
CONTROLS=("additive","volume","count")


def glyph(f,z):
    med=np.median(z,axis=1,keepdims=True)
    mask=.5+.5*np.sign(z-med)
    return np.c_[(mask*f).mean(1),((1.-mask)*f).mean(1)]


def arrays(t,tape):
    v,ok=window(t-H1,tape,24)
    vol,buy,n=v[:,:,0],v[:,:,1],v[:,:,2]
    ok &= (vol>0.).all(1)&(n>0.).all(1)
    f=np.divide(2.*buy-vol,vol,out=np.zeros_like(vol),where=vol>0.)
    m=np.divide(vol,n,out=np.zeros_like(vol),where=n>0.)
    arms={k:[] for k in ("tradefoot","volume","count")}
    for r in (6,24):
        ff=f[:,:r]
        for k,z in (("tradefoot",m),("volume",vol),("count",n)):
            arms[k].append(glyph(ff,z[:,:r]))
    return {k:np.column_stack(v) for k,v in arms.items()},ok


def overlay(x,q,train,score,eligible,y,minimum=720):
    base=q[score].copy()
    a=train&eligible
    b=score&eligible
    if a.sum()<minimum or not b.any():
        return base
    scale=np.maximum(1.,x[a].std(0))
    mean=x[a].mean(0)
    design=(x[a]-mean)/scale
    fit=np.linalg.solve(design.T@design/a.sum()+.1*np.eye(x.shape[1]),design.T@(y[a]-q[a])/a.sum())
    z=(x[b]-mean)/scale
    base[eligible[score]]=np.clip(q[b]+.5*(z@fit),0,1)
    return base


def check():
    check_flow()
    f=np.array([[.5,-.5]])
    q=np.array([[1.,2.]])
    np.testing.assert_array_equal(glyph(f,q),[[-.25,.25]])
    np.testing.assert_array_equal(glyph(f,q[:,::-1]),[[.25,-.25]])
    np.testing.assert_array_equal(glyph(f,np.ones_like(q)),0.)
    np.testing.assert_array_equal(glyph(f,q*17),glyph(f,q))
    tape={i*H1:(2.+i,1.,1.,1.) for i in range(150)}
    when=np.array([115])*H1
    a,m=arrays(when,tape)
    assert m.all()
    tape[115*H1]=(29.,0.,4.,-1.)
    b,n=arrays(when,tape)
    for key in a:
        np.testing.assert_array_equal(a[key],b[key])
    t=np.arange(102)
    x=np.c_[np.sin(t),np.cos(t)]
    q=.5+np.sin(t)*.05
    y=t%3==0
    use=t!=101
    p=overlay(x,q,t<95,t>=95,use,y,minimum=90)
    assert p[-1]==q[-1]
    y[95:]=~y[95:]
    np.testing.assert_array_equal(p,overlay(x,q,t<95,t>=95,use,y,minimum=90))
    np.testing.assert_array_equal(q[95:],overlay(x,q,t<10,t>=95,use,y))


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
    if len(months)==60:
        out["paired_month"]={k:dict(ci95=np.quantile(boot["tradefoot"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["tradefoot"]-boot[k],.05/3)))
                             for k in CONTROLS}
    return out


def run(folder,out,private,root):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    tape,sources,invalid=load_flows(private)
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    inp,eligible=arrays(when-H1,tape)
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for ym in np.unique(month(when)):
        a,b=[int(v.astype("datetime64[s]").astype(int)) for v in (ym,ym+1)]
        train=when<a-20*H1
        score=(when>=a)&(when<b)
        n=int((train&eligible).sum())
        prior=p_all[score]
        pp={"constant":prior.copy(),"additive":base[score]}
        for k,f in inp.items():
            pp[k]=overlay(f,base,train,score,eligible,full_y)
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
    valid={k:f for k,f in folds.items() if f["matched_training_n"]>=720 and f["matched_test_n"]>0}
    wins={k:sum(f["scores"]["tradefoot"]["ba"]>f["scores"][k]["ba"] for f in valid.values())
          for k in CONTROLS}
    c=(pp["tradefoot"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(c[y].mean()+c[~y].mean()))
    joined["n_changed"]=int(c.sum())
    joined["n_eligible"]=int(eligible.sum())
    joined["n_adjusted"]=sum(f["matched_test_n"] for f in valid.values())
    joined["months_positive"]=wins
    joined["usable_months"]=len(valid)
    joined["passes"]=bool(valid and min(wins.values())/len(valid)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,sources=sources,invalid_native_fields=invalid,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(joined,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.data,cli.out,cli.private,cli.root)
