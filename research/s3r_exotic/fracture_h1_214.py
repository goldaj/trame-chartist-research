"""FRACTURE: a minute-level price break and associated volume change."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import END


from research.s3r_exotic.reckon import record
from research.s3r_exotic.cut import validate_minute_sources
PROTOCOL="d54b5813bafe24fc436652b049419568ecd4ec78"
CONTROLS=("additive","middle","rotated")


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


K=np.array(sorted(range(8,23),key=lambda k:(abs(k-15),k)))

def contrasts(r):
    sums=np.cumsum(r,axis=1)
    left=sums[:,K-1]
    return (sums[:,-1:]-left)/(30-K)-left/K

def glyph(r,v,dynamic=True):
    dd=contrasts(r)
    j=np.argmax(np.round(np.abs(dd)*np.sqrt(K*(30-K))/30,12),axis=1) if dynamic else np.zeros(len(r),dtype=int)
    i=np.arange(len(r)); k=K[j]
    a=dd[i,j]
    cum=np.cumsum(v,axis=1)
    before=cum[i,k-1]/k
    after=(cum[:,-1]-cum[i,k-1])/(30-k)
    b=np.round(np.divide(after-before,after+before,out=np.zeros_like(a),where=(after+before)>0.),12)
    return np.c_[k/30,a,b,a*b]


def arms(origins,t,p,mt,mp,mv):
    want=origins[:,None]-60*np.arange(31,0,-1)
    i=np.minimum(np.searchsorted(mt,want),len(mt)-1)
    h=np.minimum(np.searchsorted(t,origins),len(t)-1)
    px=mp[i];v=mv[i[:,1:]]
    ok=(t[h]==origins)&(mt[i]==want).all(1)&np.isfinite(px).all(1)&(px>0.).all(1)&np.isfinite(v).all(1)&(v>=0.).all(1)
    ok&=np.abs(np.log(px[:,-1]/p[h]))<=1e-4
    x=np.log(np.where(ok[:,None],px,1.))
    r=np.round(np.diff(x,axis=1),12)
    s=np.abs(r).sum(1,keepdims=True)
    rr=np.divide(r,s,out=np.zeros_like(r),where=s>0.)
    v=np.where(ok[:,None],v,0.)
    out={"fracture":glyph(rr,v),"middle":glyph(rr,v,False),"rotated":glyph(rr,np.roll(v,7,axis=1))}
    return {k:np.where(ok[:,None],v,np.nan) for k,v in out.items()},ok


def check_arms():
    a=np.r_[np.zeros(13),np.ones(17)][None,:]
    np.testing.assert_array_equal(glyph(a,a)[0,:3],[13/30,1.,1.])
    np.testing.assert_array_equal(glyph(a*0,a*0)[0],[.5,0.,0.,0.])
    mt=np.arange(80)*60
    p=np.exp(np.cumsum(.01*np.sin(np.arange(80)*.8)))
    v=np.arange(80,dtype=float)+1.
    origin=np.array([60*60])
    hp=p[59:60].copy()
    f,ok=arms(origin,origin,hp,mt,p,v)
    assert ok.all()
    p[60:]*=30.;v[60:]*=10.
    q,n=arms(origin,origin,5*hp,mt,5*p,17*v)
    assert n.all()
    for k in f:
        np.testing.assert_array_equal(f[k],q[k])
    assert not arms(origin,origin,2*hp,mt,p,v)[1].any()
    keep=mt!=30*60
    assert not arms(origin,origin,hp,mt[keep],p[keep],v[keep])[1].any()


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
    out["paired_month"]={k:dict(delta=score["fracture"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["fracture"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["fracture"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root,manifest):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    minute_hashes=validate_minute_sources(folder,manifest)
    ts,p,_=read("H1",folder)
    mt,mp,mv=read("M1",folder)
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    inp,eligible=arms(when-H1,ts+H1,p,mt,mp,mv)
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
    wins={k:sum(f["scores"]["fracture"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["fracture"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,minute_hashes=minute_hashes,numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
    p.add_argument("--manifest",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.root,cli.manifest)
