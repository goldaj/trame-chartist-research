"""BRIDGEFX: match implied BTC FX with ECB daily fixing."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,DAY,END
from research.s3r_d1.quarter import check as check_base

from research.s3r_d1 import twin as base_twin

import csv
from io import StringIO
from research.s3r_exotic.reckon import record
from research.s3r_d1.euroview import native
PROTOCOL="a708c96e1c537bbd3d5c9361b2f1504693d03a93"
CONTROLS=("additive","implicit","ecb")
URL=("https://data-api.ecb.europa.eu/service/data/EXR/D.USD.EUR.SP00.A?"
     "startPeriod=2016-01-01&endPeriod=2021-12-31&format=csvdata")


def parse(raw):
    assert len(raw)<=1_048_576
    rows={}
    for row in csv.DictReader(StringIO(raw.decode("utf-8-sig"))):
        s=row["TIME_PERIOD"]
        assert "2016-01-01"<=s<="2021-12-31"
        d=int(np.datetime64(s,"s").astype(int))
        assert d not in rows
        assert all(row.get(k,v)==v for k,v in {"FREQ":"D","CURRENCY":"USD","CURRENCY_DENOM":"EUR","EXR_TYPE":"SP00","EXR_SUFFIX":"A"}.items())
        x=float(row["OBS_VALUE"])
        assert np.isfinite(x) and x>0.
        rows[d]=x
    assert 1300<=len(rows)<=1568
    return rows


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


def glyph(p):
    p=100*p
    return np.clip(np.c_[p[:,0],p[:,0]-p[:,1],p[:,0]-p[:,-1],
                          p[:,0]-np.median(p[:,1:],axis=1)],-2.,2.)


def arms(t,fx,usd,eur):
    d=np.array(sorted(fx))
    ix=np.searchsorted(d+2*DAY,t,side="right")-1
    k=d[np.maximum(5,ix)[:,None]-np.arange(6)]
    m=np.array([np.log(fx[v]) for v in d])[np.maximum(5,ix)[:,None]-np.arange(6)]
    u=np.array([[usd.get(x+DAY,np.nan) for x in row] for row in k])
    e=np.array([[eur.get(x+DAY,np.nan) for x in row] for row in k])
    w=np.log(u/e)
    available=(ix>=5)&(t//DAY*DAY-k[:,0]<=6*DAY)&np.isfinite(w).all(1)
    return {s:np.where(available[:,None],glyph(x),np.nan)
            for s,x in (("bridgefx",w-m),("implicit",w),("ecb",m))},available


def check_arms():
    d=np.arange(20)*DAY
    f={x:1.02 for x in d}
    u={x+DAY:101. for x in d}
    e={x+DAY:100. for x in d}
    t=np.array([10*DAY,10*DAY-1])
    a,m=arms(t,f,u,e)
    assert m.all()
    assert a["bridgefx"][0,0]<0.
    f[8*DAY]=1.005
    b,_=arms(t,f,u,e)
    assert b["bridgefx"][0,0]>0.
    np.testing.assert_array_equal(a["bridgefx"][1],b["bridgefx"][1])
    np.testing.assert_array_equal(a["implicit"],b["implicit"])
    e[10*DAY]=500.
    c,_=arms(t,f,u,e)
    np.testing.assert_array_equal(b["bridgefx"],c["bridgefx"])
    del e[9*DAY]
    assert not arms(t[:1],f,u,e)[1].any()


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
    out["paired_month"]={k:dict(delta=score["bridgefx"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["bridgefx"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["bridgefx"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,private,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    dd,px=daily(ts,p)
    usd=dict(zip(dd,px[:,-1]))
    eur={}; hashes={}
    for y in range(2016,2022):
        v,z=native(Path("euroview_sources"),y,False)
        eur.update(z);hashes[str(y)]=v
    raw=(private/"usdeur_ecb_2016_2021.csv").read_bytes()
    fx=parse(raw)
    hashes["ecb"]={"sha256":sha256(raw).hexdigest(),"bytes":len(raw),"count":len(fx),"url":URL}
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    inp,eligible=arms(when-H1,fx,usd,eur)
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
    years=when.astype("datetime64[s]").astype("datetime64[Y]")
    wins={k:sum(ba(confusion(y[years==v],pp["bridgefx"][years==v],p0[years==v]).sum(0))
                >ba(confusion(y[years==v],pp[k][years==v],p0[years==v]).sum(0))
                for v in np.unique(years)) for k in CONTROLS}
    joined["years_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["bridgefx"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,sources=hashes,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(pooled=joined,adjustable=focused,n_eligible=int(eligible.sum())),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path)
    p.add_argument("--private",type=Path,default=Path("fx_sources"))
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--fixture",action="store_true")
    cli=p.parse_args()
    if cli.fixture:
        check();check_arms();print("fixtures OK")
    else:
        run(cli.data,cli.out,cli.private,cli.root)
