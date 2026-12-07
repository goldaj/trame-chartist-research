"""BLOCKCLOCK: lagged ratios of on-chain throughput and fees for D1."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,cohort,encode as original,DAY,END
from research.s3r_d1.quarter import check as check_base

from research.s3r_d1 import twin as base_twin

from research.s3r_d1.basis import arrays,check as check_basis
from research.s3r_d1.anchormark_d1 import record
from research.s3r_exotic.binance_full import time_month
from urllib.request import Request,urlopen
from urllib.parse import urlencode

PROTOCOL="d32e368b7ba736544502ba048e7874e6ebccf3c4"
CONTROLS=("additive","level","delayed")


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
    check_basis()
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


SOURCE_QUERY="https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?assets=btc&metrics=BlkCnt%2CTxCnt%2CFeeTotNtv&frequency=1d&start_time=2015-01-01&end_time=2021-12-29&page_size=10000"

import xml.etree.ElementTree as ET

YEARS=range(2016,2022)
API="https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml"


def source(cache,year):
    raw=(cache/f"yield-{year}.xml").read_bytes()
    assert len(raw)<2_000_000 and b"<!DOCTYPE" not in raw
    root=ET.fromstring(raw)
    cols={}
    for props in root.findall(".//{*}properties"):
        row={x.tag.rsplit("}",1)[-1]:x.text for x in props}
        d=row["NEW_DATE"][:10]
        assert d.startswith(f"{year}-")
        t=int(np.datetime64(d,"s").astype(int))
        assert t not in cols
        cols[t]=[float(row[k]) if row.get(k) else np.nan for k in ("BC_2YEAR","BC_5YEAR","BC_10YEAR")]
    assert 220<=len(cols)<=261
    return dict(sha256=sha256(raw).hexdigest(),bytes=len(raw),count=len(cols),
                query=API+"?data=daily_treasury_yield_curve&field_tdr_date_value="+str(year)),cols


def arms(origins,dates,values):
    idx=np.searchsorted(dates+3*DAY,origins,side="right")-1
    window=np.maximum(idx,10)[:,None]-np.arange(11)
    r=values[window]
    valid=(idx>=10)&(origins-dates[np.maximum(idx,0)]<=8*DAY)&np.isfinite(r).all((1,2))
    def glyph(a):
        return np.c_[np.clip(a[:,0]-a[:,1],-1.,1.),np.sign(a[:,:1]-a[:,1:6]).mean(1)]
    a,b,c=np.moveaxis(r,2,0)
    slope=np.round(c-a,3)
    angle=np.round(c+a-2*b,3)
    out={"treasury":np.c_[glyph(slope),glyph(angle)],
         "level":np.c_[glyph(a),glyph(c)],
         "delayed":np.c_[glyph(slope[:,5:]),glyph(angle[:,5:])]}
    return {k:np.where(valid[:,None],v,np.nan) for k,v in out.items()},valid


def check_arms():
    d=np.arange(40)*DAY
    v=np.tile([1.,2.,3.],(40,1))
    v[25:]+=1.
    t=np.array([28*DAY,28*DAY-1])
    a,ok=arms(t,d,v)
    assert np.all(ok)
    np.testing.assert_array_equal(a["treasury"],0.)
    assert a["level"][0,0]!=a["level"][1,0]
    v[25,2]+=1.
    b,_=arms(t,d,v)
    assert b["treasury"][0,0]>.0
    np.testing.assert_array_equal(b["treasury"][1],a["treasury"][1])
    v[26:]*=30.
    c,_=arms(t,d,v)
    for k in b:
        np.testing.assert_array_equal(b[k],c[k])
    v[23,0]=np.nan
    assert not arms(t,d,v)[1].any()
    assert not arms(np.array([50*DAY]),d,v)[1].any()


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
    out["paired_month"]={k:dict(delta=score["treasury"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["treasury"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["treasury"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,private,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    sources={}; data={}
    pins=json.loads(Path("research/s3r_d1/treasury_pins.json").read_text())
    for y in YEARS:
        s,a=source(private,y)
        assert s["sha256"]==pins[str(y)] and not data.keys()&a.keys()
        data.update(a);sources[str(y)]=s
    dates=np.array(sorted(data))
    values=np.array([data[d] for d in dates])
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    inp,eligible=arms(when-DAY,dates,values)
    adjust=np.zeros(len(when),dtype=bool)
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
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
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":float(prior[0]),"matched_training_n":n,"matched_test_n":int((score&eligible).sum()),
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
    wins={k:sum(f["scores"]["treasury"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    c=(pp["treasury"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(c[y].mean()+c[~y].mean()))
    joined["n_changed"]=int(c.sum())
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,sources=sources,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),sources=sources),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.data,cli.out,cli.private,cli.root)
