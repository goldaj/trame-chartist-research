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

PROTOCOL="120dd8277c20647728cc58b9a7c7cc29b9a7416a"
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


SOURCE_QUERY="https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?assets=btc&metrics=BlkCnt%2CTxCnt%2CFeeTotNtv&frequency=1d&start_time=2015-01-01&end_time=2021-12-29&page_size=10000"

def native(cache,fetch):
    path=cache/"btc_daily_2015_2021.json"
    if fetch and not path.exists():
        with urlopen(Request(SOURCE_QUERY,headers={"User-Agent":"TRAME-historical-research/1"}),timeout=15) as fd:
            assert fd.status==200 and fd.geturl()==SOURCE_QUERY
            blob=fd.read(1048577)
    else:
        blob=path.read_bytes()
    assert len(blob)<=1048576
    met=json.loads(blob)
    assert not met.get("next_page_url")
    net={}
    for v in met["data"]:
        assert v["asset"]=="btc"
        s=v["time"]
        assert "2015-01-01"<=s[:10]<="2021-12-29" and s.endswith("Z")
        t=int(np.datetime64(s[:10],"s").astype(int))
        assert s[10:19]=="T00:00:00" and t+DAY not in net
        vals=[float(v[k]) for k in ("BlkCnt","TxCnt","FeeTotNtv")]
        assert np.isfinite(vals).all() and min(vals)>=0
        if vals[0]>0 and vals[1]>0:
            b,c,f=vals
            net[t+DAY]=np.array([b,c/b,f/c])
    end=int(np.datetime64("2021-12-29","s").astype(int))+DAY
    start=int(np.datetime64("2015-01-01","s").astype(int))+DAY
    if fetch and not path.exists():
        path.write_bytes(blob)
    return dict(sha256=sha256(blob).hexdigest(),bytes=len(blob),valid=len(net),rows=len(met["data"]),
                expected=(end-start)//DAY+1,query=SOURCE_QUERY),net


def market(ts,p,v):
    dt,path=daily(ts,p)
    vt,volume=daily(ts,v)
    np.testing.assert_array_equal(dt,vt)
    z={}
    for i in np.flatnonzero(np.diff(dt)==DAY)+1:
        move=1e4*np.diff(np.log(np.r_[path[i-1,-1],path[i]]))
        z[dt[i]]=np.array([volume[i].sum(),np.abs(move).sum(),abs(move.sum())])
    return z


def signature(t,m):
    k=[t-i*DAY for i in range(29)]
    if not all(j in m for j in k):
        return None
    r=np.array([m[j] for j in k])
    med=np.median(r[1:],axis=0)
    if not np.all(med>0):
        return None
    ratio=r[0]/med
    q=np.log(np.clip(ratio,np.exp(-2.),np.exp(2.)))
    return np.r_[q,np.clip(q[0]*q[2],-2.,2.)]


def arms(origins,net,ohlc):
    rows=[]
    for t in origins:
        a,b,c=signature(t-3*DAY,net),signature(t-10*DAY,net),signature(t-3*DAY,ohlc)
        rows.append(np.stack([a,b,c]) if all(x is not None for x in (a,b,c)) else np.full((3,4),np.nan))
    z=np.stack(rows)
    return {k:z[:,i] for i,k in enumerate(("blockclock","delayed","market"))},np.isfinite(z).all(axis=(1,2))


def check_arms():
    t=200*DAY
    a={t-j*DAY:np.array([10.+j%3,15.,3.+j%5]) for j in range(40)}
    g,ok=arms([t],a,a)
    assert ok[0]
    b={k:v*np.array([3.,10.,100.]) for k,v in a.items()}
    for j in range(4):
        b[t+(1-j)*DAY]=np.full(3,99.)
    q,_=arms([t],b,b)
    for k in g:
        np.testing.assert_allclose(q[k],g[k],atol=1e-12)
    del b[t-10*DAY]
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
    out["paired_month"]={k:dict(delta=score["blockclock"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["blockclock"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["blockclock"]-boot[k],.05/3)))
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
    wins={k:sum(f["scores"]["blockclock"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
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
