"""TRICOLOUR: slow votes of BTC spot in USD, EUR and USDT for H1."""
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
from research.s3r_exotic.reckon import record
from research.s3r_exotic.binance_full import time_month,MONTHS,load_month
from research.s3r_d1.euroview import native

PROTOCOL="a4b9bd8ef6ae3b9da9de6d9da0f70ecca8c2583e"
CONTROLS=("additive","self_lag","pair_yesterday")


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


def arms(origins,usd,eur,tether):
    def f(a,b,c):
        rows=[]
        for w in (1,5):
            s=np.sign(np.array([a[0]-a[w],b[0]-b[w],c[0]-c[w]]))
            rows.extend([np.median(s),s[0]*np.std(s)])
        return np.array(rows)
    out={}
    for t in np.unique(origins):
        k=[t-i*DAY for i in range(7)]
        if not all(j in usd and j in eur and j in tether for j in k):
            out[t]=np.full((3,4),np.nan)
            continue
        a=np.array([usd[j] for j in k]); b=np.array([eur[j] for j in k]); c=np.array([tether[j] for j in k])
        out[t]=np.stack((f(a,b,c),f(a,a[1:],c),f(a[1:],b[1:],c[1:])))
    z=np.stack([out[t] for t in origins])
    return {k:z[:,i] for i,k in enumerate(("tricolour","self_lag","pair_yesterday"))},np.isfinite(z).all(axis=(1,2))


def check_arms():
    t=200*DAY
    a={t-j*DAY:float(300+j*(-1)**j) for j in range(7)}
    b={k:v*2 for k,v in a.items()}
    c={k:v*3 for k,v in a.items()}
    f,use=arms([t],a,b,c)
    assert use[0]
    np.testing.assert_array_equal(f["tricolour"][:,[1,3]],0.)
    a[t+DAY]=1e20;b[t+DAY]=1e12
    b={k:v*3 for k,v in b.items()}
    g,use=arms([t],a,b,c)
    for k in f:
        np.testing.assert_allclose(f[k],g[k],atol=1e-12)
    del b[t-6*DAY]
    assert not arms([t],a,b,c)[1].any()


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
    out["paired_month"]={k:dict(delta=score["tricolour"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["tricolour"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["tricolour"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,private,hour,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    dt,px=daily(ts,p)
    bs=dict(zip(dt,px[:,-1]))
    bn={}
    sources={}
    for yr in range(2016,2022):
        info,z=native(private,yr,False)
        assert not bn.keys() & z.keys()
        bn.update(z)
        sources[str(yr)]=info
    hu={}; hashes={}
    for mes in MONTHS:
        meta,vals=load_month(hour,mes,False)
        assert not hu.keys()&vals.keys()
        hu.update(vals)
        hashes[mes]=meta["sha256"]
    usdt={j:hu[j] for j in hu if j%DAY==0 and all(j-h*H1 in hu for h in range(24))}
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    closed=(when-2*H1)//DAY*DAY
    inp,eligible=arms(closed,bs,bn,usdt)
    k=np.unique(closed[eligible])
    j=np.array([[np.sign(m[t]-m[t-DAY]) for m in (bs,bn,usdt)] for t in k])
    diagnostic=dict(n_days=len(k),all_agree=int(np.all(j==j[:,:1],axis=1).sum()))
    adjust=np.zeros(len(when),dtype=bool)
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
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
    wins={k:sum(f["scores"]["tricolour"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,sources=sources,binance_hour_hashes=hashes,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,quote_sign_agreement=diagnostic,adjustable=focused,n_eligible=int(eligible.sum()),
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
    p.add_argument("--hours",type=Path,default=Path("crossvenue02"))
    cli=p.parse_args()
    run(cli.data,cli.out,cli.private,cli.hours,cli.root)
