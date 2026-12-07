"""PHASEJUMP: price response around two already resolved relative ETH/BTC shocks."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,month,confusion,ba,read,files
from research.s3r_d1.compass_d1 import DAY,END
from research.s3r_exotic.reckon import record

PROTOCOL="e6220627bb8ec52d48ecb71d7479b63099666557"
CONTROLS=("additive","rotated","self")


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


from research.s3r_exotic.ethphase_source import MONTHS,load_month,URL
from research.s3r_exotic.perpdistance_h1_230 import exact


def glyph(e,b):
    row=np.arange(len(e))[:,None]
    j=np.argsort(-np.abs(e[:,2:-2]),axis=1,kind="stable")[:,:2]+2
    sign=np.sign(e[row,j])
    u,v=b[row,j-2],b[row,j-1]
    w,x=b[row,j+1],b[row,j+2]
    a,z=u+v,w+x
    span=np.abs(u)+np.abs(v)+np.abs(w)+np.abs(x)
    ratio=np.divide(z-a,span,out=np.zeros_like(a),where=span>0.)
    c,dr=np.sign(a)*sign,np.sign(z)*sign
    return np.c_[c.mean(1),dr.mean(1),(ratio*sign).mean(1),((dr-c)*j/16).mean(1)]


def arms(origins,btc,eth):
    want=origins[:,None]-np.arange(17,0,-1)*H1
    a,b=[exact(s,want) for s in (btc,eth)]
    ok=(np.isfinite(a)&np.isfinite(b)&(a>0.)&(b>0.)).all(1)
    r,e=[np.round(np.diff(np.log(np.where(ok[:,None],v,1.)),axis=1),12) for v in (a,b)]
    out={"phasejump":glyph(e,r),"rotated":glyph(np.roll(e,5,axis=1),r),"self":glyph(r,r)}
    return {k:np.where(ok[:,None],v,np.nan) for k,v in out.items()},ok


def check_arms():
    a=np.zeros((1,16));a[0,8]=1.
    b=np.zeros_like(a);b[0,9]=2.
    assert glyph(a,b)[0,1]>0. and glyph(a,b)[0,0]==0.
    assert glyph(b,a)[0,1]==0. and glyph(b,a)[0,0]>0.
    t=np.arange(100)*H1
    p=np.exp(np.cumsum(np.sin(np.arange(100))*.001))
    s=np.exp(np.cumsum(np.cos(np.arange(100)*.3)*.0004))
    a,b=[dict(zip(t,x)) for x in (p,s)]
    o=t[80:81]
    f,ok=arms(o,a,b)
    assert ok.all()
    a[t[80]]=2.; b[t[81]]=3.
    g,_=arms(o,{k:v*100 for k,v in a.items()},b)
    for k in f:
        np.testing.assert_array_equal(f[k],g[k])
    del b[t[79]]
    assert not arms(o,a,b)[1].any()
    assert arms(o-H1,a,b)[1].all()


def source(root):
    path=root/"research/s3r_exotic/ethphase_pins.json"
    h=sha256(path.read_bytes()).hexdigest()
    pins=json.loads(path.read_text())
    assert sorted(pins)==MONTHS
    tape={}
    for m in MONTHS:
        info,v=load_month(root/"ethphase_sources",m,False)
        assert info["sha256"]==pins[m] and not tape.keys()&v.keys()
        tape.update(v)
    return tape,h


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
    out["paired_month"]={k:dict(delta=score["phasejump"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["phasejump"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["phasejump"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(out,root):
    check()
    check_arms()
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    folder=root/"input"
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    tape,pin=source(root)
    inp,eligible=arms(when-H1,dict(zip(ts+H1,p)),tape)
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
        # Each monthly score is descriptive; only the pooled comparison bootstraps.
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
    wins={k:sum(f["scores"]["phasejump"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    changes=(pp["phasejump"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(changes[y].mean()+changes[~y].mean()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,upstream_content_sha256=orig_hash,eth_manifest_sha256=pin,n_native_valid=len(tape),eth_source_url=URL,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(pooled=joined,adjustable=focused,n_eligible=int(eligible.sum())),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.out,cli.root)
