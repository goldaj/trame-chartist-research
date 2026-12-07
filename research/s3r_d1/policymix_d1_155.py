"""POLICYMIX: join CPI and labor publication signals on known months."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_d1.anchormark_d1 import record
PROTOCOL="a2924c0c7d9279c9ab441064ad3459fda5262751"
CONTROLS=("additive","separate","priorprint")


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


from research.s3r_exotic import cpiletter_h1_226 as cpi,workprint_h1_229 as employment
from research.s3r_d1.compass_d1 import daily

URL=[cpi.URL,employment.URL]
PIN=[cpi.PIN,employment.PIN]
PIN_COMMIT=[cpi.PIN_COMMIT,employment.PIN_COMMIT]

def join(a,b):
    def month_key(ts):
        return ts.astype("datetime64[s]").astype("datetime64[M]")
    _,i,j=np.intersect1d(month_key(a[0]),month_key(b[0]),assume_unique=True,return_indices=True)
    t=np.maximum(a[0][i],b[0][j])
    return t,np.c_[np.sign(a[1][i,0]),b[1][j,:2].mean(1),b[1][j,2:].mean(1)]


def arms(origins,t,p,release):
    ts,z=release
    i=np.searchsorted(ts,origins,"right")-1
    j=np.maximum(i,0)
    age=origins-ts[j]
    want=np.c_[origins-DAY,origins]
    k=np.minimum(np.searchsorted(t,want),len(t)-1)
    exact=np.all((t[k]==want)&np.isfinite(p[k])&(p[k]>0),axis=1)
    ok=exact&(i>=0)&(age>=0)&(age<28*DAY)
    q=np.where(ok[:,None],p[k],1.)
    r=np.sign(np.round(np.log(q[:,1]/q[:,0]),12))
    a,l,old=np.where(ok[:,None],z[j],0.).T
    return dict(policymix=np.c_[a,l,a*l,a*l*r],separate=np.c_[a,l,a*a,l*r],
                priorprint=np.c_[a,old,a*old,a*old*r]),{k:ok.copy() for k in ("policymix","separate","priorprint")}


def check_arms():
    a=(np.array(["2020-01-15","2020-03-15"],dtype="datetime64[s]").astype(int),np.array([[.4,0,0],[-.1,0,0]]))
    b=(np.array(["2020-01-18","2020-02-18"],dtype="datetime64[s]").astype(int),np.array([[1.,-1.,1.,1.],[1.,1.,1.,1.]]))
    release=join(a,b)
    np.testing.assert_array_equal(release[0],b[0][:1])
    np.testing.assert_array_equal(release[1],[[1.,0.,1.]])
    q=release[0][0]
    t=q+np.arange(-5,31)*DAY
    p=np.exp(np.arange(len(t))*.003)
    orig=q+np.array([-1,0,27,28])*DAY
    a,ok=arms(orig,t,p,release)
    np.testing.assert_array_equal(ok["policymix"],[False,True,True,False])
    np.testing.assert_array_equal(a["priorprint"][1],[1.,1.,1.,1.])
    p[-1]*=29
    v,use=arms(orig,t,p*7,(np.r_[release[0],q+30*DAY],np.r_[release[1],[[1.,1.,1.]]]))
    for k in a:
        np.testing.assert_array_equal(a[k],v[k])
    keep=t!=q-DAY
    assert not arms(orig,t[keep],p[keep],release)[1]["policymix"][1]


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
    out["paired_month"]={k:dict(delta=score["policymix"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["policymix"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["policymix"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root,private,labor):
    check()
    check_arms()
    release=join(cpi.source(private),employment.source(labor))
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    ds,paths=daily(ts,p)
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    inp,eligible=arms(when-DAY,ds,paths[:,-1],release)
    adjust={k:np.zeros(len(when),dtype=bool) for k in inp}
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for ym in np.unique(month(when)):
        a,b=[int(v.astype("datetime64[s]").astype(int)) for v in (ym,ym+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        n={k:int((train&v).sum()) for k,v in eligible.items()}
        prior=p_all[score]
        pp={"constant":prior.copy(),"additive":base[score]}
        for k,f in inp.items():
            if n[k]>=90:
                adjust[k] |= score&eligible[k]
            pp[k]=overlay(f,base,train,score,eligible[k],full_y)
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(ym)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":float(prior[0]),"matched_training_n":n,"matched_test_n":{k:int((score&v).sum()) for k,v in eligible.items()},
            "last_calibration_label":int(when[train].max()) if train.any() else None,
            "scores":{k:dict(ba=float(ba(confusion(full_y[score],p,prior).sum(0))),brier=float(np.mean((p-full_y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(full_y[score]);all_prior.append(prior)
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    joined=report(when,y,p0,pp)
    mask=adjust["policymix"]
    focused=report(when[mask],y[mask],p0[mask],{k:v[mask] for k,v in pp.items()})
    for k in inp:
        np.testing.assert_array_equal(pp[k][~adjust[k]],pp["additive"][~adjust[k]])
    annual={}
    for year in range(2017,2022):
        test=(when>=int(np.datetime64(str(year),"s").astype(int)))&(when<int(np.datetime64(str(year+1),"s").astype(int)))
        annual[str(year)]={k:float(ba(confusion(y[test],p[test],p0[test]).sum(0))) for k,p in pp.items()}
    wins={k:sum(v["policymix"]>v[k] for v in annual.values()) for k in CONTROLS}
    joined["years_positive"]=wins
    joined["annual_ba"]=annual
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["policymix"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":mask,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,source_meta_sha256=PIN,source_pin_commit=PIN_COMMIT,qualified_marker_count=len(release[0]),source_url=URL,numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible={k:int(v.sum()) for k,v in eligible.items()},eligible_mass=float(.5*(eligible["policymix"][y].mean()+eligible["policymix"][~y].mean())),
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(pooled=joined,adjustable=focused,n_eligible={k:int(v.sum()) for k,v in eligible.items()},eligible_mass=float(.5*(eligible["policymix"][y].mean()+eligible["policymix"][~y].mean()))),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--labor",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.root,cli.private,cli.labor)
