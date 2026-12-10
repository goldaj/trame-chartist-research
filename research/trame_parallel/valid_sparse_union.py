"""Combine frozen grammar heads only where their causal closures exist."""
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar.wickchoir import summary
from research.trame_parallel.valid_sparse_ceiling import SPECS,read,tr,evaluate


def combine(q,a,b,x,z):
    return np.where(x&z,(a+b)/2,np.where(x,a,np.where(z,b,q)))


def load(ts,raw, spec):
    name,make,lag,n,count,pin=spec
    path=Path("experiments-local")/name/"a/private_predictions.npz"
    assert sha256(path.read_bytes()).hexdigest()==pin
    with np.load(path,allow_pickle=False) as d:
        t=d['t'];assert len(t)==n and np.all(t[:-1]<t[1:]) and t.max()<tr.END
        v,good=make(ts,raw,t-lag)
        h=(v['full'][:,0]>0)&d['adjustable']&good
        q=d['base'];p=d['cross'];assert h.sum()==count
        np.testing.assert_array_equal(q[~h],p[~h])
        return (t,d['y'],d['prior'],q),h,p


def main():
    np.testing.assert_allclose(combine(np.zeros(4),.2,.6,np.array([0,1,0,1],bool),
                   np.array([0,0,1,1],bool)),[0,.2,.6,.4])
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ts,raw=read("H1",f,tr.H1);out={}
    for name,i,j in (('H1',0,1),('D1',2,3)):
        u,x,a=load(ts,raw,SPECS[i]);v,z,b=load(ts,raw,SPECS[j])
        for col1,col2 in zip(u,v,strict=True):np.testing.assert_array_equal(col1,col2)
        t,y,prior,q=u
        u=x|z
        oracle=evaluate(y,q>prior,u)
        qneed=(.6-oracle['base'])/(oracle['perfect_on_active_ceiling']-oracle['base'])
        mix=combine(q,a,b,x,z)
        out[name]=dict(members=[SPECS[i][0],SPECS[j][0]],active_a=int(x.sum()),active_b=int(z.sum()),
                       both=int((x&z).sum()),oracle=oracle,min_fraction_net_weight_of_max=float(qneed),
                       results=summary(t,y,prior,dict(base=q,cross=mix,a=a,b=b)))
    print(json.dumps(out,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
