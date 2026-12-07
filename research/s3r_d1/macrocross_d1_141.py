"""MACROCROSS: interaction of macro movements with delayed availability."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_d1.anchormark_d1 import record
from research.s3r_exotic.dollarpulse_h1_211 import source,PIN

PROTOCOL="e5f6188618df4157576009d25f390af132d82364"
CONTROLS=("additive","separate","lagged")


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


VIX_PIN="89240e92f156d99b81dae156c1affd4b7842467dc7db1bfc96378255250f7679"

def join_source(dt,dp,vt,vp):
    tt,di,vi=np.intersect1d(dt,vt,assume_unique=True,return_indices=True)
    return tt,dp[di],vp[vi]

def arms(origins,t,p,v,first):
    avail=t+10*DAY
    ix=np.searchsorted(avail,origins,"right")-1
    j=np.maximum(ix,10)
    ok=(ix>=10)&(origins-avail[j]<=5*DAY)&(origins>=first)
    def changes(s,ind):
        return 100*np.round(np.log(s[ind,None])-np.log(s[ind[:,None]-np.array([1,5])]),12)
    d=np.clip(changes(p,j),-3.,3.)
    b=np.clip(changes(v,j),-12.,12.)/4
    old=np.clip(changes(v,j-5),-12.,12.)/4
    out={"macrocross":np.c_[d,b,d*b],"separate":np.c_[d,b,d*d],"lagged":np.c_[d,old,d*old]}
    return {k:np.where(ok[:,None],v,np.nan) for k,v in out.items()},ok


def check_arms():
    a=np.arange(40)*DAY
    v=10.+np.sin(np.arange(40)*.3)
    p=100.+np.cos(np.arange(40)*.2)
    t,x,y=join_source(a,p,a[1:],v[1:])
    np.testing.assert_array_equal(t,a[1:])
    orig=np.array([30*DAY])
    q,ok=arms(orig,t,x,y,0)
    assert ok.all() and not np.allclose(q["macrocross"],q["lagged"])
    x[t>20*DAY]*=30.
    y[t>20*DAY]*=4.
    k,n=arms(orig,t,x*17,y*55,0)
    assert n.all()
    for name in q:
        np.testing.assert_array_equal(q[name],k[name])
    assert not arms(orig,t[t<14*DAY],x[t<14*DAY],y[t<14*DAY],0)[1].any()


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
    out["paired_month"]={k:dict(delta=score["macrocross"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["macrocross"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["macrocross"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    archive=root/"macro_sources/vix_2015_2021.csv"
    assert sha256(archive.read_bytes()).hexdigest()==VIX_PIN
    data=np.genfromtxt(archive,delimiter=",",names=True,dtype=None,encoding="ascii")
    vt=data["date"].astype("datetime64[s]").astype(np.int64)
    assert np.all(np.diff(vt)>0) and (data["close"]>0).all() and vt[-1]<END
    dt,dp=source(root/"dollar_sources")
    dates,dollars,vix=join_source(dt,dp,vt,data["close"])
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    inp,eligible=arms(when-DAY,dates,dollars,vix,int(np.datetime64("2019-02-01","s").astype(int)))
    adjust=np.zeros(len(when),dtype=bool)
    all_preds={k:[] for k in ("constant","additive",*inp)}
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
    focused=report(when[adjust],y[adjust],p0[adjust],{k:v[adjust] for k,v in pp.items()}) if adjust.any() else dict(n=0)
    for k in inp:
        np.testing.assert_array_equal(pp[k][~adjust],pp["additive"][~adjust])
    usable={k:v for k,v in folds.items() if v["matched_training_n"]>=90 and v["matched_test_n"]>0}
    wins={k:sum(f["scores"]["macrocross"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["macrocross"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,vix_sha256=VIX_PIN,dollar_sha256=PIN,matched_dates=len(dates),numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
