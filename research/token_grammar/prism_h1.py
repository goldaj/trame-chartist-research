"""Orientation of triples of body, wick and relative volume."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary, read, check as wkcheck
PROTOCOL="7dc6ef86c554780763f6a0998a82d6ca3788cd54"

def windows(t,x,o):
    h=tr.H1
    want=o[:,None]-np.arange(23,-1,-1)*h
    ix=np.clip(np.searchsorted(t,want),0,len(t)-1)
    return x[ix],(t[ix]==want).all(1)

def determinant(z):
    a,b,c=z[:,:-2],z[:,1:-1],z[:,2:]
    return np.einsum("ntk,ntk->nt",a,np.cross(b,c))

def four(z):
    a,b=z[:,:11],z[:,11:]
    return np.c_[a.mean(1),np.median(a,axis=1),b.mean(1),np.median(b,axis=1)]

def encode(x):
    o,h,l,c,v=np.moveaxis(x,-1,0)
    def div(a,b): return np.divide(a,b,out=np.zeros_like(a),where=b>0)
    body=div(c-o,h-l)
    wick=div(np.minimum(o,c)-l-(h-np.maximum(o,c)),h-l)
    vol=div(v,v.sum(1,keepdims=True))
    z=np.stack((body,wick,vol),axis=2)
    d=determinant(z)
    z[:,:,2]=np.roll(vol,6,axis=1)
    return dict(cross=four(d),amplitude=four(np.abs(d)),shift=four(determinant(z)))

def check():
    wkcheck()
    z=np.eye(3)[None,:,:]
    assert determinant(z)[0,0]==1 and determinant(z[:,[1,0,2]])[0,0]==-1
    t=np.arange(1,26)*tr.H1
    x=np.tile([7.,9.,6.,8.,1.],(25,1))
    o=np.array([24*tr.H1])
    a,ok=windows(t,x,o)
    assert ok.all() and not windows(t[1:],x[1:],o)[1].any()
    x[-1]*=17
    b,_=windows(t,x,o)
    np.testing.assert_array_equal(a,b)
    for k,v in encode(np.zeros((1,24,5))).items():
        np.testing.assert_array_equal(v,np.zeros((1,4)))

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dat[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    a,ok=windows(ht,hx,t-tr.H1)
    obs=encode(a)
    m=tr.month(t)
    pred={k:q.copy() for k in ("base",*obs)}
    adjust=np.zeros(len(t),bool)
    for k in np.unique(m):
        now=int(k.astype("datetime64[s]").astype(int))
        trn=ok&(t<now-20*3600)
        ev=ok&(m==k)
        if trn.sum()<720 or not ev.any(): continue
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
