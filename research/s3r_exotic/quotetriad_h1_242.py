"""QUOTETRIAD: relative quoted BTC gaps with fixed stablecoin conversion."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,month,confusion,ba,read,files
from research.s3r_d1.compass_d1 import DAY,END
from research.s3r_exotic.reckon import record

PROTOCOL="58f90bd37b5de48a62bd618c5badd7b61188d326"
CONTROLS=("additive","uncorrected","inverse")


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


from research.s3r_exotic.pegstress_h1_238 import source as stable_source,PIN,PIN_COMMIT
from research.s3r_exotic.binance_full import load_month
from research.s3r_exotic.perpdistance_h1_230 import exact
BTC_PIN="a9e05a8f5523f4e50335e85d53503352ad365e1735238407283cb4fdb45049b7"


def arms(origins,current,bit,binance,stable):
    want=origins[:,None]-(1+np.arange(25))*H1
    a,b,c=(exact(t,want) for t in (bit,binance,stable))
    ok=(np.isfinite(a)&np.isfinite(b)&np.isfinite(c)&(a>0.)&(b>0.)&(c>0.)).all(1)
    a,b,c=[np.where(ok[:,None],v,1.) for v in (a,b,c)]
    x=np.log(b/a)
    g=np.log(c)
    def glyph(rel):
        s=np.round(rel[:,0,None]-rel[:,1:],12)
        e=np.clip(100*np.median(s,axis=1),-1.,1.)
        f=np.clip(100*s[:,5],-1.,1.)
        return np.c_[e,f,np.sign(s).mean(1),e*current]
    out={"quotetriad":glyph(x-g),"uncorrected":glyph(x),"inverse":glyph(x+g)}
    return {k:np.where(ok[:,None],v,np.nan) for k,v in out.items()},ok


def check_arms():
    t=np.arange(100)*H1
    p=7000.+np.arange(100)
    s=np.ones(100); s[78:80]*=1.008
    a,b,c=(dict(zip(t,v)) for v in (p,p*s,s))
    o=t[80:81]
    f,ok=arms(o,np.ones(1),a,b,c)
    assert ok.all() and f["uncorrected"][0,0]>0.
    np.testing.assert_array_equal(f["quotetriad"],0.)
    a[t[80]]=2.; c[t[81]]=3.
    g,_=arms(o,np.ones(1),{k:v*100 for k,v in a.items()},b,c)
    for k in f:
        np.testing.assert_array_equal(f[k],g[k])
    del c[t[79]]
    assert not arms(o,np.ones(1),a,b,c)[1].any()
    assert arms(o-H1,np.ones(1),a,b,c)[1].all()


def binance_source(root):
    path=root/"crossvenue02/analysis/metrics.json"
    assert sha256(path.read_bytes()).hexdigest()==BTC_PIN
    plan=json.loads(path.read_text())["months"]
    tape={}; months=0
    for part in plan:
        if part["month"]<"2020-01":
            continue
        assert part["month"]<"2022-01"
        info,v=load_month(root/"crossvenue02",part["month"],False)
        assert info==part and not tape.keys()&v.keys()
        tape.update(v);months+=1
    assert months==24
    return tape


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
    out["paired_month"]={k:dict(delta=score["quotetriad"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["quotetriad"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["quotetriad"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(out,root):
    check()
    check_arms()
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    folder=root/"input"
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    tape=stable_source(root)
    bn=binance_source(root)
    inp,eligible=arms(when-H1,10*np.round(base-p_all,12),dict(zip(ts+H1,p)),bn,tape)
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
    wins={k:sum(f["scores"]["quotetriad"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    changes=(pp["quotetriad"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(changes[y].mean()+changes[~y].mean()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,upstream_content_sha256=orig_hash,external_manifest_sha256=PIN,external_manifest_commit=PIN_COMMIT,btc_manifest_sha256=BTC_PIN,n_native_valid=len(tape),n_btc_binance=len(bn),folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
