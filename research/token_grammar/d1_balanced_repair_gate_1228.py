"""Weight directional classes and admit each correction direction only on pre-2017 evaluation."""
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
    train=(when>=YEAR(2013))&(when<YEAR(2016)-20*DAY)&ok
    val=(when>=YEAR(2016))&(when<YEAR(2017)-20*DAY)&ok
    eval_=mon&ok;evok=ok[mon];targets=(bp!=y)
    x=np.c_[m,m_context];a=x[train]; mu=a.mean(0);sd=np.maximum(a.std(0),.001)
    weight=np.where(y[train],.5/y[train].sum(),.5/(~y[train]).sum())*int(train.sum())
    learner=LogisticRegression(C=.25,solver="lbfgs",max_iter=200,random_state=20261211)
    learner.fit((a-mu)/sd,targets[train],sample_weight=weight)
    def risk(x):return learner.predict_proba((x-mu)/sd)[:,1]
    action=risk(x[val])>.56
    v_y=y[val];v_base=bp[val]; months=when[val].astype("datetime64[s]").astype("datetime64[M]")
    rng=np.random.default_rng(20261211); um=np.unique(months)
    indices=rng.integers(len(um),size=(2000,len(um)))
    gate={};enabled={}
    for side in (False,True):
        take=action&(v_base==side)
        actual=np.where(take,~v_base,v_base)
        z=(actual==v_y).astype(int)-(v_base==v_y).astype(int)
        counts=np.array([[(v_y[q]).sum(),(~v_y[q]).sum(),z[q&v_y].sum(),z[q&~v_y].sum()] for q in (months==a for a in um)])
        test=counts[indices].sum(1);total=counts.sum(0)
        delta=lambda a:.5*(a[...,2]/a[...,0]+a[...,3]/a[...,1])
        point=float(delta(total));lower=float(np.quantile(delta(test),.05))
        allowed=int(take.sum())>=30 and point>0 and lower>0
        enabled[side]=allowed;gate[str(side)]=dict(actions=int(take.sum()),gain=point,lower=lower,allowed=bool(allowed),
          fixes=int((z==1).sum()),breaks=int((z==-1).sum()))
    assert np.max(when[train])<np.min(when[val])-20*DAY and np.max(when[val])<np.min(when[mon])-20*DAY
    pp={"base":b[mon].copy()}
    z=risk(x[eval_])>.56
    for name,q in (("cross",z&np.where(bp[eval_],enabled[True],enabled[False])),("ungated",z)):
        r=b[eval_].copy(); size=np.maximum(np.abs(r-p0[eval_]),1e-8)
        r[q]=(p0[eval_]+np.where(bp[eval_],-size,size))[q]
        pr=b[mon].copy();pr[evok]=np.clip(r,0,1);pp[name]=pr
    j=dict(protocol="D1-1228-balanced-repair-gate",gate_2016=gate,n_valid=int(val.sum()),source_sha256=SOURCE,reference_sha256=proof,folds=folds,sklearn=sklearn.__version__,
      n_train=int(train.sum()),matched_n=int(eval_.sum()),pooled=summary(when[mon],y[mon],p0[mon],pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(j,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=when[mon],y=y[mon],prior=p0[mon],valid=evok,**pp)
if __name__=="__main__":run(Path(sys.argv[1]))
