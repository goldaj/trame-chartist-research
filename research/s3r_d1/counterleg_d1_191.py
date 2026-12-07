"""COUNTERLEG: directional disagreement in an implied cross denomination."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_d1.anchormark_d1 import record
from research.s3r_exotic.ethphase_source import MONTHS,load_month,URL

PROTOCOL="b49d3701993f01860ebe45ffb32ff1fade88389e"
CONTROLS=("additive","relative","lagged")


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



def glyph(b,e):
    tot=np.abs(b).sum(1,keepdims=True)
    raw=np.where(b*e<0,b,0.)
    return np.round(np.divide(raw,tot,out=np.zeros_like(raw),where=tot>0.),12)


def arms(o,eth,spot):
    want=o[:,None]-H1*np.arange(25,0,-6)
    def returns(tape,keys):
        a=np.array([[tape.get(v,np.nan) for v in row] for row in keys])
        ok=np.isfinite(a).all(1)&(a>0.).all(1)
        p=np.where(ok[:,None],a,1.)
        return np.round(np.log(p[:,1:]/p[:,:-1]),12),ok
    b,k=returns(spot,want)
    e,m=returns(eth,want)
    d,l=returns(eth,want-H1)
    ok=k&m&l
    out=dict(counterleg=glyph(b,np.round(b+e,12)),relative=glyph(b,e),
             lagged=glyph(b,np.round(b+d,12)))
    return {k:np.where(ok[:,None],v,np.nan) for k,v in out.items()},ok


def check_arms():
    b=np.array([[1.,-2.,1.,0.]])
    e=np.array([[-.5,3.,-2.,1.]])
    np.testing.assert_array_equal(glyph(b,b+e),[[0.,-.5,.25,0.]])
    np.testing.assert_array_equal(glyph(b,e),[[.25,-.5,.25,0.]])
    t=np.arange(100)*H1
    o=t[75:76]
    p=np.exp(np.cumsum(np.sin(np.arange(100))*.02))
    v=np.exp(np.cumsum(np.cos(np.arange(100))*.01))
    a,k=arms(o,dict(zip(t,v)),dict(zip(t,p)))
    assert k.all()
    p[75:]*=30
    v[75:]*=30
    after,l=arms(o,dict(zip(t,v*3)),dict(zip(t,p*7)))
    assert l.all()
    for k in a:
        np.testing.assert_array_equal(a[k],after[k])
    changed=dict(zip(t,p))
    del changed[t[74]]
    assert not arms(o,dict(zip(t,v)),changed)[1].any()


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
    out["paired_month"]={k:dict(delta=score["counterleg"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["counterleg"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["counterleg"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,private,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    spot=dict(zip(ts+H1,p))
    tape={}; hashes={}
    pins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    assert sorted(pins)==MONTHS
    for m in MONTHS:
        info,v=load_month(private,m,False)
        assert info["sha256"]==pins[m]
        assert not tape.keys()&v.keys()
        tape.update(v);hashes[m]=info
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    inp,eligible=arms(when-DAY,tape,spot)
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
    wins={k:sum(f["scores"]["counterleg"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["counterleg"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,sources=hashes,archive_url=URL,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
