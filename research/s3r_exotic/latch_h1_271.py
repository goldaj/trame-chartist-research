"""LATCH: retain the most recent strong signed decision through a neutral zone."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_exotic.reckon import record
PROTOCOL="a2840466ea5c178233a1c8355d834dfb6137f831"
CONTROLS=("additive","instant","delayed")




def penalty(z,t,lag):
    if not lag:
        return np.zeros((z.shape[1],z.shape[1]))
    want=t-lag*H1
    j=np.minimum(np.searchsorted(t,want),len(t)-1)
    k=t[j]==want
    d=z[k]-z[j[k]]
    return d.T@d/max(1,len(d))


def overlay(x,q,train,score,eligible,y,t,lag):
    base=q[score].copy()
    a=train&eligible
    b=score&eligible
    if a.sum()<720 or not b.any():
        return base
    scale=np.maximum(1.,x[a].std(0))
    mean=x[a].mean(0)
    design=(x[a]-mean)/scale
    h=design.T@design/a.sum()+.25*penalty(design,t[a],lag)
    rhs=design.T@(y[a]-q[a])/a.sum()
    fit=np.linalg.solve(h+.1*np.eye(x.shape[1]),rhs)
    base[eligible[score]]=np.clip(q[b]+.5*((x[b]-mean)/scale@fit),0,1)
    return base


def glyph(t,z,c,h):
    out={k:np.full((len(t),4),np.nan) for k in ("latch","instant","delayed")}
    for j in range(7,len(t)):
        if not np.all(np.diff(t[j-7:j+1])==H1):
            continue
        ii=np.flatnonzero(np.abs(z[j-7:j+1])>.02)
        age=7-int(ii[-1]) if len(ii) else 0
        state=np.sign(z[j-age]) if len(ii) else 0.
        instant=np.sign(z[j]) if abs(z[j])>.02 else 0.
        out["latch"][j]=[state,state*age/8,state*c[j],state*h[j]]
        out["instant"][j]=[instant,0.,instant*c[j],instant*h[j]]
    regime=np.flatnonzero(t[4:]-t[:-4]==4*H1)+4
    out["delayed"][regime]=out["latch"][regime-4]
    return out


def check():
    t=np.arange(15)*H1
    z=np.zeros(15)
    c=np.ones(15)
    h=c*2
    z[4]=.03
    z[7]=.02
    a=glyph(t,z,c,h)
    z[4]=-.03
    b=glyph(t,z,c,h)
    np.testing.assert_array_equal(a["latch"][7],-b["latch"][7])
    np.testing.assert_array_equal(a["instant"][7],b["instant"][7])
    assert abs(a["latch"][7,1])==3/8
    assert a["latch"][12,0]==0.
    z[-1]=.9
    for k,v in glyph(t,z,c,h).items():
        np.testing.assert_array_equal(v[:-1],b[k][:-1])
    tg=t.copy()
    tg[7:]+=H1
    assert np.isnan(glyph(tg,z,c,h)["latch"][7]).all()
    tx=np.arange(900)*H1
    x=np.arange(len(tx))[:,None]/50
    y=np.arange(len(tx))%3==0
    q=np.full_like(tx,.53,dtype=float)
    tr=tx<800*H1
    p=overlay(x,q,tr,~tr,tx>=0,y,tx,0)
    y[~tr]=~y[~tr]
    np.testing.assert_array_equal(p,overlay(x,q,tr,~tr,tx>=0,y,tx,0))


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
    out["paired_month"]={k:dict(delta=score["latch"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["latch"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["latch"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(out,root):
    check()
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    margins=[np.round(stored[k]-p_all,12) for k in ("cut","whole","hour")]
    inp=glyph(when,margins[0],10*margins[1],10*margins[2])
    eligible=np.logical_and.reduce([np.isfinite(x).all(axis=1) for x in inp.values()])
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
            pp[k]=overlay(f,base,train,score,eligible,full_y,when,0)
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
    wins={k:sum(f["scores"]["latch"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["latch"]>p0)!=(pp["additive"]>p0)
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
