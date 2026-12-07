"""COUNTERVOICE: signed dependence and empirical information in a binary table."""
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

PROTOCOL="7a9bcf705b06b7bc52dd3dd48df28ba417cdbd1a"
CONTROLS=("additive","marginal","delayed")


def glyph(f,d):
    a,d=f>0,d>0
    q=np.stack([(a==i)&(d==j) for i in (0,1) for j in (0,1)],axis=2).sum(1)+.5
    p=q.reshape(-1,2,2)/q.sum(1)[:,None,None]
    marg=p.sum(1)[:,None,:]*p.sum(2)[:,:,None]
    return np.c_[(p*np.log(p/marg)).sum((1,2)),np.log(q[:,0]*q[:,3]/(q[:,1]*q[:,2]))]


def arrays(t,tape):
    v,ok=window(t-H1,tape,25)
    vol,buy,d=v[:,:,0],v[:,:,1],v[:,:,3]
    f=np.divide(2.*buy-vol,vol,out=np.zeros_like(vol),where=vol>0.)
    arms={k:[] for k in ("countervoice","marginal","delayed")}
    for n in (6,24):
        ff,dd=f[:,:n],d[:,:n]
        arms["countervoice"].append(glyph(ff,dd))
        arms["marginal"].append(np.c_[(ff>0).mean(1),(dd>0).mean(1)])
        arms["delayed"].append(glyph(ff,d[:,1:n+1]))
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
    a=np.array([[-1.,-1.,1.,1.]])
    z=np.array([[-1.,1.,-1.,1.]])
    np.testing.assert_array_equal(glyph(a,z),[[0.,0.]])
    x=glyph(a,a)
    y=glyph(a,-a)
    assert x[0,0]>0 and x[0,1]>0>y[0,1]
    np.testing.assert_allclose(x,y*[[1,-1]])
    assert np.isfinite(glyph(a*0,a*0)).all()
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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["countervoice"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["countervoice"]-boot[k],.05/3)))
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
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*H1
        score=(when>=a)&(when<b)
        n=int((train&eligible).sum())
        prior=p_all[score]
        pp={"constant":prior.copy(),"additive":base[score]}
        for k,f in inp.items():
            pp[k]=overlay(f,base,train,score,eligible,full_y)
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":float(prior[0]),"matched_training_n":n,"matched_test_n":int((score&eligible).sum()),
            "last_calibration_label":int(when[train].max()) if train.any() else None,
            "scores":{k:dict(ba=float(ba(confusion(full_y[score],p,prior).sum(0))),brier=float(np.mean((p-full_y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(full_y[score]);all_prior.append(prior)
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    joined=report(when,y,p0,pp)
    wins={k:sum(f["scores"]["countervoice"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    c=(pp["countervoice"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(c[y].mean()+c[~y].mean()))
    joined["n_changed"]=int(c.sum())
    joined["n_eligible"]=int(eligible.sum())
    joined["n_adjusted"]=sum(f["matched_test_n"] for f in folds.values() if f["matched_training_n"]>=720)
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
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
