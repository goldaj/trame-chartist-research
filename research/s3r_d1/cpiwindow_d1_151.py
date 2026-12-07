"""CPIWINDOW: path efficiency after dated CPI release windows."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_d1.anchormark_d1 import record
PROTOCOL="eb75f45ba616fe3fd6f7cfe15b5f84db665f3c67"
CONTROLS=("additive","week","fortnight")


def overlay(x,q,train,score,eligible,y):
    base=q[score].copy()
    a=train&eligible
    b=score&eligible
    if a.sum()<30 or not b.any():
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


from research.s3r_exotic.printtime_h1_225 import source,URL,PIN,RAW_PIN

def glyph(p):
    z=np.round(np.diff(np.log(p)),12)
    before,after=z[:8],z[8:]
    signed=after.sum()
    total=np.abs(after).sum()
    a,b=np.abs(before).mean(),np.abs(after).mean()
    e=signed/total if total>0. else 0.
    c=(b-a)/(b+a) if b+a>0. else 0.
    return np.array([np.clip(100*signed,-5.,5.),e,c,e*c])


def arms(origins,t,p,release):
    tape=dict(zip(t,p))
    inp={}; eligible={}
    for name,lag in (("cpiwindow",0),("week",7),("fortnight",14)):
        ready=release+lag*DAY
        assert np.all(ready%H1==0)
        i=np.searchsorted(ready,origins,"left")-1
        z=np.full((len(origins),4),np.nan)
        for k in np.flatnonzero(i>=0):
            start=ready[i[k]]
            if origins[k]-start>=5*DAY:
                continue
            keys=range(start-8*H1,origins[k]+H1,H1)
            x=np.array([tape.get(v,np.nan) for v in keys])
            if np.isfinite(x).all() and (x>0.).all():
                z[k]=glyph(x)
        inp[name]=z
        eligible[name]=np.isfinite(z).all(1)
    return inp,eligible


def check_arms():
    x=np.exp(np.r_[0.,np.cumsum(np.r_[np.zeros(8),[.01,.01]])])
    np.testing.assert_array_equal(glyph(x),[2.,1.,1.,1.])
    assert not glyph(np.ones(20)).any()
    t=np.arange(360)*H1
    p=np.exp(np.sin(np.arange(360))*.01)
    origins=t[[12,13,16,131,132]]
    r=np.array([12*H1])
    a,ok=arms(origins,t,p,r)
    np.testing.assert_array_equal(ok["cpiwindow"],[False,True,True,True,False])
    p[133:]*=30
    b,k=arms(origins,t,p*10,np.r_[r,180*H1])
    for name in a:
        np.testing.assert_array_equal(a[name],b[name])
        np.testing.assert_array_equal(ok[name],k[name])
    keep=t!=8*H1
    assert not arms(origins,t[keep],p[keep],r)[1]["cpiwindow"].any()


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
    out["paired_month"]={k:dict(delta=score["cpiwindow"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["cpiwindow"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["cpiwindow"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root,private):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    inp,eligible=arms(when-DAY,ts+H1,p,source(private))
    adjust={k:np.zeros(len(when),dtype=bool) for k in inp}
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for ym in np.unique(month(when)):
        a,b=[int(v.astype("datetime64[s]").astype(int)) for v in (ym,ym+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        n={k:int((train&v).sum()) for k,v in eligible.items()}
        prior=p_all[score]
        pp={"constant":prior.copy(),"additive":base[score]}
        for k,f in inp.items():
            if n[k]>=30:
                adjust[k] |= score&eligible[k]
            pp[k]=overlay(f,base,train,score,eligible[k],full_y)
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(ym)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":float(prior[0]),"matched_training_n":n,"matched_test_n":{k:int((score&v).sum()) for k,v in eligible.items()},
            "last_calibration_label":int(when[train].max()) if train.any() else None,
            "scores":{k:dict(ba=float(ba(confusion(full_y[score],p,prior).sum(0))),brier=float(np.mean((p-full_y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(full_y[score]);all_prior.append(prior)
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    joined=report(when,y,p0,pp)
    mask=adjust["cpiwindow"]
    focused=report(when[mask],y[mask],p0[mask],{k:v[mask] for k,v in pp.items()})
    for k in inp:
        np.testing.assert_array_equal(pp[k][~adjust[k]],pp["additive"][~adjust[k]])
    annual={}
    for year in range(2017,2022):
        test=(when>=int(np.datetime64(str(year),"s").astype(int)))&(when<int(np.datetime64(str(year+1),"s").astype(int)))
        annual[str(year)]={k:float(ba(confusion(y[test],p[test],p0[test]).sum(0))) for k,p in pp.items()}
    wins={k:sum(v["cpiwindow"]>v[k] for v in annual.values()) for k in CONTROLS}
    joined["years_positive"]=wins
    joined["annual_ba"]=annual
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["cpiwindow"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":mask,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,source_meta_sha256=PIN,source_raw_sha256=RAW_PIN,source_url=URL,numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible={k:int(v.sum()) for k,v in eligible.items()},eligible_mass=float(.5*(eligible["cpiwindow"][y].mean()+eligible["cpiwindow"][~y].mean())),
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(pooled=joined,adjustable=focused,n_eligible={k:int(v.sum()) for k,v in eligible.items()},eligible_mass=float(.5*(eligible["cpiwindow"][y].mean()+eligible["cpiwindow"][~y].mean()))),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--private",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.root,cli.private)
