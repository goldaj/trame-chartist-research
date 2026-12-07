"""FXBRIDGE: lagged dollar-euro conversion of paired native BTC closes."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_d1.anchormark_d1 import record
PROTOCOL="d05310e8671a7849c22f18a023666f0e604ddb1d"
CONTROLS=("additive","raw","fx_only")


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


import csv
from research.s3r_d1.euroview import native
from research.s3r_d1.compass_d1 import daily
from research.s3r_exotic.perpdistance_h1_230 import exact
FX_PIN="627a175c9b4466e0976300cd289a51320f476c0d2445931315cb21046d7455a2"
EUR_PIN="bf17c6ce78f9aabb10f6791868405247418a9f1d2784ea1aac3b0bce2ccffc5c"


def arms(o,m,t,f,usd,eur):
    u,e=[exact(x,t+DAY) for x in (usd,eur)]
    valid=np.isfinite(u)&np.isfinite(e)&(u>0.)&(e>0.)
    t,u,e,f=t[valid],u[valid],e[valid],f[valid]
    j=np.searchsorted(t+10*DAY,o,side="right")-1
    k=np.maximum(j,5)[:,None]-np.arange(6)
    ok=(j>=5)&(o-(t[k[:,0]]+10*DAY)<=5*DAY)
    rate=np.log(f[k])
    nominal=np.log(e[k]/u[k])
    def glyph(v):
        d=np.round(v[:,0,None]-v[:,1:],12)
        z=np.clip(100*np.median(d,axis=1),-2.,2.)
        return np.c_[z,np.clip(100*d[:,0],-2.,2.),np.sign(d).mean(1),z*m]
    out={"fxbridge":glyph(nominal+rate),"raw":glyph(nominal),"fx_only":glyph(rate)}
    return {k:np.where(ok[:,None],v,np.nan) for k,v in out.items()},ok


def check_arms():
    t=np.arange(80)*DAY
    f=1.+np.arange(80)*.002
    u=3.+np.arange(80)*.2
    a,b=dict(zip(t+DAY,u)),dict(zip(t+DAY,u/f))
    o=np.array([45*DAY-1,45*DAY])
    z,ok=arms(o,np.ones(2),t,f,a,b)
    assert ok.all() and z["raw"][0,0]!=z["raw"][1,0]
    np.testing.assert_array_equal(z["fxbridge"],0.)
    f[36:]*=30.
    a[37*DAY]*=20.
    q,v=arms(o,np.ones(2),t,f,{k:x*100 for k,x in a.items()},b)
    assert v.all()
    for k in q:
        np.testing.assert_array_equal(z[k],q[k])
    assert not arms(o[:1]+10*DAY,np.ones(1),t[:35],f[:35],a,b)[1].any()


def source(root,folder):
    raw=(root/"fxb_sources/DEXUSEU-20150101-20211224.csv").read_bytes()
    assert len(raw)==32341 and sha256(raw).hexdigest()==FX_PIN
    data=csv.DictReader(raw.decode("ascii").splitlines())
    assert data.fieldnames==["observation_date","DEXUSEU"]
    pairs=[]
    for row in data:
        day=row["observation_date"]
        assert "2015-01-01"<=day<="2021-12-24"
        q=row["DEXUSEU"]
        if q not in ("","."):
            v=float(q)
            assert np.isfinite(v) and v>0
            pairs.append((int(np.datetime64(day,"s").astype(int)),v))
    tb=np.array([t for t,v in pairs],dtype=np.int64)
    fx=np.array([v for t,v in pairs])
    assert (np.diff(tb)>0).all()
    pin=root/"daily73/metrics.json"
    assert sha256(pin.read_bytes()).hexdigest()==EUR_PIN
    meta=json.loads(pin.read_text())["sources"]
    eur={}
    for y in range(2016,2022):
        info,v=native(root/"euroview_sources",y,False)
        assert info==meta[str(y)] and not eur.keys()&v.keys()
        eur.update(v)
    ts,p,_=read("H1",folder)
    t,path=daily(ts,p)
    return tb,fx,dict(zip(t,path[:,-1])),eur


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
    out["paired_month"]={k:dict(delta=score["fxbridge"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["fxbridge"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["fxbridge"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    dates,fx,usd,eur=source(root,folder)
    inp,eligible=arms(when-DAY,10*np.round(base-p_all,12),dates,fx,usd,eur)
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
    wins={k:sum(f["scores"]["fxbridge"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["fxbridge"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,fx_sha256=FX_PIN,euroview_manifest_sha256=EUR_PIN,n_fx_sessions=len(dates),numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
