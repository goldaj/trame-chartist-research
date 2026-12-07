"""CALDERA: adaptive break chosen from volatility then applied to signed returns."""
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

PROTOCOL="d594f71edd3c4e5d509f8b3002f53dcab7990071"
CONTROLS=("additive","rotated","fixed")


ORDER=np.array(sorted(range(4,17),key=lambda j:(abs(j-10),j)))


def split(a):
    s=np.cumsum(a,axis=1)
    left=s[:,ORDER-1]/ORDER
    right=(s[:,[-1]]-s[:,ORDER-1])/(20-ORDER)
    z=ORDER*(20-ORDER)*(right-left)**2
    return ORDER[np.argmax(z,axis=1)]


def glyph(r,j):
    a=np.abs(r)
    mask=np.arange(20)>=j[:,None]
    post=(r*mask).sum(1)
    pre=(r*~mask).sum(1)
    vol=(a*mask).sum(1)
    prevol=(a*~mask).sum(1)
    den=a.mean(1)
    d=np.where(den>0.,den,1.)
    return np.c_[(20-j)/20.,
                 np.clip((vol/(20-j)-prevol/j)/d,-4,4),
                 post/np.where(vol>0.,vol,1.),
                 np.clip((post/(20-j)-pre/j)/d,-4,4)]


def encode(t,path,ix,vol):
    data=base_twin.encode(t,path,ix,vol)
    q=path[ix[:,None]+np.arange(-20,1),-1]
    r=np.round(1e4*np.diff(np.log(q),axis=1),8)
    a=np.abs(r)
    cuts={"caldera":split(a),"fixed":np.full(len(r),10),
          "rotated":split(np.roll(a,7,axis=1))}
    return ({k:data[k] for k in ("daily","compass","additive")}|{
        k:np.c_[data["additive"],glyph(r,j)] for k,j in cuts.items()}),cuts


def check():
    base_twin.check()
    q=np.tile([1.,-1.],10)[None,:]
    np.testing.assert_array_equal(split(np.abs(q)),10)
    q[0,12:]*=4.
    np.testing.assert_array_equal(split(np.abs(q)),12)
    np.testing.assert_array_equal(glyph(q,np.array([12])),glyph(q*10,np.array([12])))
    t=np.arange(26)*DAY
    p=100*np.exp(np.cumsum(np.sin(np.arange(26*24)*.22)*.01)).reshape(26,24)
    vol=3.+np.cos(np.arange(26*24)*.19).reshape(26,24)
    ix=np.array([22])
    a,_=encode(t,p,ix,vol)
    z=p*7
    z[23:]*=30.
    vv=vol*9
    vv[23:]*=200
    for k,b in encode(t,z,ix,vv)[0].items():
        np.testing.assert_allclose(a[k],b,atol=1e-12)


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["caldera"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["caldera"]-boot[k],.05/3)))
                             for k in CONTROLS}
    return out


def run(folder,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,v=read("H1",folder)
    t,paths=daily(ts,p)
    vt,volume=daily(ts,v)
    np.testing.assert_array_equal(t,vt)
    ix=cohort(t)
    y=paths[ix+1,-1]>paths[ix,-1]
    when=t[ix+1]
    inp,cuts=encode(t,paths,ix,volume)
    availability=int(inp["additive"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
    all_preds={k:[] for k in ("constant",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        assert when[train].max()+20*DAY<when[score].min() and when[score].max()<END
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        for k,f in inp.items():
            pp[k]=ridge(f[train],f[score],y[train])
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "last_training_label":int(when[train].max()),
            "scores":{k:dict(ba=float(ba(confusion(y[score],p,prior).sum(0))),brier=float(np.mean((p-y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    assert len(when)==1826
    from research.s3r_d1.anchormark_d1 import record
    frozen,_=record(Path("."),38)
    for k,v in (("t",when),("y",y),("prior",p0),("additive",pp["additive"])):
        np.testing.assert_array_equal(v,frozen[k])
    joined=report(when,y,p0,pp)
    joined["flips"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    wins={k:sum(f["scores"]["caldera"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    c=(pp["caldera"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(c[y].mean()+c[~y].mean()))
    joined["years_positive"]=wins
    scored=(t[ix+1]>=int(np.datetime64("2017","s").astype(int)))
    joined["cut_age_counts"]={k:np.bincount((20-j)[scored],minlength=21).tolist() for k,j in cuts.items()}
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,available=availability,folds=folds,pooled=joined,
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
    cli=p.parse_args()
    run(cli.data,cli.out)
