"""Technical equality of cold starts and the continuous ROUTESHAPE encoder."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.routeshape_h1_943 import parse,stream,read,tr

def end(xs):
    z=parse(xs,"adapt")
    if not z:return np.zeros(8),False
    a,b,mode,hit,s,count,p,q=z[-1];w=b-a+1
    return np.array([hit,(len(xs)-1-b)/6,w/6,mode,s,count/w,p,q]),True

def check():
    x=np.array([1,1,-1,0,1,-1,-1,1,1,1,1,-1,-1,-1,1])
    ts=np.arange(len(x))*tr.H1
    f,p,_=stream(ts,x,"adapt")
    for j in range(len(x)):
        y,z=end(x[:j+1])
        np.testing.assert_array_equal(y,f[j])
        assert z==p[j]
    x[-1]=-x[-1]
    y,_,_=stream(ts,x,"adapt")
    np.testing.assert_array_equal(f[:-1],y[:-1])

def run():
    check()
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ts,raw=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    z=ts>=stamp("2013-01-01");ts,raw=ts[z],raw[z]
    x=np.sign(raw[:,3]-raw[:,0]).astype(int)
    f,alive,_=stream(ts,x,"adapt")
    a=np.arange(stamp("2017-01-01"),tr.END,8*tr.H1)-3*tr.H1
    grid=a[:,None]-np.arange(95,-1,-1)*tr.H1
    ix=np.minimum(np.searchsorted(ts,grid),len(ts)-1)
    ok=(ts[ix]==grid).all(1)&alive[ix[:,-1]]
    ix=ix[ok];ref=f[ix[:,-1]]
    assert len(ix)>5200 and ts[ix].max()<tr.END
    rows={}
    for L in (6,12,24,48,96):
        v=np.stack([end(x[j[-L:]])[0] for j in ix])
        d=v!=ref
        rows[L]={"n_common":len(ix),"token_differs":int(d.any(1).sum()),
                 "emission_age_differs":int(d[:,1].sum()),"rule_identity_differs":int(d[:,3].sum())}
    print(json.dumps({"tested_clock_slots":len(a),"h1_sha256":tr.SOURCE,"lengths":rows,
                      "direction_labels_loaded":False},indent=2,sort_keys=True))
if __name__=="__main__":run()
