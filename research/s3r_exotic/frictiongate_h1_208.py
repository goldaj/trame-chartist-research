"""FRICTIONGATE: relative participation between aligned sessions."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import END


from research.s3r_exotic.reckon import record
PROTOCOL="6b610c9da42a55a7bd582a6fe17486455caf2fd9"
CONTROLS=("additive","separate","earlier")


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


def balance(a,b):
    return np.round(np.divide(a-b,a+b,out=np.zeros_like(a),where=(a+b)>0.),12)


def glyph(r0,r1,v0,v1,coupled=True):
    s=np.sign(r0)
    u=balance(np.abs(r0),np.abs(r1))
    v=balance(v0,v1)
    return np.c_[u,v,s*(u-v),s*u*v] if coupled else np.c_[u,v,s*u,s*v]


def arms(origins,t,p,v):
    want=origins[:,None]-np.arange(34)*H1
    i=np.minimum(np.searchsorted(t,want),len(t)-1)
    ok=(t[i]==want).all(1)&np.isfinite(p[i]).all(1)&np.isfinite(v[i]).all(1)&(p[i]>0.).all(1)&(v[i]>=0.).all(1)
    q=np.log(np.where(ok[:,None],p[i],1.))
    z=np.where(ok[:,None],v[i],0.)
    r0=np.round(q[:,0]-q[:,6],12);r1=np.round(q[:,24]-q[:,30],12)
    v0=z[:,:6].sum(1);v1=z[:,24:30].sum(1);v2=z[:,27:33].sum(1)
    out={"frictiongate":glyph(r0,r1,v0,v1),"separate":glyph(r0,r1,v0,v1,False),
         "earlier":glyph(r0,r1,v0,v2)}
    return {k:np.where(ok[:,None],a,np.nan) for k,a in out.items()},ok


def check_arms():
    a=np.array([.1]);v=np.array([2.])
    np.testing.assert_array_equal(glyph(a,a,v,v),0.)
    q=glyph(a,-.5*a,v,2*v)
    np.testing.assert_allclose(q,[[1/3,-1/3,2/3,-1/9]],atol=1e-12)
    t=np.arange(360)*H1
    p=np.exp(np.sin(np.arange(len(t))*.42)*.1)
    v=np.exp(np.cos(np.arange(len(t))*.77))
    when=np.array([350*H1])
    a,ok=arms(when,t,p,v)
    assert ok.all() and (a["frictiongate"]!=a["earlier"]).any()
    p[351:]*=30.;v[351:]*=2.
    b,_=arms(when,t,3*p,17*v)
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])
    keep=t!=when[0]-33*H1
    assert not arms(when,t[keep],p[keep],v[keep])[1].any()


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
    out["paired_month"]={k:dict(delta=score["frictiongate"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["frictiongate"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["frictiongate"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,v=read("H1",folder)
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    inp,eligible=arms(when-H1,ts+H1,p,v)
    adjust=np.zeros(len(when),dtype=bool)
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for ym in np.unique(month(when)):
        a,b=[int(v.astype("datetime64[s]").astype(int)) for v in (ym,ym+1)]
        train=when<a-34*H1
        score=(when>=a)&(when<b)
        n=int((train&eligible).sum())
        if n>=720:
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
    usable={k:v for k,v in folds.items() if v["matched_training_n"]>=720 and v["matched_test_n"]>0}
    wins={k:sum(f["scores"]["frictiongate"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["frictiongate"]>p0)!=(pp["additive"]>p0)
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
