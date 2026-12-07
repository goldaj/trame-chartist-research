"""Jaccard overlap of successive wick price intervals."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary, read, check as wkcheck
PROTOCOL="c87b2d56e7d5a9faacee5c51dcd0a194d9602687"

def windows(t,x,o):
    h=tr.H1
    want=o[:,None]-np.arange(23,-1,-1)*h
    ix=np.clip(np.searchsorted(t,want),0,len(t)-1)
    return x[ix],(t[ix]==want).all(1)

def score(low,high,lag):
    a=low[:,:,3:]
    b=high[:,:,3:]
    c=low[:,:,3-lag:12-lag]
    d=high[:,:,3-lag:12-lag]
    share=np.maximum(np.minimum(b,d)-np.maximum(a,c),0.)
    union=b-a+d-c-share
    return np.divide(share,union,out=np.zeros_like(share),where=union>0).mean(2)

def encode(x):
    o,h,l,c=(v.reshape(-1,2,12) for v in x[:,:,:4].transpose(2,0,1))
    down,up=np.minimum(o,c),np.maximum(o,c)
    mid=(down+up)*.5
    def pairs(l1,u1,l2,u2,lag):
        return np.stack((score(l1,u1,lag),score(l2,u2,lag)),axis=2).reshape(-1,4)
    return dict(cross=pairs(l,down,up,h,1),shift=pairs(l,down,up,h,3),body=pairs(down,mid,mid,up,1))

def check():
    wkcheck()
    t=np.arange(1,26)*tr.H1
    o=np.array([24*tr.H1])
    x=np.tile([8.,10.,6.,9.,1.],(25,1))
    a,ok=windows(t,x,o)
    assert a.shape==(1,24,5) and ok.all()
    assert not windows(t[1:],x[1:],o)[1].any()
    x[-1]*=17
    b,_=windows(t,x,o)
    np.testing.assert_array_equal(a,b)
    for k,v in encode(a).items():
        np.testing.assert_array_equal(v,encode(a*10)[k])
    separated=a.copy()
    separated[:,::2,:4]+=10
    np.testing.assert_array_equal(encode(a)["cross"],np.ones((1,4)))
    np.testing.assert_array_equal(encode(separated)["cross"],np.zeros((1,4)))

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    a,ok=windows(ht,hx,t-tr.DAY)
    obs=encode(a)
    m=tr.month(t)
    pred={k:q.copy() for k in ("base",*obs)}
    adjust=np.zeros(len(t),bool)
    for k in np.unique(m):
        now=int(k.astype("datetime64[s]").astype(int))
        trn=ok&(t<now-20*tr.DAY)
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
