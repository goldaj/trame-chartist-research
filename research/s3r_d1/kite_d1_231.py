"""KITE: joint price-volume state transition probabilities."""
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

PROTOCOL="083f0652e0298e39fb9376abd8444e1b02c963ec"
CONTROLS=("additive","marginal","parity")



def glyph(r,v,kind):
    s=2*(r>0).astype(int)+(v>np.median(v,axis=1,keepdims=True)).astype(int)
    if kind=="parity": s=s[:,np.r_[np.arange(0,24,2),np.arange(1,24,2)]]
    e=np.eye(4)[s]
    a,b=e[:,:-1],e[:,1:]
    if kind=="marginal":
        table=a.sum(1)[:,:,None]*b.sum(1)[:,None,:]/23
    else:
        table=np.einsum("ntk,ntl->nkl",a,b,optimize=True)
    return (table.reshape(len(s),16)+.5)/31


def arms(t,paths,ix,volume):
    assert np.all(t[ix[:,None]+np.arange(-1,1)]==t[ix,None]+np.arange(-1,1)*DAY)
    q=np.c_[paths[ix-1,-1],paths[ix]]
    r=np.round(np.log(q[:,1:]/q[:,:-1]),12)
    w=volume[ix]
    assert np.isfinite(w).all() and w.min()>=0
    return {k:glyph(r,w,k) for k in ("kite","marginal","parity")}


def check():
    base_twin.check()
    r=np.tile([1.,-1.],12)[None,:]
    w=np.tile([0.,1.],12)[None,:]
    z=np.r_[r[0,:1],np.repeat([1.,-1.],11),r[0,-1:]][None,:]
    v=(z<0).astype(float)
    np.testing.assert_array_equal(glyph(r,w,"marginal"),glyph(z,v,"marginal"))
    assert not np.array_equal(glyph(r,w,"kite"),glyph(z,v,"kite"))
    assert not np.array_equal(glyph(r,w,"kite"),glyph(r,w,"parity"))
    np.testing.assert_allclose(glyph(r,w,"kite").sum(1),1)
    np.testing.assert_array_equal(glyph(r,w,"kite"),glyph(r*7,w*11,"kite"))
    rng=np.random.default_rng(42)
    p=np.exp(rng.normal(size=(11,24))*.02)
    v=rng.uniform(size=p.shape)
    t=np.arange(11)*DAY
    ix=np.array([9])
    g=arms(t,p,ix,v)
    p[10]*=30
    v[10]*=50
    for k,w in arms(t,p*7,ix,v*13).items(): np.testing.assert_array_equal(g[k],w)
    try: arms(t+np.r_[np.zeros(9,dtype=int),DAY,DAY],p,ix,v)
    except AssertionError: pass
    else: raise AssertionError("gap accepted")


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["kite"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["kite"]-boot[k],.05/3)))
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
    inp={k:v for k,v in base_twin.encode(t,paths,ix,volume).items() if k in ("additive","daily","compass")}
    extension=arms(t,paths,ix,volume)
    for k,v in extension.items():
        inp[k]=np.column_stack((inp["additive"],v))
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
    wins={k:sum(f["scores"]["kite"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    c=(pp["kite"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(c[y].mean()+c[~y].mean()))
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,added_fields=16,folds=folds,pooled=joined,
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
