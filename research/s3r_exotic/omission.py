"""OMISSION: expected but missing volume accents as causal H1 context."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_exotic import cut
from research.s3r_exotic.dr8 import cohort
from research.s3r_exotic.orbit import fields
from research.s3r_exotic.tide import clock
from research.s3r_exotic.ember import compact

PROTOCOL="d839beffca76a9bf7cb2a3b074ae99efeeaefbcf"
CONTROLS=("ridge","clock_only","marginals")
CONTRASTS=tuple(("omission",k) for k in CONTROLS)


def activity_inputs(ts,v):
    event=np.zeros(len(v),dtype=bool)
    valid=np.zeros(len(v),dtype=bool)
    ix=np.arange(20,len(v))
    prev=v[ix[:,None]+np.arange(-20,0)]
    valid[ix]=ts[ix]-ts[ix-20]==20*H1
    event[ix]=(v[ix]>2*np.median(prev,axis=1))&valid[ix]
    age=np.full(len(v),25,dtype=int)
    last=-1
    for i in range(len(ts)):
        if i and ts[i]-ts[i-1]!=H1:
            last=-1
        if last>=0:
            age[i]=(ts[i]-ts[last])//H1
        if event[i]:
            last=i
    return event,valid,age


def hazards(ts,event,valid,age):
    wt=(ts//H1)%168
    bins=np.searchsorted([1,3,7,24],age,side="left")
    key=5*wt+bins
    p=np.full(len(ts),.25); q=p.copy()
    ends=ts+H1
    for yr in range(2013,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (yr,yr+1)]
        train=(ends<a-20*H1)&valid
        score=(ends>=a)&(ends<b)
        assert train.any()
        prior=event[train].mean()
        h=np.bincount(wt[train],weights=event[train],minlength=168)
        hn=np.bincount(wt[train],minlength=168)
        clock=(h+25*prior)/(hn+25)
        d=np.bincount(key[train],weights=event[train],minlength=840)
        dn=np.bincount(key[train],minlength=840)
        model=(d+30*np.repeat(clock,5))/(dn+30)
        p[score]=model[key[score]]
        q[score]=clock[wt[score]]
    return p,q


def extract(ts,close,v,ix):
    e,ok,age=activity_inputs(ts,v)
    p,q=hazards(ts,e,ok,age)
    act=e[ix]
    valid=ok[ix]
    sign=np.sign(close[ix-1]-close[ix-2])
    def joint(z):
        a=z*~act
        b=(1-z)*act
        return np.c_[a,b,a*sign,b*sign]
    p,q=p[ix],q[ix]
    arms=dict(omission=joint(p),clock_only=joint(q),marginals=np.c_[p,act,p*sign,act*sign])
    return {k:np.where(valid[:,None],v,0.) for k,v in arms.items()},(p,q,act,valid)


def check():
    cut.check()
    rng=np.random.default_rng(962751)
    n=200000
    high=rng.random(n)<.5
    e=rng.random(n)<np.where(high,.75,.25)
    sign=rng.random(n)<.5
    surprised=high!=e
    agree=rng.random(n)<np.where(surprised,.8,.4)
    y=np.where(agree,sign,~sign)
    fn=lambda z:float(ba(confusion(y,z.astype(float),.5).sum(0)))
    assert .64<fn(np.where(surprised,sign,~sign))<.66
    assert abs(fn(sign)-.5)<.01 and abs(fn(np.where(e,sign,~sign))-.5)<.01
    expect=fn(np.where(high,sign,~sign))
    assert abs(expect-.5)<.01
    null=rng.random(n)<.5
    assert abs(float(ba(confusion(null,np.where(surprised,sign,~sign).astype(float),.5).sum(0)))-.5)<.01
    t=np.arange(100)*H1+int(np.datetime64("2012-12-30","s").astype(int))
    v=np.ones(len(t));v[35]=4.
    ev,ok,age=activity_inputs(t,v)
    assert ev[35] and age[35]>24 and age[36]==1
    x,xc=hazards(t,ev,ok,age)
    v[44:]*=30
    q,k,b=activity_inputs(t,v)
    z,zc=hazards(t,q,k,b)
    for a,c in ((x,z),(xc,zc),(ev,q),(age,b)):
        np.testing.assert_array_equal(a[:44],c[:44])


def activity_report(info,use):
    p,q,e,v=info
    pick=use&v
    pp=p[pick]; qq=q[pick]; yy=e[pick]
    bins=np.minimum(4,np.floor(pp*5).astype(int))
    return dict(n=int(pick.sum()),rate=float(yy.mean()),
      brier_hazard=float(np.mean((pp-yy)**2)),brier_clock=float(np.mean((qq-yy)**2)),
      cells=[int((((pp>=.5)==i)&(yy==j)).sum()) for i in (0,1) for j in (0,1)],
      calibration=[dict(n=int((bins==i).sum()),p_sum=float(pp[bins==i].sum()),events=int(yy[bins==i].sum())) for i in range(5)])


def scores(y,p,prior):
    return dict(ba=float(ba(confusion(y,p,prior).sum(0))),brier=float(np.mean((p-y)**2)))


def run(folder,out,manifest):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    minute_hashes=cut.validate_minute_sources(folder,manifest)
    ts,p,v=read("H1",folder)
    mt,mp,_=read("M1",folder)
    j,k,has=cohort(ts,p,v)
    j,k=j[has],k[has]
    when=ts[j]+2*H1
    y=p[k]>p[j]
    ret=1e4*np.diff(np.log(p[j[:,None]+np.arange(-20,1)]),axis=1)
    hour=np.c_[fields(ret,4),clock(when-H1)[:,:4]]
    pv,ok=cut.pivot_describe(ts[j],p[j],mt,mp)
    f,mask=cut.describe(ts[j],p[j],mt,mp)
    np.testing.assert_array_equal(ok,mask)
    x=np.c_[hour,pv["whole"],compact(f["cushion"])["post"]]
    extra,activity=extract(ts,p,v,j)
    designs={k:np.c_[x,f] for k,f in extra.items()}
    yy,tt,threshold=[],[],[]
    preds={}
    folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*H1
        score=(when>=a)&(when<b)
        assert when[train].max()+20*H1<when[score].min() and when[score].max()<int(np.datetime64("2022","s").astype(int))
        prior=float(y[train].mean())
        pp={"ridge":ridge(x[train],x[score],y[train]),"hour":ridge(hour[train],hour[score],y[train])}
        pp.update({k:ridge(f[train],f[score],y[train]) for k,f in designs.items()})
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "activity":activity_report(activity,score),
            "scores":{k:scores(y[score],p,prior) for k,p in pp.items()}}
        yy.append(y[score]);tt.append(when[score]);threshold.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            preds.setdefault(k,[]).append(p)
    yy,tt,threshold=map(np.concatenate,(yy,tt,threshold))
    assert len(yy)==43800
    assert np.all(tt[:-1]<tt[1:])
    pp={k:np.concatenate(p) for k,p in preds.items()}
    with np.load(Path("exotic54/private_predictions.npz"),allow_pickle=False) as ref:
        for aa,bb in ((tt,ref["t"]),(yy,ref["y"]),(threshold,ref["prior"]),(pp["ridge"],ref["cut"])):
            np.testing.assert_array_equal(aa,bb)
    flips={k:int(np.count_nonzero((v>threshold)!=(pp["ridge"]>threshold))) for k,v in pp.items()}
    blocks,inv=np.unique(month(tt),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(blocks),size=(2000,len(blocks)))
    boot={}
    pooled={}
    for k,p in pp.items():
        cm=confusion(yy,p,threshold)
        boot[k]=ba(np.array([cm[inv==i].sum(0) for i in range(len(blocks))])[draws].sum(1))
        pooled[k]=scores(yy,p,threshold)
    paired={}
    for aa,b in CONTRASTS:
        delta=boot[aa]-boot[b]
        lower=float(np.quantile(delta,.05/3))
        wins=sum(f["scores"][aa]["ba"]>f["scores"][b]["ba"] for f in folds.values())
        paired[f"{aa}-{b}"]=dict(delta=pooled[aa]["ba"]-pooled[b]["ba"],ci95=np.quantile(delta,[.025,.975]).tolist(),lower=lower,wins=wins,passes=lower>0 and wins>=4)
    train=when<int(np.datetime64("2017","s").astype(int))-20*H1
    ranks={k:int(np.linalg.matrix_rank(a[train]-a[train].mean(0))) for k,a in extra.items()}
    ar=activity_report(activity,when>=int(np.datetime64("2017","s").astype(int)))
    h=sha256()
    proof={"t":tt,"y":yy,"prior":threshold,**pp}
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,minute_hashes=minute_hashes,n=len(yy),effective_train_rank=ranks,flips=flips,event_model=ar,numpy=np.__version__,pooled=pooled,paired=paired,folds=folds,predictions_content_sha256=h.hexdigest(),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"pooled":pooled,"paired":paired,"effective_train_rank":ranks,"flips":flips,"event_model":ar},sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.manifest)
