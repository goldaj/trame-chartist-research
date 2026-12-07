"""Dual strict horizontal visibility graphs on the 24-hour trajectory."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.tropical_d1 import norm,margins,PERM
DAY=tr.DAY
PROTOCOL="41b09128563b5e0a3aa3ee8925a405474a22a8de"

def graph(path):
    n=len(path)
    count=np.zeros(n)
    length=np.zeros(n)
    for i in range(23):
        peak=path[:,i+1].copy()
        for j in range(i+2,25):
            z=np.minimum(path[:,i],path[:,j])>peak
            count+=z
            length+=(j-i)*z
            peak=np.maximum(peak,path[:,j])
    return np.c_[count/276,np.divide(length,24*count,out=np.zeros(n),where=count>0)]

def bridge(x):
    path=np.rint(np.c_[np.zeros(len(x)),np.cumsum(x,axis=1)]*1e12)/1e12
    return np.c_[graph(path),graph(-path)]

def check():
    tr.check()
    a=np.r_[[-1.,1.],np.zeros(22)][None,:]
    b=-a
    x,y=bridge(a),bridge(b)
    assert x[0,0]>0 and x[0,2]==0 and y[0,0]==0 and y[0,2]>0
    np.testing.assert_array_equal(x[:,[2,3,0,1]],y)
    np.testing.assert_array_equal(x,bridge(17*a))
    np.testing.assert_array_equal(bridge(np.ones((1,24))),np.zeros((1,4)))

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hp,_=tr.read("H1",folder)
    a,ok=tr.take(ht+3600,hp,t-DAY,3600,24)
    a=norm(a)
    obs=dict(margins=margins(a),cross=bridge(a),shift=bridge(a[:,PERM]))
    m=tr.month(t)
    pred={k:q.copy() for k in ("base",*obs)}
    adjust=np.zeros(len(t),bool)
    for k in np.unique(m):
        now=int(k.astype("datetime64[s]").astype(int))
        trn=ok&(t<now-20*DAY)
        ev=ok&(m==k)
        if trn.sum()<90 or not ev.any(): continue
        adjust|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,trn,ev)
    assert adjust.any() and all(np.array_equal(z[~adjust],q[~adjust]) for z in pred.values())
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adjust.sum()),
           pooled=summary(t,y,p,pred),matched=summary(t[adjust],y[adjust],p[adjust],{k:z[adjust] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adjust,**pred)
    print(json.dumps(r["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--data",type=Path,default=Path("input"))
    a=p.parse_args()
    run(a.data,a.out)
