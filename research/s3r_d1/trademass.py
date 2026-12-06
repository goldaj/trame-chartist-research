"""TRADEMASS: mean trade size vs volume and count controls."""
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

from research.s3r_exotic.binance_flows import load_flows,window,stats,check as check_flow

PROTOCOL="3c1ee73323b36ceb2832af1b33049bc9c9ecfc1b"
CONTROLS=("same_train","volume","count")


def ratio(a,b):
    return np.divide(a-b,a+b,out=np.zeros_like(a),where=a+b>0)


def mass(v):
    vol=v[:,:,0].sum(1)
    n=v[:,:,2].sum(1)
    size=np.divide(vol,n,out=np.zeros(len(v)),where=n>0)
    return size,vol,n


def arrays(t,tape):
    t=t-H1
    f,p,d=[],[],[]
    ok=np.ones(len(t),dtype=bool)
    for n in (6,12,24):
        v,a=window(t,tape,n)
        w,b=window(t-DAY,tape,n)
        for x,z,dst in zip(mass(v),mass(w),(f,p,d)):
            dst.append(ratio(x,z))
        ok&=a&b
    return {"trademass":np.column_stack(f),"volume":np.column_stack(p),"count":np.column_stack(d)},ok


def check():
    base_twin.check()
    check_flow()
    v=np.array([[[4.,1.,2.,0.],[8.,1.,4.,0.]]])
    np.testing.assert_array_equal(mass(v)[0],[2.])
    np.testing.assert_array_equal(ratio(mass(v)[0],mass(v*0.)[0]),[1.])
    tape={i*H1:(2.+i,1.,1.+i%3,1.) for i in range(150)}
    t=np.array([115,131])*H1
    a,m=arrays(t,tape)
    assert m.all()
    tape[115*H1]=(29.,0.,4.,-1.)
    scaled={k:(x[0]*9,x[1]*9,*x[2:]) for k,x in tape.items()}
    b,n=arrays(t[:1],scaled)
    for k in a:
        np.testing.assert_allclose(a[k][:1],b[k],atol=1e-14)
    scaled.pop(114*H1)
    assert not arrays(t[:1],scaled)[1].any()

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
    if len(months)==60:
        out["paired_month"]={k:dict(ci95=np.quantile(boot["trademass"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["trademass"]-boot[k],.05/3)))
                             for k in CONTROLS}
    return out


def run(folder,out,private):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,v=read("H1",folder)
    t,paths=daily(ts,p)
    vt,volume=daily(ts,v)
    np.testing.assert_array_equal(t,vt)
    ix=cohort(t)
    y=paths[ix+1,-1]>paths[ix,-1]
    when=t[ix+1]
    base=base_twin.encode(t,paths,ix,volume)["additive"]
    tape,sources,invalid=load_flows(private)
    vars,have=arrays(t[ix],tape)
    inp={"same_train":base,**{k:np.c_[base,x] for k,x in vars.items()}}
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        assert when[train].max()+20*DAY<when[score].min() and when[score].max()<END
        prior=float(y[train].mean())
        full=ridge(base[train],base[score],y[train])
        n=(train&have).sum()
        pp={"constant":np.full(score.sum(),prior),"additive":full}
        for k,f in inp.items():
            overlap=score&have
            z=full.copy()
            if n>=90 and overlap.any():
                z[have[score]]=ridge(f[train&have],f[overlap],y[train&have])
            pp[k]=z
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "last_training_label":int(when[train].max()),"matched_training_n":int(n),"matched_test_n":int((score&have).sum()),
            "scores":{k:dict(ba=float(ba(confusion(y[score],p,prior).sum(0))),brier=float(np.mean((p-y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    joined=report(when,y,p0,pp)
    wins={k:sum(f["scores"]["trademass"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,sources=sources,invalid_native_fields=invalid,folds=folds,pooled=joined,
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(joined,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--private",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.private)
