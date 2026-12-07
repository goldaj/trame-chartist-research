"""ENVELOPE: topology of causal OHLC intervals."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_exotic.reckon import record
PROTOCOL="299ea0fcbc9be0007eb31e617a8c6a8c12dcdb5a"
CONTROLS=("additive","body","parity")


def overlay(x,q,train,score,eligible,y):
    base=q[score].copy()
    a=train&eligible
    b=score&eligible
    if a.sum()<720 or not b.any():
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



def glyph(w,kind):
    o,h,l,c=w.transpose(2,0,1)
    if kind=="body": l,h=np.minimum(o,c),np.maximum(o,c)
    if kind=="parity":
        order=np.r_[np.arange(0,16,2),np.arange(1,16,2)]
        l,h=l[:,order],h[:,order]
    l,h=np.log(l),np.log(h)
    cols=[]
    for k in (1,2,4):
        a,b,d,e=l[:,:-k],h[:,:-k],l[:,k:],h[:,k:]
        union=np.maximum(b,e)-np.minimum(a,d)
        inter=np.maximum(0,np.minimum(b,e)-np.maximum(a,d))
        center=(d-a+e-b)/2
        cols.extend((np.divide(inter,union,out=np.ones_like(union),where=union>0).mean(1),
                     np.divide(center,union,out=np.zeros_like(union),where=union>0).mean(1),
                     ((d>=a)&(e<=b)).mean(1)))
    return np.round(np.column_stack(cols),10)


def read_intervals(folder):
    import csv,gzip
    from datetime import datetime
    rows=[];times=[]
    with gzip.open(files(folder,"H1")[0],"rt",encoding="utf-8",newline="") as s:
        rdr=csv.reader(s)
        assert next(rdr)[:6]==["datetime_utc","open","high","low","close","volume"]
        for row in rdr:
            if row[0][:4]>="2022": break
            times.append(int(datetime.fromisoformat(row[0]).timestamp())+H1)
            rows.append(tuple(map(float,row[1:5])))
    return np.array(times,dtype=np.int64),np.array(rows)


def arms(o,t,p):
    assert (np.diff(t)>0).all() and (t%H1==0).all()
    first,last=[np.minimum(np.searchsorted(t,k),len(t)-1) for k in (o-15*H1,o)]
    op,hi,lo,cl=p.T
    valid=np.isfinite(p).all(1)&(lo>0)&(hi>=np.maximum(op,cl))&(lo<=np.minimum(op,cl))
    bad=np.r_[0,np.cumsum(~valid)]
    ok=(t[first]==o-15*H1)&(t[last]==o)&(last-first==15)&(bad[last+1]==bad[first])
    idx=np.clip(first[:,None]+np.arange(16),0,len(t)-1)
    loc=np.where(ok[:,None,None],p[idx],1.)
    return {k:glyph(loc,k) for k in ("envelope","body","parity")},ok


def check_arms():
    t=np.arange(40)*H1
    z=np.exp(np.sin(np.arange(40)*.3)*.1)
    p=np.c_[z,z*1.1,z*.90,z*1.01]
    o=t[30:31]
    f,ok=arms(o,t,p)
    assert ok.all()
    assert not np.array_equal(f["envelope"],f["body"])
    assert not np.array_equal(f["envelope"],f["parity"])
    p[31:]*=30
    future,_=arms(o,t,p*100)
    for k in f: np.testing.assert_array_equal(f[k],future[k])
    keep=t!=t[20]
    assert not arms(o,t[keep],p[keep])[1].any()
    p[25,1]=0
    assert not arms(o,t,p)[1].any()
    q=glyph(np.ones((1,16,4)),"envelope")
    np.testing.assert_array_equal(q,np.tile([1,0,1],(1,3)))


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
    out["paired_month"]={k:dict(delta=score["envelope"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["envelope"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["envelope"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p=read_intervals(folder)
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    inp,eligible=arms(when-H1,ts,p)
    adjust=np.zeros(len(when),dtype=bool)
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for ym in np.unique(month(when)):
        a,b=[int(v.astype("datetime64[s]").astype(int)) for v in (ym,ym+1)]
        train=when<a-20*H1
        score=(when>=a)&(when<b)
        n=int((train&eligible).sum())
        if n>=720:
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
    joined=report(when,y,p0,pp)
    focused=report(when[adjust],y[adjust],p0[adjust],{k:v[adjust] for k,v in pp.items()}) if adjust.any() else dict(n=0)
    for k in inp:
        np.testing.assert_array_equal(pp[k][~adjust],pp["additive"][~adjust])
    usable={k:v for k,v in folds.items() if v["matched_training_n"]>=720 and v["matched_test_n"]>0}
    wins={k:sum(f["scores"]["envelope"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["envelope"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
