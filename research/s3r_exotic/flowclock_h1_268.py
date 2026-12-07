"""FLOWCLOCK: endpoint-chord deviations at cumulative volume quantiles."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_exotic.reckon import record
PROTOCOL="be96e1ea7dd95694e5597e04bbcd57af4cb1bb8c"
CONTROLS=("additive","uniform","turned")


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



Q=np.arange(1,8)/8.


def glyph(z,v):
    cum=np.cumsum(v,axis=1)
    tot=cum[:,-1:]
    clock=np.round(np.divide(cum,tot,out=np.zeros_like(cum),where=tot>0.),12)
    hit=(clock[:,:,None]>=Q).argmax(1)+1
    e=np.take_along_axis(z,hit,axis=1)-z[:,-1:]*Q
    scale=np.abs(np.diff(z,axis=1)).sum(1,keepdims=True)
    return np.round(8*np.divide(e,scale,out=np.zeros_like(e),where=scale>0.),12)


def arms(o,t,p,v):
    assert (np.diff(t)>0).all() and (t%H1==0).all()
    first,last=[np.minimum(np.searchsorted(t,k),len(t)-1) for k in (o-32*H1,o)]
    ok=(t[first]==o-32*H1)&(t[last]==o)&(last-first==32)
    ix=np.clip(first[:,None]+np.arange(33),0,len(t)-1)
    m=p[ix]
    vv=v[ix[:,1:]]
    ok&=(np.isfinite(m)&(m>0.)).all(1)&(np.isfinite(vv)&(vv>=0.)).all(1)&(vv.sum(1)>0.)
    m=np.where(ok[:,None],m,1.)
    z=np.round(np.log(m/m[:,:1]),12)
    vv=np.where(ok[:,None],vv,1.)
    return dict(flowclock=glyph(z,vv),uniform=glyph(z,np.ones_like(vv)),turned=glyph(z,np.roll(vv,9,axis=1))),ok


def check_arms():
    z=np.arange(33,dtype=float)[None,:]
    np.testing.assert_array_equal(glyph(z,np.ones((1,32))),np.zeros((1,7)))
    v=np.zeros((1,32));v[0,0]=1.
    np.testing.assert_array_equal(glyph(z,v),(.25-np.arange(1,8))[None,:])
    t=np.arange(200)*H1
    o=t[160:161]
    p=np.exp(np.cumsum(np.sin(np.arange(200))*.001))
    v=np.cos(np.arange(200)*.1)+2.
    f,ok=arms(o,t,p,v)
    assert ok.all() and not np.array_equal(f["turned"],f["flowclock"])
    p[161:]*=30
    v[161:]*=30
    future,_=arms(o,t,p*100,v*20)
    for k in f:
        np.testing.assert_array_equal(f[k],future[k])
    keep=t!=t[149]
    assert not arms(o,t[keep],p[keep],v[keep])[1].any()
    assert not arms(o,t,p,v*0)[1].any()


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
    out["paired_month"]={k:dict(delta=score["flowclock"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["flowclock"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["flowclock"]-boot[k],.05/3)))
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
        train=when<a-20*H1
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
    wins={k:sum(f["scores"]["flowclock"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["flowclock"]>p0)!=(pp["additive"]>p0)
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
