"""TRIMETRE-H1: antisymmetric lag between venue sign sequences."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import END
from research.s3r_exotic.reckon import record
from research.s3r_exotic.binance_full import MONTHS,load_month

PROTOCOL="0abf8edaf4a21c2df8868b895ea86d06d6ef479e"
CONTROLS=("additive","sym","delayed")


def overlay(x,q,train,score,eligible,y,minimum=720):
    base=q[score].copy()
    a=train&eligible
    b=score&eligible
    if a.sum()<minimum or not b.any():
        return base
    scale=np.maximum(1.,x[a].std(0))
    mean=x[a].mean(0)
    design=(x[a]-mean)/scale
    fit=np.linalg.solve(design.T@design/a.sum()+.1*np.eye(x.shape[1]),design.T@(y[a]-q[a])/a.sum())
    z=(x[b]-mean)/scale
    base[eligible[score]]=np.clip(q[b]+.5*(z@fit),0,1)
    return base


def measure(a,b):
    f=[];g=[]
    for d in (1,2,3):
        x=a[d:]*b[:-d]
        y=b[d:]*a[:-d]
        f.append((x-y).mean()/2.)
        g.append((x+y).mean()/2.)
    return f,g


def extract(t,bs,bn):
    seq=[]
    for lag in (0,24):
        ordered=tuple(t-(lag+k)*H1 for k in range(7,0,-1))
        if not all(h in bs and h in bn for h in ordered):
            return None
        a=np.array([bs[h] for h in ordered])
        b=np.array([bn[h] for h in ordered])
        if not (np.isfinite(a).all() and np.isfinite(b).all() and (a>0).all() and (b>0).all()):
            return None
        seq.append(measure(np.sign(np.diff(a)),np.sign(np.diff(b))))
    return seq[0][0],seq[0][1],seq[1][0]


def arrays(t,bs,bn):
    z=np.full((len(t),3,3),np.nan)
    ok=np.zeros(len(t),bool)
    for i,origin in enumerate(t):
        values=extract(origin,bs,bn)
        if values is not None:
            z[i]=values
            ok[i]=True
    return dict(trim=z[:,0],sym=z[:,1],delayed=z[:,2]),ok


def check():
    a=np.array([0,0,1,0,0,0])
    b=np.array([0,1,0,0,0,0])
    f,g=measure(a,b)
    u,v=measure(b,a)
    assert f[0]>0
    np.testing.assert_array_equal(f,-np.array(u))
    np.testing.assert_array_equal(g,v)
    t0=40*H1
    bs={i*H1: float(i%7+1) for i in range(9,41)}
    bn={i*H1: float(i%5+1) for i in range(9,41)}
    q=extract(t0,bs,bn)
    assert q is not None
    bn[t0]=100.
    assert q==extract(t0,bs,bn)
    del bn[t0-H1]
    assert extract(t0,bs,bn) is None
    t=np.arange(102)
    x=np.c_[np.sin(t),np.cos(t)]
    q=.5+np.sin(t)*.05
    y=t%3==0
    use=t!=101
    p=overlay(x,q,t<95,t>=95,use,y,minimum=90)
    assert p[-1]==q[-1]
    y[95:]=~y[95:]
    np.testing.assert_array_equal(p,overlay(x,q,t<95,t>=95,use,y,minimum=90))
    np.testing.assert_array_equal(q[95:],overlay(x,q,t<10,t>=95,use,y))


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["trim"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["trim"]-boot[k],.05/3)))
                             for k in CONTROLS}
    return out


def run(folder,out,private,root):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    bs=dict(zip(ts+H1,p))
    bn={}
    sources={}
    for m in MONTHS:
        info,vx=load_month(private,m,False)
        assert not bn.keys() & vx.keys()
        bn.update(vx)
        sources[m]=info["sha256"]
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    xyz,eligible=arrays(when-H1,bs,bn)
    inp=xyz
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*H1
        score=(when>=a)&(when<b)
        n=int((train&eligible).sum())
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
    wins={k:sum(f["scores"]["trim"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
    joined["flips"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    joined["nonzero_trim_matched"]=int(np.count_nonzero(np.any(inp["trim"][eligible]!=0,axis=1)))
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,sources=sources,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,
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
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.data,cli.out,cli.private,cli.root)
