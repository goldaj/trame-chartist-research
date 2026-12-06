"""ETHLEAD: directly quoted ETH/BTC in strictly prior daily context."""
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

PROTOCOL="bebcb141153a686aed7044d56b7e03cf37fdec99"
CONTROLS=("additive","self_lag","pair_yesterday")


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


def native(cache,year,fetch):
    path=cache/f"ethbtc-ohlc-{year}.json"
    start=time_month(f"{year}-01")
    stop=time_month(f"{year+1}-01")
    days=(stop-start)//DAY
    uri="https://www.bitstamp.net/api/v2/ohlc/ethbtc/?"+urlencode(
        dict(step=DAY,limit=days,end=stop-1,exclude_current_candle="true"))
    if fetch and not path.exists():
        with urlopen(Request(uri,headers={"User-Agent":"TRAME-historical-research/1"}),timeout=15) as fd:
            assert fd.status==200 and fd.geturl()==uri
            blob=fd.read(166_667)
    else:
        blob=path.read_bytes()
    assert len(blob)<=166_666
    met=json.loads(blob)["data"]
    assert met.get("market",met.get("pair"))=="ETH/BTC"
    rows=met["ohlc"]
    assert len(rows)<=366
    close={}; seen=set(); invalid=0
    for v in rows:
        t=int(v["timestamp"])
        assert t<time_month("2022-01")  # do not convert price cells from outside research range
        if not start<=t<stop or t%DAY or t in seen:
            if t in seen:
                close.pop(t+DAY,None)
            invalid+=1
            continue
        seen.add(t)
        o,h,l,c,n=[float(v[k]) for k in ("open","high","low","close","volume")]
        if not (np.isfinite([o,h,l,c,n]).all() and 0<l<=min(o,c)<=max(o,c)<=h and n>0):
            invalid+=1
            continue
        close[t+DAY]=c
    if fetch and not path.exists():
        path.write_bytes(blob)
    return dict(sha256=sha256(blob).hexdigest(),bytes=len(blob),valid=len(close),invalid=invalid,
                query=uri),close


def arms(origins,usd,eur):
    def f(y):
        m=[1,5,20]
        d=1e2*np.log(y[0]/y[m])
        return np.r_[np.clip(d,-4.,4.),.5*np.sign(y[0]-y[1:]).mean()]
    xs=[]
    for t in origins:
        k=[t-i*DAY for i in range(1,23)]
        if not all(j in usd and j in eur for j in k):
            xs.append(np.full((3,4),np.nan))
            continue
        a=np.array([usd[j] for j in k]); b=np.array([eur[j] for j in k])
        xs.append(np.stack((f(b[:21]),f(a[:21]),f(b[1:]))))
    z=np.stack(xs)
    return {k:z[:,i] for i,k in enumerate(("ethlead","self_lag","pair_yesterday"))},np.isfinite(z).all(axis=(1,2))


def check_arms():
    t=200*DAY
    a={t-j*DAY:float(300+j*(-1)**j) for j in range(1,23)}
    b={k:v*2 for k,v in a.items()}
    f,use=arms([t],a,b)
    assert use[0]
    np.testing.assert_allclose(f["ethlead"],f["self_lag"],atol=1e-12)
    a[t]=1e20;b[t+DAY]=1e12
    b={k:v*3 for k,v in b.items()}
    g,use=arms([t],a,b)
    for k in f:
        np.testing.assert_allclose(f[k],g[k],atol=1e-12)
    del b[t-22*DAY]
    assert not arms([t],a,b)[1].any()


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
    out["paired_month"]={k:dict(delta=score["ethlead"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["ethlead"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["ethlead"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,private,root,fetch):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    dt,px=daily(ts,p)
    bs=dict(zip(dt,px[:,-1]))
    bn={}
    sources={}
    private.mkdir(parents=True,exist_ok=True,mode=0o700)
    for yr in range(2016,2022):
        info,z=native(private,yr,fetch)
        assert not bn.keys() & z.keys()
        bn.update(z)
        sources[str(yr)]=info
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    j=np.array([v in bn and v-DAY in bn for v in when],dtype=bool)
    sign=np.array([bn[v]>bn[v-DAY] for v in when[j]],dtype=bool)
    diagnostic=dict(n=int(j.sum()),agree=int((sign==full_y[j]).sum()))
    inp,eligible=arms(when-DAY,bs,bn)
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
    year=when.astype("datetime64[s]").astype("datetime64[Y]")
    wins={k:0 for k in CONTROLS}
    for v in np.unique(year):
        sel=year==v
        p=ba(confusion(y[sel],pp["ethlead"][sel],p0[sel]).sum(0))
        for k in CONTROLS:
            wins[k]+=bool(p>ba(confusion(y[sel],pp[k][sel],p0[sel]).sum(0)))
    joined["flips"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,sources=sources,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,quote_sign_agreement=diagnostic,adjustable=focused,n_eligible=int(eligible.sum()),
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),sources=sources,quote_sign_agreement=diagnostic),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--fetch",action="store_true")
    cli=p.parse_args()
    run(cli.data,cli.out,cli.private,cli.root,cli.fetch)
