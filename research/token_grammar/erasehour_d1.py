"""Intraday deletion-stability glyph."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

PROTOCOL="f24efc032bd73188b8909218fc6ed55e7d6d1431"

from research.token_grammar.breathcut_d1 import check as common_check, ratio

def glyph(r,v):
    net=np.round(r.sum(1),12)
    flip=np.sign(np.round(net[:,None]-r,12))!=np.sign(net[:,None])
    return np.c_[ratio(net,abs(r).sum(1)),flip.mean(1),
                 flip[:,12:].mean(1)-flip[:,:12].mean(1),ratio((flip*v).sum(1),v.sum(1))]

def encode(t,x,o):
    r,good=tr.take(t,x[:,3],o,tr.H1,24)
    want=o[:,None]-np.arange(23,-1,-1)*tr.H1
    k=np.clip(np.searchsorted(t,want),0,len(t)-1)
    v=x[k,4];ok=good&(t[k]==want).all(1)&(v.sum(1)>0)
    z=glyph(r,v)
    rot=glyph(np.roll(r,7,axis=1),np.roll(v,7,axis=1))
    np.testing.assert_allclose(z[:,[0,1,3]],rot[:,[0,1,3]],rtol=0,atol=1e-10)
    return dict(cross=z,small=z[:,:2],rotate=rot),ok

def check():
    common_check()
    r=np.zeros((1,24));r[0,8]=.02;r[0,5]=-.01
    v=np.ones_like(r)
    a=glyph(r,v); b=glyph(np.roll(r,7,axis=1),v)
    assert a[0,2]==-b[0,2] and a[0,2]!=0
    np.testing.assert_array_equal(a[:,[0,1,3]],b[:,[0,1,3]])
    t=np.arange(29)*tr.H1; o=np.array([27*tr.H1])
    x=np.ones((len(t),5));x[:,3]=100*np.exp(np.sin(np.arange(29))*.001); x[:,4]+=np.arange(29)%6
    z,ok=encode(t,x,o)
    x[-1]*=17; x*=np.array([5,5,5,5,7])
    v,ok2=encode(t,x,o)
    assert ok.all() and ok2.all() and not encode(t[::2],x[::2],o)[1].any()
    for k in z: np.testing.assert_allclose(z[k],v[k],rtol=0,atol=1e-12)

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
