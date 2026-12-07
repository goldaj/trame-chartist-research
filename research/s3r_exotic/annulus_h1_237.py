"""ANNULUS: residual contrasts in center versus surrounding cells."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_exotic.reckon import record
PROTOCOL="cd9c714b2c5ce0a9226337bfc2bf616d029a472f"
CONTROLS=("additive","center","permuted")


AXIS=np.arange(36)
RING=(np.maximum(np.abs(AXIS[:,None]//6-AXIS[None,:]//6),
                 np.abs(AXIS[:,None]%6-AXIS[None,:]%6))==1).astype(float)
PERM=np.array([0,3,5,1,4,2])


def correction(tr,te,res,ring):
    mass=np.bincount(tr,minlength=36).astype(float)
    flux=np.bincount(tr,weights=res,minlength=36)
    center=flux/(mass+60)
    if ring:
        center=center-(RING@flux)/(RING@mass+60)
    return center[te]


def overlay(x,q,train,score,eligible,y,ring):
    out=q[score].copy()
    a=train&eligible; b=score&eligible
    if a.sum()>=720 and b.any():
        out[eligible[score]]=np.clip(q[b]+.5*correction(x[a],x[b],y[a]-q[a],ring),0.,1.)
    return out


def check():
    tr=np.r_[np.full(60,14),np.full(60,13),np.full(60,35)]
    x=np.array([14])
    y=np.r_[np.full(60,.2),np.full(60,.5),np.full(60,-.1)]
    assert correction(tr,x,y,True)[0]<0.
    z=y.copy(); z[60:120]*=-1
    assert correction(tr,x,z,True)[0]>0.
    np.testing.assert_array_equal(correction(tr,x,z,False),correction(tr,x,y,False))


def arms(origins,t,p,margin):
    ticks=origins[:,None]-np.arange(8,-1,-1)*H1
    i=np.minimum(np.searchsorted(t,ticks),len(t)-1)
    ok=(t[i]==ticks).all(1)&np.isfinite(p[i]).all(1)&(p[i]>0.).all(1)
    x=np.round(np.diff(np.log(np.where(ok[:,None],p[i],1.)),axis=1),12)
    den=np.abs(x).sum(1)
    flow=np.round(np.divide(x.sum(1),den,out=np.zeros(len(x)),where=den>0.),12)
    c=np.searchsorted([-.025,-.010,0.,.010,.025],margin,side="right")
    z=np.searchsorted([-.6,-.2,0.,.2,.6],flow,side="right")
    return {"annulus":6*c+z,"center":6*c+z,"permuted":6*c+PERM[z]},ok


def check_arms():
    t=np.arange(80)*H1
    p=np.exp(np.cumsum(np.sin(np.arange(80))*.01))
    m=np.linspace(-.04,.04,10)
    q,ok=arms(t[50:60],t,p,m)
    assert ok.all()
    np.testing.assert_array_equal(q["annulus"]//6,q["permuted"]//6)
    assert np.unique(q["annulus"]).size==np.unique(q["permuted"]).size
    p[60:]*=30
    future,_=arms(t[50:60],t,p*100,m)
    for k in q:
        np.testing.assert_array_equal(q[k],future[k])
    keep=t!=t[53]
    assert not arms(t[58:59],t[keep],p[keep],m[:1])[1].any()
    x=np.arange(1000)%36
    y=x%3==0
    q=np.full(1000,.4)
    t=np.arange(1000)
    a=overlay(x,q,t<900,t>=900,t!=999,y,True)
    y[900:]=~y[900:]
    np.testing.assert_array_equal(a,overlay(x,q,t<900,t>=900,t!=999,y,True))
    assert a[-1]==q[-1]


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
    out["paired_month"]={k:dict(delta=score["annulus"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["annulus"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["annulus"]-boot[k],.05/3)))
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
    inp,eligible=arms(when-H1,ts+H1,p,base-p_all)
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
            pp[k]=overlay(f,base,train,score,eligible,full_y,k!="center")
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
    wins={k:sum(f["scores"]["annulus"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["annulus"]>p0)!=(pp["additive"]>p0)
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
