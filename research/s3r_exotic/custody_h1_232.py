"""CUSTODY: contextual arbitration of the last five minutes."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,month,confusion,ba
from research.s3r_d1.compass_d1 import END
from research.s3r_exotic.reckon import record
from research.s3r_exotic.perpdistance_h1_230 import source,exact,PIN

PROTOCOL="a0fa5eb37d563f99b1afd4f01861e391e8d1859d"
CONTROLS=("additive","margin","delayed")

def align(origins,mark,index):
    want=origins[:,None]-np.array([1,25])*H1
    a,b=exact(mark,want),exact(index,want)
    ok=np.isfinite(a)&np.isfinite(b)&(a>0)&(b>0)
    z=np.sign(np.round(np.log(np.where(ok,a,1.)/np.where(ok,b,1.)),12))
    return z[:,0],z[:,1],ok.all(1)


def predict(base,x,prior,y,train,score,now,old,eligible):
    opp=(x>prior[:,None])!=(base>prior)[:,None]
    n=opp.sum(1)
    target=score&(n>0)&eligible
    train_use=train&(n>0)&eligible
    probs={k:base[score].copy() for k in ("additive","custody","margin","delayed")}
    if not np.any(train_use) or not np.any(target):
        return probs,{"n":int(train_use.sum()),"cells":{}}
    prevalence=y[train].mean()
    assert 0<prevalence<1
    w=np.where(y[train_use],.5/prevalence,.5/(1-prevalence))
    err=((base[train_use]>prior[train_use])!=y[train_use])
    dist=np.abs(base-prior)
    b=np.searchsorted(np.quantile(dist[train_use],[1/3,2/3]),dist,"right")
    side=2*(base>prior).astype(int)-1
    alt=np.divide((x*opp).sum(1), n,out=base.copy(),where=n>0)
    diagnostics={}
    for name in ("custody","margin","delayed"):
        field=b if name=="margin" else 3*b+((now if name=="custody" else old)*side).astype(int)+1
        size=3 if name=="margin" else 9
        u=field[train_use]
        count=np.bincount(u,minlength=size)
        totals=np.bincount(u,weights=w,minlength=size)
        errors=np.bincount(u,weights=w*err,minlength=size)
        phat=(20+errors)/(40+totals)
        gate=target&(count[field]>=30)&(phat[field]>.53)
        probs[name][gate[score]]=alt[gate]
        diagnostics[name]={"supported_origins":int((target&(count[field]>=30)).sum()),"n_by_cell":count.tolist(),"phat":phat.tolist(),"switch":int(gate.sum())}
    return probs,{"n":int(train_use.sum()),"cells":diagnostics}


def check():
    t=np.arange(80)*H1
    mark=dict(zip(t,np.exp(np.sin(np.arange(len(t)))*.002)))
    index=dict(zip(t,np.ones(len(t))))
    origins=t[[50]]
    a,b,k=align(origins,mark,index)
    assert k.all()
    mark[t[50]]=800.
    for q,r in zip((a,b,k),align(origins,mark,index)):
        np.testing.assert_array_equal(q,r)
    del mark[t[25]]
    assert not align(origins,mark,index)[2].any()
    n=402
    t=np.arange(n)
    base=np.full(n,.55)
    other=np.tile([.40],(n,1))
    prior=np.full(n,.5)
    y=t%5==0
    use=((t%5!=0)|(t%25==0))&(t!=401)
    f=np.ones(n)
    pp,d=predict(base,other,prior,y,t<400,t>=400,f,-f,use)
    assert d["cells"]["custody"]["switch"]==1
    np.testing.assert_array_equal(pp["custody"],[.4,.55])
    y[400:]=~y[400:]
    for k,q in predict(base,other,prior,y,t<400,t>=400,f,-f,use)[0].items():
        np.testing.assert_array_equal(pp[k],q)
    p,_=predict(base,other,prior,y,t<29,t>=400,f,-f,use)
    np.testing.assert_array_equal(p["custody"],base[-2:])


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
    out["paired_month"]={k:dict(delta=score["custody"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["custody"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["custody"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root,private,pins):
    check()
    z,h=record(root,54)
    t,y,prior,base=[z[k] for k in ("t","y","prior","cut")]
    assert len(t)==43800 and t.max()<END
    a,censor_hash=record(root,115)
    for k in ("t","y","prior","cut"):
        np.testing.assert_array_equal(a[k],z[k])
    hashes={54:h,115:censor_hash}
    x=a["min5"][:,None]
    mark,index=source(private,pins)
    new,old,use=align(t-H1,mark,index)
    q={k:np.empty_like(base) for k in ("additive","custody","margin","delayed")}
    years=month(t)
    folds={}
    calibration={}
    for year in np.unique(years):
        m=years==year
        a=int(year.astype("datetime64[s]").astype(int))
        pp,details=predict(base,x,prior,y,t<a-20*H1,m,new,old,use)
        for k in q:
            q[k][m]=pp[k]
        folds[str(year)]={k:float(ba(confusion(y[m],v[m],prior[m]).sum(0))) for k,v in q.items()}
        calibration[str(year)]=details
    joined=report(t,y,prior,q)
    eligible={k for k,v in calibration.items() if v["cells"].get("custody",{}).get("supported_origins",0)>0}
    joined["months_positive"]={k:sum(f["custody"]>f[k] for date,f in folds.items() if date in eligible) for k in CONTROLS}
    joined["usable_months"]=len(eligible)
    joined["passes"]=bool(eligible) and min(joined["months_positive"].values())/len(eligible)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values())
    shifted=(q["custody"]>prior)!=(base>prior)
    joined["n_changed"]=int(shifted.sum())
    joined["absolute_delta_bound"]=float(.5*(shifted[y].mean()+shifted[~y].mean()))
    proof={"t":t,"y":y,"prior":prior,**q}
    dig=sha256()
    for k,v in proof.items():
        dig.update(k.encode());dig.update(v.tobytes())
    wrong=(base>prior)!=y
    flips={k:(p>prior)!=(base>prior) for k,p in q.items()}
    joined["changes"]={k:dict(fixed=int((c&wrong).sum()),broken=int((c&~wrong).sum()))
                       for k,c in flips.items()}
    eligible_dispute=use&((x>prior[:,None])!=(base>prior)[:,None]).any(1)
    joined["eligible_disputes"]=int(eligible_dispute.sum())
    joined["eligible_disputed_mass"]=float(.5*(eligible_dispute[y].mean()+eligible_dispute[~y].mean()))
    agg={"protocol":PROTOCOL,"source_sha256":SOURCE,"upstream_hashes":hashes,
         "monthly":folds,"calibration":calibration,"pooled":joined,
         "source_manifest_sha256":PIN,"n_eligible":int(use.sum()),
         "implementation_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),
         "predictions_content_sha256":dig.hexdigest(),"numpy":np.__version__}
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(agg,indent=2,sort_keys=True,allow_nan=False)+"\n")
    np.savez_compressed(out/"private_predictions.npz",**proof)
    print(json.dumps(joined,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--pins",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.root,cli.private,cli.pins)
