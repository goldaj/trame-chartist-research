"""STRAIN: the ratio of Bitstamp displacement to Binance flow."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_d1.anchormark_d1 import record
from research.s3r_exotic.binance_flows import load_flows,window,check as check_flow

PROTOCOL="04ff2d728f44424c65bf8220ee15179e7371d215"
CONTROLS=("additive","raw","rotated")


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


def glyph(r,f,ratio):
    v=r/(.1+np.abs(f)) if ratio else r
    return np.c_[(v*(f>0.)).mean(1),(v*(f<0.)).mean(1)]


def arms(origins,tape,t,p):
    flow,ok=window(origins,tape,24)
    vol=flow[:,:,0]
    ok &= (vol>0.).all(1)
    f=np.divide(2.*flow[:,:,1]-vol,vol,out=np.zeros_like(vol),where=vol>0.)
    wanted=origins[:,None]-np.arange(25)*H1
    ix=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    b=np.where(t[ix]==wanted,np.log(p[ix]),np.nan)
    ok &= np.isfinite(b).all(1)
    r=np.clip(100*np.round(b[:,:-1]-b[:,1:],12),-2.,2.)
    out={k:[] for k in ("strain","raw","rotated")}
    for n in (6,24):
        q=f[:,:n]
        out["strain"].append(glyph(r[:,:n],q,True))
        out["raw"].append(glyph(r[:,:n],q,False))
        out["rotated"].append(glyph(r[:,:n],np.roll(q,3,axis=1),True))
    return {k:np.where(ok[:,None],np.column_stack(v),np.nan) for k,v in out.items()},ok


def check_arms():
    check_flow()
    r=np.array([[.25,-.25]])
    f=np.array([[.4,-.9]])
    np.testing.assert_array_equal(glyph(r,f,True),[[.25,-.125]])
    np.testing.assert_array_equal(glyph(r,f,False),[[.125,-.125]])
    t=np.arange(80)*H1
    r=np.zeros(80)
    r[69:71]=[-.01,.01]
    p=np.exp(np.cumsum(r))
    tape={v:(4.,2.,1.,1.) for v in t}
    tape[t[70]]=(4.,3.,1.,1.)
    orig=t[70:71]
    q,ok=arms(orig,tape,t,p)
    assert ok.all() and all((q["strain"]!=q[k]).any() for k in ("raw","rotated"))
    p[71:]*=30.
    tape[t[71]]=(1.,1.,1.,1.)
    a,n=arms(orig,tape,t,p*17)
    assert n.all()
    for k in q:
        np.testing.assert_array_equal(q[k],a[k])
    del tape[t[47]]
    assert not arms(orig,tape,t,p)[1].any()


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
    out["paired_month"]={k:dict(delta=score["strain"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["strain"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["strain"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,private,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    tape,hashes,invalid=load_flows(private)
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    inp,eligible=arms(when-DAY,tape,ts+H1,p)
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
    wins={k:sum(f["scores"]["strain"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["strain"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,sources=hashes,invalid_native_fields=invalid,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.data,cli.out,cli.private,cli.root)
