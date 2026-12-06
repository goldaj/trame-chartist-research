"""FUNDING: D1 spot forecasting with settled BTC perpetual financing rates."""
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
from research.s3r_exotic.binance_full import time_month,next_month
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from zipfile import ZipFile
from io import BytesIO
import csv
from concurrent.futures import ThreadPoolExecutor

PROTOCOL="9b7f10f0df7c9b9ad94c8e9338a68a60cee9fab3"
CONTROLS=("additive","market","delayed")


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


ARCHIVE="https://data.binance.vision/data/futures/um/monthly/fundingRate/BTCUSDT/"
MONTHS=[f"{y}-{m:02d}" for y in range(2019,2022) for m in range(1,13) if y>2019 or m>=10]


def fetch_bytes(url,lim):
    with urlopen(Request(url,headers={"User-Agent":"TRAME-historical-research/1"}),timeout=12) as r:
        assert r.status==200 and r.geturl()==url
        raw=r.read(lim+1)
        assert len(raw)<=lim
        return raw


def month_source(cache,mo,fetch):
    base=f"BTCUSDT-fundingRate-{mo}.zip"
    p=cache/base
    sh=cache/(base+".CHECKSUM")
    gone=cache/(base+".404")
    if gone.exists():
        return dict(status=404,bytes=0,url=ARCHIVE+base),{}
    if fetch and not (p.exists() and sh.exists()):
        try:
            raw=fetch_bytes(ARCHIVE+base,17000)
        except HTTPError as e:
            if e.code!=404:
                raise
            gone.write_text("404")
            return dict(status=404,bytes=0,url=ARCHIVE+base),{}
        tag=fetch_bytes(ARCHIVE+sh.name,1000)
    else:
        raw,tag=p.read_bytes(),sh.read_bytes()
    sig,name=tag.decode("ascii").split()
    assert name.lstrip("*")==base and sha256(raw).hexdigest()==sig
    start,stop=time_month(mo),time_month(next_month(mo))
    vals={};seen=set();invalid=0
    with ZipFile(BytesIO(raw)) as z:
        stem=base.removesuffix(".zip")+".csv"
        assert z.namelist()==[stem] and z.getinfo(stem).file_size<100000
        r=csv.DictReader(z.read(stem).decode("ascii").splitlines())
        assert r.fieldnames==["calc_time","funding_interval_hours","last_funding_rate"]
        for a in r:
            ct=int(a["calc_time"])
            assert ct<time_month("2022-01")*1000
            hour=ct//(H1*1000)
            stamp=hour*H1
            if stamp in seen:
                vals.pop(stamp,None);invalid+=1;continue
            if not (start<=stamp<stop and hour%8==0 and 0<=ct-stamp*1000<=60000 and int(a["funding_interval_hours"])==8):
                invalid+=1;continue
            seen.add(stamp)
            value=float(a["last_funding_rate"])
            assert np.isfinite(value)
            vals[stamp]=value
    if fetch and not p.exists():
        p.write_bytes(raw);sh.write_bytes(tag)
    return dict(status=200,n=len(vals),invalid=invalid,bytes=len(raw)+len(tag),sha256=sig,url=ARCHIVE+base),vals


def native(cache,fetch):
    with ThreadPoolExecutor(max_workers=3 if fetch else 1) as pool:
        result=list(pool.map(lambda mo:month_source(cache,mo,fetch),MONTHS))
    src={k:m for k,(m,v) in zip(MONTHS,result)}
    agg={}
    for _,v in result:
        assert not agg.keys()&v.keys()
        agg.update(v)
    assert sum(v["bytes"] for v in src.values())<=1048576
    ready={}
    for t in agg:
        if t%DAY==0 and all(t+i*8*H1 in agg for i in range(3)):
            ready[t+DAY]=float(np.mean([agg[t+i*8*H1] for i in range(3)]))
    return dict(months=src,settlements=len(agg),complete_days=len(ready)),ready


def market(ts,p,v):
    dt,path=daily(ts,p)
    ans={}
    for i in np.flatnonzero(np.diff(dt)==DAY)+1:
        ans[dt[i]]=float(np.log(path[i,-1]/path[i-1,-1]))
    return ans


def signature(x):
    m=x.mean()
    scale=max(1e-4,np.median(np.abs(x)))
    return np.clip(np.array([x[0],x[:5].mean(),m,x[0]-m])/scale,-4.,4.)


def arms(origins,net,ohlc):
    rows=[]
    for t in origins:
        k=[t-i*DAY for i in range(1,28)]
        if not all(j in net and j in ohlc for j in k):
            rows.append(np.full((3,4),np.nan))
            continue
        a=np.array([net[j] for j in k])
        s=np.array([ohlc[j] for j in k])
        rows.append(np.stack([signature(a[:20]),signature(a[7:]),signature(s[:20])]))
    z=np.stack(rows)
    return {k:z[:,i] for i,k in enumerate(("funding","delayed","market"))},np.isfinite(z).all(axis=(1,2))


def check_arms():
    t=200*DAY
    a={t-j*DAY:.01+.001*(j%3) for j in range(40)}
    g,ok=arms([t],a,a)
    assert ok[0]
    b={k:v*10. for k,v in a.items()}
    b[t]=b[t+DAY]=99.
    q,_=arms([t],b,b)
    for k in g:
        np.testing.assert_allclose(q[k],g[k],atol=1e-12)
    del b[t-27*DAY]
    assert not arms([t],b,b)[1].any()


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
    out["paired_month"]={k:dict(delta=score["funding"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["funding"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["funding"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,private,root,fetch):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,v=read("H1",folder)
    bs=market(ts,p,v)
    private.mkdir(parents=True,exist_ok=True,mode=0o700)
    sources,bn=native(private,fetch)
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    inp,eligible=arms(when-DAY,bn,bs)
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
    wins={k:sum(f["scores"]["funding"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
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
    p.add_argument("--fetch",action="store_true")
    cli=p.parse_args()
    run(cli.data,cli.out,cli.private,cli.root,cli.fetch)
