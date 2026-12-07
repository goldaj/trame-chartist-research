"""WTIDELTA: sign-safe high-level features of dated WTI spot observations."""
import argparse,csv
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_exotic.reckon import record
PROTOCOL="3c723c82aae4cc2b52f27765fc6aa5911dc21207"
CONTROLS=("additive","local","older")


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


FILENAME="DCOILWTICO-20150101-20211224.csv"
URL="https://fred.stlouisfed.org/graph/fredgraph.csv?id=DCOILWTICO&cosd=2015-01-01&coed=2021-12-24"
PIN="74c9eb267f33dedbbf86b5fb126b2203369414ffc077ce3a5a7344fb6edb3dfc"

def source(folder):
    raw=(folder/FILENAME).read_bytes()
    assert len(raw)==30595 and sha256(raw).hexdigest()==PIN
    csvrows=csv.DictReader(raw.decode("ascii").splitlines())
    assert csvrows.fieldnames==["observation_date","DCOILWTICO"]
    data=[]
    for row in csvrows:
        day=row["observation_date"]
        assert "2015-01-01"<=day<="2021-12-24"
        s=int(np.datetime64(day,"s").astype(int))
        if row["DCOILWTICO"] in ("","."):
            continue
        x=float(row["DCOILWTICO"])
        assert np.isfinite(x)
        data.append((s,x))
    t=np.array([v[0] for v in data],dtype=np.int64)
    assert np.all(np.diff(t)>0)
    return t,np.array([v[1] for v in data])

def align(origins,t,p,lag):
    ready=t+lag*DAY
    ix=np.searchsorted(ready,origins,"right")-1
    j=np.maximum(ix,5)
    valid=(ix>=5)&(origins-ready[j]<=5*DAY)
    k=j[:,None]-np.arange(5,-1,-1)
    return t[k],p[k],valid


def glyph(r,s):
    p=r[:,-1:]
    a=r[:,[-2,0]]
    total=np.abs(p)+np.abs(a)
    f=np.round(np.divide(p-a,total,out=np.zeros_like(a),where=total>0.),12)
    path=np.sign(np.round(np.divide(r[:,1:]-r[:,:-1],np.maximum(1e-100,np.abs(r[:,1:])+np.abs(r[:,:-1]))),12)).mean(1)
    return np.c_[f,path,f[:,1]*s]


def arms(origins,t,p,dt,dp):
    def values(k):
        j=np.minimum(np.searchsorted(t,k),len(t)-1)
        return np.where(t[j]==k,p[j],np.nan)
    u,d,a=align(origins,dt,dp,10)
    _,old,b=align(origins,dt,dp,30)
    btc=values(u)
    q,v=values(origins),values(origins-H1)
    rate=np.sign(np.round((q-v)/(q+v),12))
    ok=a&b&np.isfinite(btc).all(1)&np.isfinite(rate)
    out={"wtidelta":glyph(d,rate),"local":glyph(btc,rate),"older":glyph(old,rate)}
    return {k:np.where(ok[:,None],v,np.nan) for k,v in out.items()},ok


def check_arms():
    r=np.array([[4.,4.,4.,4.,4.,-4.]])
    np.testing.assert_array_equal(glyph(r,[1.]),[[-1.,-1.,-.2,-1.]])
    d=np.arange(60)*DAY
    q=np.exp(np.arange(60)*.01)
    t=np.arange(60*24)*H1
    v=np.exp(np.sin(np.arange(len(t))*.42)*.1)
    orig=np.array([45*DAY])
    u,b,ok=align(orig,d,q,10)
    assert ok.all() and u[0,-1]==35*DAY
    z,ok=arms(orig,t,v,d,q)
    assert ok.all() and (z["wtidelta"]!=z["local"]).any()
    q[36:]*=30.
    v[45*24+1:]*=60.
    w,ok=arms(orig,t,v*34,d,q*5)
    assert ok.all()
    for k in z:
        np.testing.assert_array_equal(z[k],w[k])
    keep=t!=35*DAY
    assert not arms(orig,t[keep],v[keep],d,q)[1].any()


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
    out["paired_month"]={k:dict(delta=score["wtidelta"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["wtidelta"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["wtidelta"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root,private):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    inp,eligible=arms(when-H1,ts+H1,p,*source(private))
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
    wins={k:sum(f["scores"]["wtidelta"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["wtidelta"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,macro_sha256=PIN,macro_url=URL,numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
    p.add_argument("--private",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.root,cli.private)
