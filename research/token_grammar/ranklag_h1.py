"""Lead-lag rank asymmetry of returns and volumes."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

PROTOCOL="8ab387418e354b208127e9aaca012c193f5bdeb2"

from research.token_grammar.liquidclock_d1 import check as common_check

def concord(a,b):
    i,j=np.triu_indices(a.shape[1],1)
    out=np.empty(len(a))
    for k in range(0,len(a),2048):
        x,y=a[k:k+2048],b[k:k+2048]
        out[k:k+2048]=(np.sign(x[:,i]-x[:,j])*np.sign(y[:,i]-y[:,j])).mean(1)
    return out

def glyph(r,v,mode):
    if mode=='shift':v=np.roll(v,3,axis=1)
    a=abs(r)
    if mode=='now':
        before=concord(a[:,:-1],v[:,:-1])
        after=concord(a[:,1:],v[:,1:])
    else:
        before=concord(a[:,1:],v[:,:-1])
        after=concord(a[:,:-1],v[:,1:])
    return np.c_[before,after,(before-after)*np.sign(np.round(r.sum(1),12))]

def encode(t,x,o):
    r,good=tr.take(t,x[:,3],o,tr.H1,24)
    want=o[:,None]-np.arange(23,-1,-1)*tr.H1
    k=np.clip(np.searchsorted(t,want),0,len(t)-1)
    v=x[k,4]; ok=good&(t[k]==want).all(1)
    ret={mode:np.concatenate([glyph(r[:,-n:],v[:,-n:],mode) for n in (6,24)],axis=1)
         for mode in ('cross','now','shift')}
    return ret,ok

def check():
    common_check()
    r=np.array([[.09,.01,.05,.02,.03,.07]])
    v=np.array([[1.,5.,2.,3.,7.,9.]])
    assert not np.array_equal(glyph(r,v,'cross'),glyph(r,v,'shift'))
    np.testing.assert_array_equal(concord(r,np.ones_like(r)),[0.])
    t=np.arange(29)*tr.H1; o=np.array([27*tr.H1])
    x=np.ones((len(t),5));x[:,3]=100*np.exp(np.sin(np.arange(29))*.001);x[:,4]+=np.arange(29)%6
    a,ok=encode(t,x,o)
    x[-1]*=17; x*=np.array([5,5,5,5,7])
    b,ok2=encode(t,x,o)
    assert ok.all() and ok2.all() and not encode(t[::2],x[::2],o)[1].any()
    for k in a:np.testing.assert_array_equal(a[k],b[k])

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    obs,ok=encode(ht,hx,t-tr.H1)
    m=tr.month(t); pred={k:q.copy() for k in ("base",*obs)}; adj=np.zeros(len(t),bool)
    for d in np.unique(m):
        now=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.H1); ev=ok&(m==d)
        if train.sum()<720 or not ev.any(): continue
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
