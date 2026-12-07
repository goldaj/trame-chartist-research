"""MASKLEX: one-letter-deletion tables for hourly tokens."""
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

from research.s3r_exotic.reckon import record

PROTOCOL="c35444b3961ade12d15e4bcb8a9477a06271e636"
CONTROLS=("additive","exact","hist")


def encode(p,j):
    b=p[j[:,None]+np.arange(-8,1)]
    s=np.sign(np.diff(b,axis=1)).astype(int)+1
    x=s@(3**np.arange(8))
    hist=(s==0).sum(1)*9+(s==2).sum(1)
    mods=np.column_stack([np.delete(s,k,axis=1)@(3**np.arange(7)) for k in range(8)])
    return {"masklex":mods,"exact":x[:,None],"hist":hist[:,None]}


def lookup(code,train,score,y,prior):
    z=[];cnt=[]
    for col in code.T:
        count=np.bincount(col[train],minlength=int(col[train].max())+1)
        pos=np.bincount(col[train],weights=y[train],minlength=len(count))
        c=col[score]
        q=c<len(count)
        n=np.zeros(len(c));k=np.zeros(len(c))
        n[q]=count[c[q]]
        k[q]=pos[c[q]]
        z.append((k+80*prior)/(n+80))
        cnt.append(n)
    return np.mean(z,axis=0),int(np.median(cnt))


def check():
    q=np.array([[1.,-1.,1.,-1.,1.,-1.,1.,-1.],
                [-1.,1.,1.,-1.,1.,-1.,1.,-1.],
                [0.,-1.,1.,-1.,1.,-1.,1.,-1.]])
    a=np.exp(.1*np.cumsum(np.c_[np.zeros(3),q],axis=1)).ravel()
    j=np.array([8,17,26])
    f=encode(a,j)
    assert f["hist"][0,0]==f["hist"][1,0] and f["exact"][0,0]!=f["exact"][1,0]
    assert int((f["masklex"][0]==f["masklex"][2]).sum())==1
    a[9:]*=30
    for k,v in encode(a,j).items():
        np.testing.assert_array_equal(v[0],f[k][0])
    c=np.array([[0],[0],[3],[0]])
    train=np.array([True,True,False,False])
    y=np.array([True,False,False,True])
    a,n=lookup(c,train,~train,y,.25)
    assert a[0]==.25 and n==1 and a[1]==.25+(.5)/(82)
    y[~train]=~y[~train]
    np.testing.assert_array_equal(a,lookup(c,train,~train,y,.25)[0])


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["masklex"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["masklex"]-boot[k],.05/3)))
                             for k in CONTROLS}
    return out


def run(folder,out,root):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    # Score on the frozen cohort, train on the corresponding historical
    # CUT cohort including pre-2017, with the original 20h embargo.
    from research.s3r_exotic.dr8 import cohort
    ts,p,v=read("H1",folder)
    j,k,has=cohort(ts,p,v)
    j,k=j[has],k[has]
    t=ts[j]+2*H1
    y=p[k]>p[j]
    inp=encode(p,j)
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=t<a-20*H1
        score=(t>=a)&(t<b)
        official=(when>=a)&(when<b)
        np.testing.assert_array_equal(t[score],when[official])
        np.testing.assert_array_equal(y[score],full_y[official])
        prior=p_all[official]
        assert np.all(prior==y[train].mean())
        pp={"constant":prior.copy(),"additive":base[official]}
        ns={}
        for k,f in inp.items():
            raw,n=lookup(f,train,score,y,float(prior[0]))
            pp[k]=.75*base[official]+.25*raw
            ns[k]=n
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),
            "prior":float(prior[0]),"median_matches":ns,"last_training_label":int(t[train].max()),
            "scores":{k:dict(ba=float(ba(confusion(y[score],u,prior).sum(0))),
                             brier=float(np.mean((u-y[score])**2))) for k,u in pp.items()}}
        all_t.append(when[official]);all_y.append(full_y[official]);all_prior.append(prior)
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    joined=report(when,y,p0,pp)
    wins={k:sum(f["scores"]["masklex"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    c=(pp["masklex"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(c[y].mean()+c[~y].mean()))
    joined["n_changed"]=int(c.sum())
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,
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
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.data,cli.out,cli.root)
