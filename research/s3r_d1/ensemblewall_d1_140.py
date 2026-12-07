"""ENSEMBLEWALL: external funding pressure for daily disagreements."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_d1.anchormark_d1 import record

from research.s3r_d1.union import ARCHIVES
from research.s3r_d1.funding import native

PROTOCOL="4c92e5901b8b86ab1d03fb4441a5bad2c36e0ba1"
CONTROLS=("additive","margin","delayed")


def align(origins,tape):
    def get(o):
        expected=o[:,None]-np.arange(1,15)*DAY
        values=np.array([[tape.get(t,np.nan) for t in row] for row in expected])
        ok=np.isfinite(values).all(1)
        z=np.where(ok[:,None],values,0.)
        return np.sign(np.round(z[:,0]-np.median(z[:,1:],axis=1),12)),ok
    a,m=get(origins);b,n=get(origins-7*DAY)
    return a,b,m&n


def predict(base,x,prior,y,train,score,now,old,eligible):
    opp=(x>prior[:,None])!=(base>prior)[:,None]
    n=opp.sum(1)
    target=score&(n>0)&eligible
    train_use=train&(n>0)&eligible
    probs={k:base[score].copy() for k in ("additive","ensemblewall","margin","delayed")}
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
    for name in ("ensemblewall","margin","delayed"):
        field=b if name=="margin" else 3*b+((now if name=="ensemblewall" else old)*side).astype(int)+1
        size=3 if name=="margin" else 9
        u=field[train_use]
        count=np.bincount(u,minlength=size)
        totals=np.bincount(u,weights=w,minlength=size)
        errors=np.bincount(u,weights=w*err,minlength=size)
        phat=(10+errors)/(20+totals)
        gate=target&(count[field]>=20)&(phat[field]>.52)
        probs[name][gate[score]]=alt[gate]
        diagnostics[name]={"n_by_cell":count.tolist(),"phat":phat.tolist(),"switch":int(gate.sum())}
    return probs,{"n":int(train_use.sum()),"cells":diagnostics}


def check():
    n=402
    t=np.arange(n)
    base=np.full(n,.55)
    other=np.tile([.40,.53,.45],(n,1))
    prior=np.full(n,.5)
    y=t%5==0
    use=((t%5!=0)|(t%25==0))&(t!=401)
    f=np.ones(n)
    p,d=predict(base,other,prior,y,t<400,t>=400,f,-f,use)
    assert d["cells"]["ensemblewall"]["switch"]==1
    np.testing.assert_allclose(p["ensemblewall"],[.425,.55],atol=1e-14)
    y[400:]=~y[400:]
    for k,q in predict(base,other,prior,y,t<400,t>=400,f,-f,use)[0].items():
        np.testing.assert_array_equal(p[k],q)
    p,d=predict(base,other,prior,y,t<19,t>=400,f,-f,use)
    np.testing.assert_array_equal(p["ensemblewall"],base[-2:])
    tape={i*DAY:.02 for i in range(60)}
    tape[39*DAY]=.035
    tape[32*DAY]=.01
    tape[40*DAY]=100.
    a,b,m=align(np.array([40])*DAY,tape)
    assert a[0]==1 and b[0]==-1 and m[0]
    del tape[31*DAY]
    assert not align(np.array([40])*DAY,tape)[2].any()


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
    out["paired_month"]={k:dict(delta=score["ensemblewall"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["ensemblewall"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["ensemblewall"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root,private):
    check()
    z,h=record(root,38)
    t,y,prior,base=[z[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and t.max()<END
    panel=[]; hashes={38:h}
    for num,(name,ref) in ARCHIVES.items():
        if num==38:
            continue
        a,ch=record(root,num)
        for k in ("t","y","prior"):
            np.testing.assert_array_equal(a[k],z[k])
        np.testing.assert_array_equal(a[ref],base)
        panel.append(a[name])
        hashes[num]=ch
    x=np.column_stack(panel)
    sources,tape=native(private,False)
    new,old,use=align(t-DAY,tape)
    q={k:np.empty_like(base) for k in ("additive","ensemblewall","margin","delayed")}
    years=month(t)
    folds={}
    calibration={}
    for year in np.unique(years):
        m=years==year
        a=int(year.astype("datetime64[s]").astype(int))
        pp,details=predict(base,x,prior,y,t<a-20*DAY,m,new,old,use)
        for k in q:
            q[k][m]=pp[k]
        folds[str(year)]={k:float(ba(confusion(y[m],v[m],prior[m]).sum(0))) for k,v in q.items()}
        calibration[str(year)]=details
    joined=report(t,y,prior,q)
    valid=[k for k,v in calibration.items() if v["n"]>=20 and v["cells"]]
    joined["usable_months"]=len(valid)
    joined["months_positive"]={k:sum(folds[j]["ensemblewall"]>folds[j][k] for j in valid) for k in CONTROLS}
    joined["passes"]=bool(valid and min(joined["months_positive"].values())/len(valid)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    shifted=(q["ensemblewall"]>prior)!=(base>prior)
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
    agg={"protocol":PROTOCOL,"source_sha256":SOURCE,"upstream_hashes":hashes,
         "monthly":folds,"calibration":calibration,"pooled":joined,
         "sources":sources,"n_eligible":int(use.sum()),
         "implementation_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),
         "predictions_content_sha256":dig.hexdigest(),"numpy":np.__version__}
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(agg,indent=2,sort_keys=True,allow_nan=False)+"\n")
    np.savez_compressed(out/"private_predictions.npz",**proof)
    print(json.dumps(agg,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--private",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.root,cli.private)
