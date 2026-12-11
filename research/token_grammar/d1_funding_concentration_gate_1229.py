"""Weight directional classes and admit each correction direction only on pre-2017 evaluation."""
import json,sys,numpy as np, sklearn
from research.s3r_d1.funding import month_source as btc_source
from research.s3r_exotic.ethfunding_source import month_source as eth_source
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
    books=[];pins={}
    for name,loader in (("BTC",btc_source),("ETH",eth_source)):
        book={}
        for mo in [f"{yr}-{k:02d}" for yr in (2020,2021) for k in range(1,13)]:
            p,j=loader(root/("funding_sources" if name=="BTC" else "ethfunding_sources"),mo,False)
            pins[name+"_"+mo]=p["sha256"]
            book.update(j)
        books.append(book)
    times=t[ix,None]-8*3600*np.array([3,2,1])[None,:]
    assert (times+3600<t[ix,None]).all() and (times<END).all()
    ff=[np.array([[book.get(k,np.nan) for k in row] for row in times]) for book in books]
    clean=np.isfinite(ff[0]).all(1)&np.isfinite(ff[1]).all(1)
    targets=(bp!=y)
    x0=np.c_[m,m_context]
    avg=np.c_[ff[0].mean(1),ff[1].mean(1)]
    shape=np.c_[np.ptp(ff[0],axis=1),np.ptp(ff[1],axis=1),(ff[0]*ff[1]<0).mean(1)]
    mids=int(np.datetime64("2020-07-01","s").astype(int))
    select_mon=when>=YEAR(2021)
    train=(when>=YEAR(2020))&(when<mids-2*DAY)&ok&clean
    val=(when>=mids)&(when<YEAR(2021)-2*DAY)&ok&clean
    ev=select_mon&ok&clean;evok=ev[select_mon]
    assert train.sum()>120 and val.sum()>120 and ev.sum()>300
    pp={"base":b[select_mon].copy()};gates={}
    for kind,x in (("none",x0),("means",np.c_[x0,avg]),("shape",np.c_[x0,avg,shape])):
        a=x[train]; mu=a.mean(0);sd=np.maximum(a.std(0),1e-8)
        weight=np.where(y[train],.5/y[train].sum(),.5/(~y[train]).sum())*int(train.sum())
        learner=LogisticRegression(C=.25,solver="lbfgs",max_iter=200,random_state=20261211)
        learner.fit((a-mu)/sd,targets[train],sample_weight=weight)
        def risk(x):return learner.predict_proba((x-mu)/sd)[:,1]
        z=risk(x[val])>.56
        v_y=y[val];v_base=bp[val]; months=when[val].astype("datetime64[s]").astype("datetime64[M]")
        rng=np.random.default_rng(20261211); um=np.unique(months)
        indices=rng.integers(len(um),size=(2000,len(um)))
        gate={};enabled={}
        for side in (False,True):
            take=z&(v_base==side); actual=np.where(take,~v_base,v_base)
            delta=(actual==v_y).astype(int)-(v_base==v_y).astype(int)
            counts=np.array([[(v_y[q]).sum(),(~v_y[q]).sum(),delta[q&v_y].sum(),delta[q&~v_y].sum()] for q in (months==a for a in um)])
            boot=counts[indices].sum(1);total=counts.sum(0)
            gain=lambda a:.5*(a[...,2]/a[...,0]+a[...,3]/a[...,1])
            point=float(gain(total));lower=float(np.quantile(gain(boot),.05))
            enabled[side]=int(take.sum())>=30 and point>0 and lower>0
            gate[str(side)]=dict(actions=int(take.sum()),gain=point,lower=lower,allowed=bool(enabled[side]),
                fixes=int((delta==1).sum()),breaks=int((delta==-1).sum()))
        raw=risk(x[ev])>.56
        for mark,choose in (("ungated",raw),("gated",raw&np.where(bp[ev],enabled[True],enabled[False]))):
            r=b[ev].copy(); size=np.maximum(np.abs(r-p0[ev]),1e-8)
            r[choose]=(p0[ev]+np.where(bp[ev],-size,size))[choose]
            pr=b[select_mon].copy();pr[evok]=np.clip(r,0,1);pp[kind+"_"+mark]=pr
        gates[kind]=gate
    pp["cross"]=pp.pop("shape_gated")
    j=dict(protocol="D1-1229-funding-concentration-gate",gates_2020=gates,source_sha256=SOURCE,reference_sha256=proof,
        archive_pins=pins,n_train=int(train.sum()),n_gate=int(val.sum()),matched_n=int(ev.sum()),
        pooled=summary(when[select_mon],y[select_mon],p0[select_mon],pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(j,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=when[select_mon],y=y[select_mon],prior=p0[select_mon],valid=evok,**pp)
if __name__=="__main__":run(Path(sys.argv[1]))
