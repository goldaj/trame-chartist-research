"""LEXICON: variable suffix decoding of intraday words."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_d1.anchormark_d1 import record

PROTOCOL="ac1d71e241bc178d9aba9ba2e5f634bfc5fcef31"
CONTROLS=("additive","one","bag")


def overlay(x,q,train,score,eligible,y):
    base=q[score].copy()
    a=train&eligible
    b=score&eligible
    depth=np.zeros(score.sum(),dtype=int)
    if a.sum()<90 or not b.any():
        return base,depth
    extra=np.zeros(b.sum())
    selected=np.zeros(b.sum(),dtype=int)
    for i,k in enumerate(x.T):
        freq=np.bincount(k[a],minlength=81)[k[b]]
        mass=np.bincount(k[a],weights=(y[a]-q[a]),minlength=81)[k[b]]
        use=freq>=12
        extra[use]=mass[use]/(freq[use]+12)
        selected[use]=i+1
    base[eligible[score]]=np.clip(q[b]+.5*extra,0,1)
    depth[eligible[score]]=selected
    return base,depth


def check():
    x=np.arange(102)
    codes=np.c_[x%2,x%21]
    q=np.full(102,.5)
    y=x%3==0
    use=x!=101
    p,d=overlay(codes,q,x<95,x>=95,use,y)
    assert p[-1]==q[-1] and np.array_equal(d,[1,1,1,1,1,1,0])
    y[95:]=~y[95:]
    np.testing.assert_array_equal(p,overlay(codes,q,x<95,x>=95,use,y)[0])
    np.testing.assert_array_equal(q[95:],overlay(codes,q,x<10,x>=95,use,y)[0])


def glyph(r):
    a=np.abs(r).sum(1,keepdims=True)
    b=r.reshape(-1,4,6).sum(2)
    s=np.divide(b,a,out=np.zeros_like(b),where=a>0.)
    return (s>1/8).astype(int)-(s< -1/8).astype(int)+1


def arms(origins,t,p):
    grid=origins[:,None]-np.arange(24,-1,-1)*H1
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1)
    raw=np.where(t[ix]==grid,np.log(p[ix]),np.nan)
    ok=np.isfinite(raw).all(1)
    r=np.round(np.diff(np.where(ok[:,None],raw,0.),axis=1),12)
    digits=glyph(r)
    keys=np.cumsum(digits[:,::-1]*3**np.arange(4),axis=1)
    bag=5*(digits==0).sum(1)+(digits==1).sum(1)
    return {"lexicon":keys,"one":keys[:,:1],"bag":bag[:,None]},ok


def check_arms():
    r=np.repeat([0.,-2.,1.,1.],6)[None,:]
    np.testing.assert_array_equal(glyph(r),[[1,0,2,2]])
    t=np.arange(80)*H1
    p=np.exp(np.cumsum(.01*np.sin(np.arange(80)*.8)))
    orig=t[70:71]
    q,ok=arms(orig,t,p)
    assert ok.all() and q["lexicon"].shape==(1,4)
    p[71:]*=30.
    k,n=arms(orig,t,p*17)
    assert n.all()
    for name in q:
        np.testing.assert_array_equal(q[name],k[name])
    keep=t!=t[46]
    assert not arms(orig,t[keep],p[keep])[1].any()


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
    out["paired_month"]={k:dict(delta=score["lexicon"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["lexicon"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["lexicon"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    inp,eligible=arms(when-DAY,ts+H1,p)
    adjust=np.zeros(len(when),dtype=bool)
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    lengths=np.zeros(5,dtype=int)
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
            pp[k],used=overlay(f,base,train,score,eligible,full_y)
            if k=="lexicon":
                lengths+=np.bincount(used,minlength=5)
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
    wins={k:sum(f["scores"]["lexicon"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["lexicon"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,suffix_lengths=lengths.tolist(),n_eligible=int(eligible.sum()),
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(pooled=joined,adjustable=focused,suffix_lengths=lengths.tolist(),n_eligible=int(eligible.sum())),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.data,cli.out,cli.root)
