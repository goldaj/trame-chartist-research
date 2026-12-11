"""Anchored held-out threshold calibration for TWIN, no forced inversions."""
import json,sys,numpy as np, sklearn
from hashlib import sha256
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from research.s3r_d1.twin import read,files,SOURCE,ridge,daily,cohort,encode,DAY,END,price_metrics
from research.s3r_d1.anchormark_d1 import record
from research.token_grammar.wickchoir import summary
YEAR=lambda q:int(np.datetime64(str(q),"s").astype(int))
def run(out):
    root=Path(".");f=root/"input"
    assert sha256(files(f,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,price,vol=read("H1",f);t,paths=daily(ts,price);vt,volume=daily(ts,vol)
    assert np.array_equal(t,vt)
    ix=cohort(t);when=t[ix+1]
    assert (when-t[ix]==DAY).all() and when.max()<END
    y=paths[ix+1,-1]>paths[ix,-1]
    inp=encode(t,paths,ix,volume);names=["additive","price","volume","twin","delayed","lean"]
    pred={k:np.full(len(y),np.nan) for k in names};p0=pred["additive"].copy()
    folds={}
    for year in range(2013,2022):
        a,b=YEAR(year),YEAR(year+1)
        train=when<a-20*DAY;score=(when>=a)&(when<b)
        assert train.any() and when[train].max()+20*DAY<when[score].min() and (when[train].max()<t[ix[score]].min())
        p0[score]=y[train].mean()
        for k in names:pred[k][score]=ridge(inp[k][train],inp[k][score],y[train])
        folds[year]=dict(count=int(score.sum()),last_training_label=int(when[train].max()))
    frozen,proof=record(root,38);mon=when>=YEAR(2017)
    for k,j in (("t",when),("y",y),("prior",p0),("additive",pred["additive"])):
        assert np.array_equal(frozen[k],j[mon]), k
    b=pred["additive"];bp=b>p0
    amp,_=price_metrics(paths,np.arange(1,len(paths)));amp=np.r_[np.nan,amp]
    ref_idx=np.maximum(0,ix[:,None]-np.arange(1,61));old=amp[ref_idx]
    volrank=(amp[ix,None]>old).mean(1);validvol=np.isfinite(old).all(1)&np.isfinite(amp[ix])
    diffvotes=np.stack([(pred[k]>p0)!=bp for k in names[1:]],axis=1).mean(1)
    m=np.c_[abs(b-p0),bp.astype(float)]
    m_context=np.c_[volrank,diffvotes,abs(pred["price"]-pred["volume"])]
    oldix=np.maximum(0,np.searchsorted(when,when-7*DAY))
    lag_ok=(when[oldix]==when-7*DAY)&np.isfinite(b[oldix])&validvol[oldix]
    ok=validvol&lag_ok&np.isfinite(b)
    train=(when>=YEAR(2013))&(when<YEAR(2015)-20*DAY)&ok
    tests={year:(when>=YEAR(year))&(when<YEAR(year+1)-20*DAY)&ok for year in (2015,2016)}
    ev=mon&ok;evok=ev[mon]; assert train.sum()>600 and min(v.sum() for v in tests.values())>330
    assert max(when[train])<min(when[tests[2015]])-20*DAY
    # Weighted class posterior is mapped back to the original direction threshold.
    mar=b-p0
    fields={"lag7":np.c_[mar,diffvotes[oldix],mar*(diffvotes[oldix]-.5)],"dynamic":np.c_[mar,diffvotes,mar*(diffvotes-.5)]}
    pp={"base":b[mon].copy()};gates={}
    for name,x in fields.items():
        a=x[train]; mu=a.mean(0);sd=np.maximum(a.std(0),.001)
        weight=np.where(y[train],.5/y[train].sum(),.5/(~y[train]).sum())*int(train.sum())
        learner=LogisticRegression(C=.25,solver="lbfgs",max_iter=200,random_state=20261211)
        learner.fit((a-mu)/sd,y[train],sample_weight=weight)
        results={}
        for year,val in tests.items():
            prob=learner.predict_proba((x[val]-mu)/sd)[:,1];by=bp[val];v_y=y[val]
            call=prob>.5;delta=(call==v_y).astype(int)-(by==v_y).astype(int)
            months=when[val].astype("datetime64[s]").astype("datetime64[M]")
            rng=np.random.default_rng(20261211); um=np.unique(months)
            indices=rng.integers(len(um),size=(2000,len(um)))
            counts=np.array([[(v_y[q]).sum(),(~v_y[q]).sum(),delta[q&v_y].sum(),delta[q&~v_y].sum()] for q in (months==a for a in um)])
            test=counts[indices].sum(1);total=counts.sum(0)
            gain=lambda a:.5*(a[...,2]/a[...,0]+a[...,3]/a[...,1])
            point=float(gain(total));lower=float(np.quantile(gain(test),.05))
            allowed=int((call!=by).sum())>=30 and point>0 and lower>0
            results[year]=dict(actions=int((call!=by).sum()),gain=point,lower=lower,allowed=bool(allowed),intercept=float(learner.intercept_[0]))
        gates[name]=results
        allowed=all(z["allowed"] for z in results.values())
        rb=learner.predict_proba((x[ev]-mu)/sd)[:,1]
        q=p0[ev];prob=rb*q/(rb*q+(1-rb)*(1-q))
        assert np.array_equal(prob>q,rb>.5)
        plain=b[mon].copy();plain[evok]=prob
        pp[name+"_ungated"]=plain
        pp[name+"_gated"]=plain if allowed else b[mon].copy()
    pp["cross"]=pp.pop("dynamic_gated")
    j=dict(protocol="D1-1233-disagreement-gate",n_train=int(train.sum()),n_gate={k:int(v.sum()) for k,v in tests.items()},gates=gates,
        reference_sha256=proof,source_sha256=SOURCE,pooled=summary(when[mon],y[mon],p0[mon],pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(j,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=when[mon],y=y[mon],prior=p0[mon],**pp)
if __name__=="__main__":run(Path(sys.argv[1]))

