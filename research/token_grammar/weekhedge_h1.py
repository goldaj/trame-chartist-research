"""Chronological recent-loss weighting of seven existing family forecasts."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary

PROTOCOL="551171a57f02a13b6a75b220d8e614562e95a84c"
PIN="56d8e63dd10294e440a67c094a70204201403bbb3f2f72825cc8c9be9260a1a9"
F=("rythme","marches","macro","chaine","multiechelle","geometrie","decoupage_modeles")

def combine(t,y,q,x,usable,width=168,gap=20):
    n=len(t)
    losses=(x-y[:,None])**2
    acc=np.r_[np.zeros((1,x.shape[1])),np.cumsum(losses,axis=0)]
    mask=np.r_[0,np.cumsum(usable)]
    i=np.arange(n)
    def lag(s):
        last=np.maximum(i-gap-s,0);prev=np.maximum(last-width+1,0)
        z=(acc[last+1]-acc[prev])/width
        z=-32*(z-z.min(1,keepdims=True))
        w=np.exp(z);w/=w.sum(1,keepdims=True)
        allowed=(i-gap-s>=width-1)&((mask[last+1]-mask[prev])==width)&(t[i]-t[last]==(gap+s)*tr.H1)&(t[last]-t[prev]==(width-1)*tr.H1)
        return w,allowed
    a,aa=lag(0); b,bb=lag(width)
    ok=aa&bb&usable
    p={"base":q.copy(),"cross":np.where(ok,(x*a).sum(1),q),
       "uniform":np.where(ok,x.mean(1),q),"stale":np.where(ok,(x*b).sum(1),q)}
    return p,ok,a

def check():
    tr.check()
    rng=np.random.default_rng(20261207)
    t=np.arange(80)*tr.H1;y=np.arange(80)%2
    z=rng.uniform(size=(80,2));base=np.full(80,.5)
    m=np.ones(80,dtype=bool)
    p,ok,w=combine(t,y,base,z,m,8,2)
    assert np.flatnonzero(ok)[0]==17
    y[41:]=1-y[41:]
    u,_,_=combine(t,y,base,z,m,8,2)
    for k in p:np.testing.assert_array_equal(p[k][:43],u[k][:43])
    a,b,_=combine(t,y,base,np.repeat(z[:,:1],2,axis=1),m,8,2)
    np.testing.assert_array_equal(a["cross"],a["uniform"])
    assert np.allclose(w.sum(1),1)
    m[30]=False
    assert not combine(t,y,base,z,m,8,2)[1][32:48].any()

def run(src,out):
    check();assert sha256(src.read_bytes()).hexdigest()==PIN
    with np.load(src,allow_pickle=False) as d:
        t,y,p,q,ok=(d[k] for k in ("t","y","prior","base","adjustable"))
        x=np.column_stack([d[k] for k in F])
    assert len(t)==43800 and t.max()<tr.END and np.all(np.diff(t)>0)
    pred,eligible,w=combine(t,y,q,x,ok)
    assert eligible.any()
    z=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           inputs_sha256=PIN,adjustable=int(eligible.sum()),weights_mean=dict(zip(F,w[eligible].mean(0))),
           pooled=summary(t,y,p,pred),matched=summary(t[eligible],y[eligible],p[eligible],
                                      {k:v[eligible] for k,v in pred.items()}))
    out.mkdir(exist_ok=True,parents=True)
    (out/"metrics.json").write_text(json.dumps(z,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=eligible,**pred)
    print(json.dumps(z["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--source",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.source,a.out)
