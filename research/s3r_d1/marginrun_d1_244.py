"""MARGINRUN: matched ablation of marginal and persistence components."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_d1.anchormark_d1 import record
PROTOCOL="a0271de30608b7449c04d498962ea175d232ed0e"
CONTROLS=("additive","marginal","contrast")


def overlay(x,q,train,score,eligible,y):
    base=q[score].copy()
    a=train&eligible
    b=score&eligible
    if a.sum()<90 or not b.any():
        return base
    scale=np.maximum(1.,x[a].std(0))
    mean=x[a].mean(0)
    design=(x[a]-mean)/scale
    fit=np.linalg.solve(design.T@design/a.sum()+.1*np.eye(x.shape[1]),design.T@(y[a]-q[a])/a.sum())
    z=(x[b]-mean)/scale
    base[eligible[score]]=np.clip(q[b]+.5*(z@fit),0,1)
    return base


def check():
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


from research.s3r_exotic.binance_flows import load_flows,window,check as check_flow
PIN="a9e05a8f5523f4e50335e85d53503352ad365e1735238407283cb4fdb45049b7"


def glyph(v,kind):
    x=v.reshape(len(v),4,6,4)
    if kind=="parity": x=x[:,:,[0,2,4,1,3,5],:]
    vol=x[:,:,:,0]
    net=2*x[:,:,:,1]-vol
    d=2 if kind=="lag2" else 1
    end=(net[:,:,d:]*net[:,:,:-d])>0.
    keep=np.pad(end,((0,0),(0,0),(d,0)))
    mass=vol.sum(2)
    a=np.divide((np.where(keep,1,-1)*net).sum(2),mass,out=np.zeros_like(mass),where=mass>0)
    b=np.divide(net.sum(2),mass,out=np.zeros_like(mass),where=mass>0)
    return np.round(np.c_[a,b],12)

def encode(v):
    x=glyph(v,"longrun")
    return dict(longrun=x,marginal=x[:,4:],contrast=x[:,:4])


def arms(o,tape):
    v,ok=window(o-H1,tape,24)
    return encode(v[:,::-1]),ok


def check_arms():
    check_flow()
    b=np.full((1,24,4),2.)
    b[0,:3,1]=0
    b[0,3:6,1]=2
    z=encode(b)
    np.testing.assert_array_equal(z["longrun"],np.c_[z["contrast"],z["marginal"]])
    assert not np.array_equal(z["contrast"],z["marginal"])
    for k,w in encode(b*13).items(): np.testing.assert_array_equal(w,z[k])
    tape={i*H1:tuple(b[0,i-1]) for i in range(1,25)}
    o=np.array([25*H1])
    v,ok=arms(o,tape)
    assert ok.all()
    tape[o[0]]=(29.,0.,4.,-1.)
    for k,w in arms(o,tape)[0].items(): np.testing.assert_array_equal(v[k],w)
    del tape[12*H1]
    assert not arms(o,tape)[1].any()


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
    out["paired_month"]={k:dict(delta=score["longrun"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["longrun"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["longrun"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    manifest=(root/"crossvenue02/analysis/metrics.json").read_bytes()
    assert sha256(manifest).hexdigest()==PIN
    tape,pins,invalid=load_flows(root/"crossvenue02")
    assert pins=={r["month"]:r["sha256"] for r in json.loads(manifest)["months"]}
    inp,eligible=arms(when-DAY,tape)
    adjust=np.zeros(len(when),dtype=bool)
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for ym in np.unique(month(when)):
        a,b=[int(v.astype("datetime64[s]").astype(int)) for v in (ym,ym+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        n=int((train&eligible).sum())
        if n>=90:
            adjust |= score&eligible
        prior=p_all[score]
        pp={"constant":prior.copy(),"additive":base[score]}
        for k,f in inp.items():
            pp[k]=overlay(f,base,train,score,eligible,full_y)
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(ym)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":float(prior[0]),"matched_training_n":n,"matched_test_n":int((score&eligible).sum()),
            "last_calibration_label":int(when[train].max()) if train.any() else None,
            "scores":{k:dict(ba=float(ba(confusion(full_y[score],p,prior).sum(0))),brier=float(np.mean((p-full_y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(full_y[score]);all_prior.append(prior)
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    frozen_path=root/"daily243/private_predictions.npz"
    with np.load(frozen_path) as z:
        for name,val in (("t",when),("y",y),("prior",p0),("additive",pp["additive"]),("longrun",pp["longrun"])):
            np.testing.assert_array_equal(val,z[name])
    assert len(when)==1826
    joined=report(when,y,p0,pp)
    focused=report(when[adjust],y[adjust],p0[adjust],{k:v[adjust] for k,v in pp.items()}) if adjust.any() else dict(n=0)
    for k in inp:
        np.testing.assert_array_equal(pp[k][~adjust],pp["additive"][~adjust])
    usable={k:v for k,v in folds.items() if v["matched_training_n"]>=90 and v["matched_test_n"]>0}
    wins={k:sum(f["scores"]["longrun"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["longrun"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(parent_archive_sha256=sha256(frozen_path.read_bytes()).hexdigest(),protocol=PROTOCOL,source_sha256=SOURCE,binance_manifest_sha256=PIN,source_pins=pins,invalid_auxiliary_counts=invalid,numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(pooled=joined,adjustable=focused,n_eligible=int(eligible.sum())),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.data,cli.out,cli.root)
