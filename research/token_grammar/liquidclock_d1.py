"""Equal-volume segmentation of fully observed hourly closes."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

PROTOCOL="e5b79061fe9cd37fef96902fafd24c6dae978906"

from research.token_grammar.breathcut_d1 import check as common_check, ratio

def cuts(v):
    c=np.cumsum(v,axis=1)
    return 1+(c[:,:,None]<c[:,-1:,None]*np.array([.25,.5,.75])).sum(axis=1)

def glyph(r,k):
    b=np.c_[np.zeros(len(r),int),k,np.full(len(r),168)]
    s=np.take_along_axis(np.c_[np.zeros(len(r)),np.cumsum(r,axis=1)],b,axis=1)
    a=np.take_along_axis(np.c_[np.zeros(len(r)),np.cumsum(abs(r),axis=1)],b,axis=1)
    return np.c_[ratio(np.diff(s,axis=1),np.diff(a,axis=1)),np.diff(b,axis=1)/168]

def encode(t,x,o):
    r,good=tr.take(t,x[:,3],o,tr.H1,168)
    want=o[:,None]-np.arange(167,-1,-1)*tr.H1
    k=np.clip(np.searchsorted(t,want),0,len(t)-1)
    v=x[k,4]
    ok=good&(t[k]==want).all(1)&(v.sum(1)>0)
    return dict(cross=glyph(r,cuts(v)),fixed=glyph(r,np.tile([42,84,126],(len(r),1))),
                shift=glyph(r,cuts(np.roll(v,31,axis=1)))),ok

def check():
    common_check()
    v=np.zeros((1,168));v[0,8]=10
    np.testing.assert_array_equal(cuts(v),[[9,9,9]])
    np.testing.assert_array_equal(cuts(np.roll(v,31,axis=1)),[[40,40,40]])
    g=glyph(np.ones((1,168)),cuts(v))
    np.testing.assert_array_equal(g[0,:4],[1,0,0,1])
    t=np.arange(172)*tr.H1; o=np.array([170*tr.H1])
    x=np.ones((len(t),5));x[:,3]=100*np.exp(np.sin(np.arange(172))*.001)
    x[:,4]+=np.arange(172)%6
    z,ok=encode(t,x,o)
    x[-1]*=17
    x*=np.array([5,5,5,5,7])
    v,ok2=encode(t,x,o)
    assert ok.all() and ok2.all() and not encode(t[::2],x[::2],o)[1].any()
    for k in z: np.testing.assert_array_equal(z[k],v[k])

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    obs,ok=encode(ht,hx,t-tr.DAY)
    m=tr.month(t); pred={k:q.copy() for k in ("base",*obs)}; adj=np.zeros(len(t),bool)
    for d in np.unique(m):
        now=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.DAY); ev=ok&(m==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),

                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:z[adj] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
    print(json.dumps(result["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    main(p.parse_args().out)
