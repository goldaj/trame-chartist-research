"""TRISCOPE: causal multi-resolution candle tokens, matched ablations."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.rift import validate_minute_sources
from research.s3r_exotic.reckon import record as hourly
from research.s3r_d1.anchormark_d1 import record as daily_record
from research.s3r_d1.compass_d1 import DAY,END,daily
PROTOCOL={"h1":"5436c28c19fa399ded9d0fb5f493cc71dd1da9c1","d1":"b47db80dd4826c17e3e27e2cf1a13e4a5079e67f"}

def take(t,p,end,step,n,asof=False):
    a=np.searchsorted(t,end,side="right")-1
    k=np.clip(a,0,len(t)-1)
    last=t[k] if asof else end
    wanted=last[:,None]-np.arange(n,-1,-1)*step
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    q=p[i]
    ok=(a>=0)&(t[i]==wanted).all(1)&np.isfinite(q).all(1)&(q>0).all(1)
    if asof: ok&=(end-last>=0)&(end-last<step)
    q=np.where(ok[:,None],q,1.)
    return np.round(np.log(q[:,1:]/q[:,:-1]),12),ok

def weekly(days,p):
    k=np.flatnonzero((((days//DAY)+3)%7==0)&(np.arange(len(days))>=6))
    window=days[k,None]-np.arange(6,-1,-1)*DAY
    keep=np.all(days[k[:,None]-np.arange(6,-1,-1)]==window,axis=1)
    return days[k[keep]],p[k[keep]]

def glyph(r):
    a=np.abs(r)
    m=a.sum(1)
    net=np.divide(r.sum(1),m,out=np.zeros_like(m),where=m>0)
    largest=np.divide(a.max(1),m,out=np.zeros_like(m),where=m>0)
    path=np.c_[np.zeros(len(r)),np.cumsum(r,axis=1)]
    rank=np.sign(np.round(path[:,-1:]-path[:,:-1],12)).mean(1)
    s=np.sign(r)
    persistence=(s[:,1:]*s[:,:-1]).mean(1)
    return np.c_[net,rank,persistence,largest]

def assemble(a,b,c):
    basic=np.c_[a,b,c]
    return dict(fine=a,native=b,coarse=c,fine_native=np.c_[a,b],fine_coarse=np.c_[a,c],
       native_coarse=np.c_[b,c],concat=basic,cross=np.c_[basic,a*b,a*c,b*c],
       duplicated=np.tile(basic/np.sqrt(2),2))

def fit(x,q,y,tr,ev):
    a=x[tr]
    mu=a.mean(0)
    scale=np.maximum(1.,a.std(0))
    u=(a-mu)/scale
    v=(x[ev]-mu)/scale
    f=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[tr]-q[tr])/len(u))
    return np.clip(q[ev]+.5*(v@f),0,1)

def check():
    t=np.arange(80)*60
    p=np.exp(np.cumsum(np.sin(np.arange(80))*.003))
    end=np.array([60*60])
    r,b=take(t,p,end,60,30)
    assert b.all() and r.shape==(1,30)
    p[61:]*=44
    c,b=take(t,p*7,end,60,30)
    np.testing.assert_array_equal(r,c)
    assert not take(t[t!=39*60],p[t!=39*60],end,60,30)[1].any()
    assert not take(t,p,end-15,60,4)[1].any()
    np.testing.assert_array_equal(take(t,p,end+15,60,30,True)[0],r)
    np.testing.assert_array_equal(glyph(np.zeros((1,6))),np.zeros((1,4)))
    ts=DAY*np.arange(40)
    w,v=weekly(ts,np.arange(40))
    assert np.all((w//DAY+3)%7==0) and len(w)>3
    k=ts!=12*DAY
    assert len(weekly(ts[k],np.arange(40)[k])[0])<len(w)
    rng=np.random.default_rng(42)
    a=rng.uniform(-1,1,(100,4))
    g=assemble(a,np.roll(a,2,axis=0),np.roll(a,5,axis=0))
    q=np.full(100,.5)
    y=a[:,0]>0
    tr=np.arange(100)<80
    np.testing.assert_allclose(fit(g["concat"],q,y,tr,~tr),
                               fit(g["duplicated"],q,y,tr,~tr),atol=1e-14)
    v=fit(g["cross"],q,y,tr,~tr)
    y[~tr]=~y[~tr]
    np.testing.assert_array_equal(fit(g["cross"],q,y,tr,~tr),v)

def summary(t,y,prior,pred):
    months,inv=np.unique(month(t),return_inverse=True)
    draws=np.random.default_rng(20261207).integers(len(months),size=(2000,len(months)))
    out={};boot={}
    for k,v in pred.items():
        tab=confusion(y,v,prior)
        b=np.array([tab[inv==i].sum(0) for i in range(len(months))])
        boot[k]=ba(b[draws].sum(1))
        out[k]=dict(ba=float(ba(tab.sum(0))),brier=float(np.mean((v-y)**2)),
                 changed_vs_reference=int(np.count_nonzero((v>prior)!=(pred["base"]>prior))))
    contrast=[("concat",k) for k in ("base","fine","native","coarse","fine_native","fine_coarse","native_coarse")]
    contrast += [("cross",k) for k in ("base","concat","duplicated","fine","native","coarse","fine_native","fine_coarse","native_coarse")]
    d={}
    for a,b in contrast:
        z=boot[a]-boot[b]
        d[f"{a}-{b}"]=dict(delta=out[a]["ba"]-out[b]["ba"],ci95=np.quantile(z,[.025,.975]).tolist(),
              lower_corrected=float(np.quantile(z,.05/len(contrast))))
    return dict(n=len(t),scores=out,paired_month=d)

def run(track,root,folder,manifest,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    days,paths=daily(ts,p)
    dc=paths[:,-1]
    if track=="h1":
        dat,ref=hourly(root,54)
        t,y,prior,q=(dat[k] for k in ("t","y","prior","cut"))
        o=t-H1
        assert len(o)==43800
        pins=validate_minute_sources(folder,manifest)
        mt,mp,_=read("M1",folder)
        fine,fa=take(mt+60,mp,o-120,60,30)
        native,na=take(ts+H1,p,o,H1,6)
        coarse,ca=take(days,dc,o,DAY,7,True)
        step=H1
        minimum=720
    else:
        dat,ref=daily_record(root,38)
        t,y,prior,q=(dat[k] for k in ("t","y","prior","additive"))
        o=t-DAY
        assert len(o)==1826
        pins={}
        fine,fa=take(ts+H1,p,o,H1,24)
        native,na=take(days,dc,o,DAY,7)
        w,wp=weekly(days,dc)
        coarse,ca=take(w,wp,o,7*DAY,4,True)
        step=DAY
        minimum=90
    assert t.max()<END
    x=assemble(glyph(fine),glyph(native),glyph(coarse))
    ok=fa&na&ca
    pred={k:q.copy() for k in ("base",*x)}
    changed=np.zeros(len(t),dtype=bool)
    usable=0
    for m in np.unique(month(t)):
        cut=int(m.astype("datetime64[s]").astype(int))
        tr=ok&(t<cut-20*step)
        ev=ok&(month(t)==m)
        if tr.sum()<minimum or not ev.any(): continue
        changed|=ev
        usable+=1
        for k,v in x.items(): pred[k][ev]=fit(v,q,y,tr,ev)
    assert changed.any()
    err=float(np.max(np.abs(pred["concat"]-pred["duplicated"])))
    assert err<1e-12
    np.testing.assert_array_equal(pred["concat"]>prior,pred["duplicated"]>prior)
    for k in x: np.testing.assert_array_equal(pred[k][~changed],q[~changed])
    pooled=summary(t,y,prior,pred)
    sub=summary(t[changed],y[changed],prior[changed],{k:v[changed] for k,v in pred.items()})
    obj=dict(protocol=PROTOCOL[track],upstream_sha256=ref,h1_source_sha256=SOURCE,minute_pins=pins,
      n_per_scale=dict(fine=int(fa.sum()),native=int(na.sum()),coarse=int(ca.sum()),intersection=int(ok.sum())),
      n_adjustable=int(changed.sum()),usable_months=usable,duplicate_prediction_max_error=err,pooled=pooled,adjustable=sub,
      implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(obj,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=prior,adjustable=changed,**pred)
    print(json.dumps({k:obj[k] for k in ("n_per_scale","n_adjustable","duplicate_prediction_max_error")},sort_keys=True))
    print(json.dumps(pooled["scores"],sort_keys=True))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--track",choices=("h1","d1"),required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--manifest",type=Path,default=Path("input-manifest.json"))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.track,a.root,a.data,a.manifest,a.out)
