"""GLYPHMATCH: symbolic dictionaries aligned by the current return sign."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import END


from research.s3r_exotic.reckon import record
PROTOCOL="5ada82e0421d8a2b9ab8907287a5ddd75ba63cfd"
CONTROLS=("additive","plain","lagged")


def glyph(r,lag=None):
    if lag is None:
        side=np.ones(len(r))
    else:
        side=np.where(r[:,lag]<0.,-1.,1.)
    z=r[:,1:]
    total=np.abs(z).sum(1,keepdims=True)
    s=np.divide(z.reshape(len(z),4,3).sum(2)*side[:,None],total,
                out=np.zeros((len(z),4)),where=total>0.)
    digits=(s>1/8).astype(int)-(s< -1/8).astype(int)+1
    return digits@3**np.arange(4),side


def arms(origins,t,p):
    wanted=origins[:,None]-np.arange(13,-1,-1)*H1
    ix=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    z=np.where(t[ix]==wanted,np.log(p[ix]),np.nan)
    ok=np.isfinite(z).all(1)
    r=np.round(np.diff(np.where(ok[:,None],z,0.),axis=1),12)
    out={"glyphmatch":glyph(r,-1),"plain":glyph(r),"lagged":glyph(r,-2)}
    return out,ok


def overlay(x,q,train,score,eligible,y):
    base=q[score].copy()
    a=train&eligible; b=score&eligible
    if a.sum()<720 or not b.any():
        return base,0
    key,sg=x
    ct=np.bincount(key[a],minlength=81)[key[b]]
    sm=np.bincount(key[a],weights=(y[a]-q[a])*sg[a],minlength=81)[key[b]]
    scaled=np.where(ct>=24,.5*sm/(ct+20)*sg[b],0.)
    base[eligible[score]]=np.clip(q[b]+scaled,0.,1.)
    return base,int((ct>=24).sum())


def check():
    n=900
    x=np.arange(n)
    codes=(x%4,np.where(x%3>0,1.,-1.))
    q=np.full(n,.54); y=x%5>1
    ok=x!=n-1
    p,v=overlay(codes,q,x<800,x>=800,ok,y)
    assert v==99 and p[-1]==q[-1]
    y[800:]=~y[800:]
    np.testing.assert_array_equal(p,overlay(codes,q,x<800,x>=800,ok,y)[0])
    np.testing.assert_array_equal(q[800:],overlay(codes,q,x<70,x>=800,ok,y)[0])


def check_arms():
    a=.01*np.sin(np.arange(13)*.21)[None,:]
    u,v=glyph(a,-1)
    c,d=glyph(-a,-1)
    np.testing.assert_array_equal(u,c)
    np.testing.assert_array_equal(v,-d)
    t=np.arange(360)*H1
    p=np.exp(np.sin(np.arange(len(t))*.42)*.1)
    when=np.array([350*H1])
    a,ok=arms(when,t,p)
    assert ok.all()
    p[351:]*=30.
    b,_=arms(when,t,3*p)
    for k in a:
        np.testing.assert_array_equal(a[k][0],b[k][0])
        np.testing.assert_array_equal(a[k][1],b[k][1])
    keep=t!=when[0]-13*H1
    assert not arms(when,t[keep],p[keep])[1].any()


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
    out["paired_month"]={k:dict(delta=score["glyphmatch"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["glyphmatch"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["glyphmatch"]-boot[k],.05/3)))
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
    inp,eligible=arms(when-H1,ts+H1,p)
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
        active={}
        for k,f in inp.items():
            pp[k],active[k]=overlay(f,base,train,score,eligible,full_y)
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(ym)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":float(prior[0]),"matched_training_n":n,"matched_test_n":int((score&eligible).sum()),"dictionary_coverage":active,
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
    wins={k:sum(f["scores"]["glyphmatch"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["glyphmatch"]>p0)!=(pp["additive"]>p0)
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
