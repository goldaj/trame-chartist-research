"""RISKDIFFUSE: H1 overlay on the slope of implied volatility."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,month,confusion,ba,read,files
from research.s3r_d1.compass_d1 import DAY,END
from research.s3r_exotic.reckon import record

PROTOCOL="da8048d5b15dc6e55b292eca9e5bcb29f5d9961b"
CONTROLS=("additive","short_only","long_only")


def overlay(x,q,train,score,eligible,y):
    base=q[score].copy()
    a=train&eligible
    b=score&eligible
    if a.sum()<720 or not b.any():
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


def arms(origins,current,dates,short,long):
    q=np.searchsorted(dates+3*DAY,origins,side="right")-1
    ix=np.maximum(q,5)[:,None]-np.arange(6)
    ok=q>=5
    def glyph(a):
        e=np.clip(a[:,0],-2.,2.)
        f=np.clip(a[:,0]-np.median(a[:,1:],axis=1),-2.,2.)
        return np.c_[e,f,e*current,f*current]
    a,b=short[ix],long[ix]
    out={"riskdiffuse":glyph(np.round(np.log(a/b),12)),
         "short_only":glyph(np.round(np.log(a/20),12)),
         "long_only":glyph(np.round(np.log(b/20),12))}
    return {k:np.where(ok[:,None],v,np.nan) for k,v in out.items()},ok


def check_arms():
    t=np.arange(60)*DAY
    v=14.+np.arange(len(t))*.25
    b=v+3.
    origin=np.array([30*DAY-1,30*DAY])
    f,ok=arms(origin,np.ones(2),t,v,b)
    assert np.all(ok) and f["riskdiffuse"][0,0]!=f["riskdiffuse"][1,0]
    h,_=arms(origin,np.ones(2),t,v,b+1.)
    np.testing.assert_array_equal(f["short_only"],h["short_only"])
    assert not np.array_equal(f["riskdiffuse"],h["riskdiffuse"])
    v[28:]*=30
    b[28:]*=50
    g,_=arms(origin,np.ones(2),t,v,b)
    for k in f:
        np.testing.assert_array_equal(f[k],g[k])
    h,_=arms(origin,np.ones(2),t,v*3,b*3)
    np.testing.assert_array_equal(f["riskdiffuse"],h["riskdiffuse"])
    assert not arms(origin[:1],np.ones(1),t[25:],v[25:],b[25:])[1].any()


def source(root):
    pins={"vix":"89240e92f156d99b81dae156c1affd4b7842467dc7db1bfc96378255250f7679",
          "vix3m":"fd702d6da77b84d564b2ebd49e9b436b01980800c4663e188fbdff1069dd5853"}
    series=[]
    for k,pin in pins.items():
        archive=root/f"macro_sources/{k}_2015_2021.csv"
        assert sha256(archive.read_bytes()).hexdigest()==pin
        z=np.genfromtxt(archive,delimiter=",",dtype=str,skip_header=1)
        dates=z[:,0].astype("datetime64[s]").astype(int)
        vals=z[:,1].astype(float)
        assert len(dates)==1763 and dates.max()<END and np.all(np.diff(dates)>0)
        assert np.isfinite(vals).all() and (vals>0).all()
        series.append((dates,vals))
    t,i,j=np.intersect1d(series[0][0],series[1][0],assume_unique=True,return_indices=True)
    return t,series[0][1][i],series[1][1][j],pins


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
    out["paired_month"]={k:dict(delta=score["riskdiffuse"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["riskdiffuse"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["riskdiffuse"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(out,root):
    check()
    check_arms()
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    dates,short,long,pins=source(root)
    inp,eligible=arms(when-H1,10*np.round(base-p_all,12),dates,short,long)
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
            pp[k]=overlay(f,base,train,score,eligible,full_y)
        # Each monthly score is descriptive; only the pooled comparison bootstraps.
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
    wins={k:sum(f["scores"]["riskdiffuse"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    changes=(pp["riskdiffuse"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(changes[y].mean()+changes[~y].mean()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,upstream_content_sha256=orig_hash,external_sha256=pins,matched_sessions=len(dates),folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
