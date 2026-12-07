"""FUNDINGECHO: joint differences in settled rates and own mark-index price."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_d1.anchormark_d1 import record
PROTOCOL="110c8f2aa62cd5f5163de78ecb874d1715fd9fc4"
CONTROLS=("additive","index","rotated")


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


from research.s3r_exotic.perpdistance_h1_230 import source,exact,BASE,PIN,PIN_COMMIT

from research.s3r_d1.funding import MONTHS,month_source

STEP=8*H1

def glyph(f,g):
    z=f*g
    return np.c_[f.mean(1),g.mean(1),z.mean(1),z[:,-3:].mean(1)-z[:,:3].mean(1)]


def arms(origins,mark,index,tape):
    settle=(origins-2*H1)//STEP*STEP
    want=settle[:,None]-np.arange(6,-1,-1)*STEP
    a,b,p=(exact(m,want) for m in (mark,index,tape))
    ok=np.all(np.isfinite(a)&np.isfinite(b)&np.isfinite(p)&(a>0)&(b>0),axis=1)
    a,b=[np.where(ok[:,None],v,1.) for v in (a,b)]
    spread=np.round(np.log(a/b),12)
    f=np.sign(np.round(np.diff(p,axis=1),12))
    g=np.sign(np.diff(spread,axis=1))
    u=np.sign(np.round(np.diff(np.log(b),axis=1),12))
    out={"fundingecho":glyph(f,g),"index":glyph(f,u),"rotated":glyph(np.roll(f,2,axis=1),g)}
    return {k:np.where(ok[:,None],v,np.nan) for k,v in out.items()},ok


def check_arms():
    a=np.array([[1.,-1.,1.,-1.,1.,-1.]])
    np.testing.assert_array_equal(glyph(a,a),[[0.,0.,1.,0.]])
    np.testing.assert_array_equal(glyph(a,-a),[[0.,0.,-1.,0.]])
    t=np.arange(80)*STEP
    p=np.exp(np.sin(np.arange(80))*.01)
    q=p*np.exp(np.cos(np.arange(80))*.0004)
    a,b,c=(dict(zip(t,v)) for v in (q,p,np.cos(np.arange(80))*.001))
    o=np.array([t[49]+2*H1])
    z,ok=arms(o,a,b,c)
    assert ok.all() and not np.array_equal(z["fundingecho"],z["rotated"])
    a[t[50]]*=20;c[t[51]]*=10
    v,ok=arms(o,{k:x*7 for k,x in a.items()},{k:x*7 for k,x in b.items()},c)
    assert ok.all()
    for k in z:
        np.testing.assert_array_equal(z[k],v[k])
    del a[t[49]]
    assert not arms(o,a,b,c)[1].any()
    assert arms(o-H1,a,b,c)[1].all()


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
    out["paired_month"]={k:dict(delta=score["fundingecho"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["fundingecho"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["fundingecho"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root,private,pins,funding):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    tape={}; hashes={}
    for m in MONTHS:
        info,v=month_source(funding,m,False)
        assert not tape.keys()&v.keys()
        tape.update(v);hashes[m]=info
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    inp,eligible=arms(when-DAY,*source(private,pins),tape)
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
    wins={k:sum(f["scores"]["fundingecho"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["fundingecho"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,source_manifest_sha256=PIN,source_pin_commit=PIN_COMMIT,funding_sources=hashes,source_url=BASE,numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--pins",type=Path,required=True)
    p.add_argument("--funding",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.root,cli.private,cli.pins,cli.funding)
