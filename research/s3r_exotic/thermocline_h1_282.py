"""THERMOCLINE: agreement between perp mark-index spread and spot ETH/BTC."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,month,confusion,ba,read,files
from research.s3r_d1.compass_d1 import DAY,END
from research.s3r_exotic.reckon import record

PROTOCOL="ed04fd3cdd0814475cd8994d042daea7370097e0"
CONTROLS=("additive","addonly","delayed")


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


from research.s3r_exotic.phasejump_h1_248 import source as relative
from research.s3r_exotic.perpdistance_h1_230 import source as futures, PIN as PERP,exact
ETH="026c42289b020065c1fd1229ffdd9ff9b6b7ab07d8ef77468221e631c40ba1cf"


def glyph(b,e):
    return np.c_[b.mean(1),e.mean(1),np.abs(b).mean(1),np.abs(e).mean(1),
                 (b*e).mean(1),(np.sign(b)*np.sign(e)).mean(1)]


def arms(o,mark,index,eth):
    want=o[:,None]-np.arange(7,0,-1)*H1
    a,b,c,d=[exact(s,w) for s,w in ((mark,want[:,1:]),(index,want[:,1:]),(eth,want),(eth,want-24*H1))]
    ok=np.logical_and.reduce([(np.isfinite(v)&(v>0)).all(1) for v in (a,b,c,d)])
    a,b,c,d=[np.where(ok[:,None],v,1.) for v in (a,b,c,d)]
    basis=np.clip(1000*np.round(np.log(a/b),12),-1,1)
    def g(s):
        return glyph(basis,np.clip(100*np.round(np.log(s[:,1:]/s[:,:-1]),12),-1,1))
    main,late=g(c),g(d)
    return dict(thermocline=main,addonly=main[:,:4],delayed=late),ok


def check_arms():
    a=np.array([[.2,.3,-.4,-.5]])
    b=a*.2
    assert glyph(a,b)[0,-1]>0 and glyph(a,-b)[0,-1]<0
    assert np.array_equal(glyph(a,b)[:,[0,2,3]],glyph(a,-b)[:,[0,2,3]])
    t=np.arange(100)*H1
    idx=dict(zip(t,np.exp(np.sin(np.arange(100))*.001)))
    mark={k:v*1.0002 for k,v in idx.items()}
    eth=dict(zip(t,np.exp(np.cos(np.arange(100)*.3)*.0004)))
    o=t[80:81]
    x,ok=arms(o,mark,idx,eth)
    assert ok.all() and not np.array_equal(x["thermocline"],x["delayed"])
    eth[t[80]]=4.
    z,_=arms(o,{k:3*v for k,v in mark.items()},{k:3*v for k,v in idx.items()},eth)
    for k in x: np.testing.assert_array_equal(x[k],z[k])
    del eth[t[79]]
    assert not arms(o,mark,idx,eth)[1].any()


def source(root):
    mark,index=futures(root/"perpdistance_sources",root/"perpdistance_sources/perpdistance-pins-2021.json")
    eth,h=relative(root)
    assert h==ETH
    return mark,index,eth,{"perp":PERP,"ethbtc":ETH}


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
    out["paired_month"]={k:dict(delta=score["thermocline"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["thermocline"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["thermocline"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(out,root):
    check()
    check_arms()
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    mark,index,eth,pins=source(root)
    inp,eligible=arms(when-H1,mark,index,eth)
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
    wins={k:sum(f["scores"]["thermocline"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    changes=(pp["thermocline"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(changes[y].mean()+changes[~y].mean()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,upstream_content_sha256=orig_hash,external_sha256=pins,matched_mark_index_hours=len(mark.keys()&index.keys()),folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
