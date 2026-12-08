"""H1-586: response of observed block rhythm relative to difficulty phase."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.arrivalspan_h1 import parse

from research.token_grammar.creditstate_d1 import apply
PROTOCOL="d54f424519da408c42affbe718dc98cc30066e19"
PIN="92b0f7347fd67a95fe5bb7473534b1d7194ad509c21b6f51013cbf62ab7d5560"
H=tr.H1*1000
def design(o,he,arrival):
    assert np.all(np.diff(arrival)>=0) and np.all(np.diff(he)>0)
    limit=o*1000-H
    idx=np.searchsorted(arrival,limit,side="right")-1
    i=np.maximum(idx,12);w=i[:,None]-np.arange(12,-1,-1)
    raw=arrival[w]; h=he[w];dd=np.diff(raw,axis=1);age=limit-raw[:,-1]
    ok=(idx>=12)&(limit<=arrival[-1])&(age<=3*H)&(age>=0)
    ok&=(np.diff(h,axis=1)==1).all(1)&(dd>=0).all(1)&(dd<=3*H).all(1)
    v=(h[:,-1]%2016)/2016; k=h[:,-1]//2016
    m4=dd[:,-4:].mean(1);m8=dd[:,:8].mean(1)
    z=(m4-m8)/np.maximum(m4+m8,1)
    x=2*np.pi*v; a,b=np.sin(x),np.cos(x)
    m=np.c_[a,b,z,age/(3*H)]
    c=np.c_[np.sin(x+np.pi/2)*z,np.cos(x+np.pi)*z]
    np.testing.assert_allclose(c[:,0],b*z,atol=2e-15)
    np.testing.assert_allclose(c[:,1],-b*z,atol=2e-15)
    return dict(cross=np.c_[m,a*z,b*z],rotate=np.c_[m,c],margins=m),ok,k
def check():
    h=np.arange(2000,2034);a=np.arange(8,42)*(H//4);o=np.array([6*tr.H1,7*tr.H1])
    f,g,k=design(o,h,a);assert g.all()
    np.testing.assert_equal(k,[0,1])
    m,b,j=design(o,np.r_[h,h[-1]+1],np.r_[a,a[-1]+H]);assert b.all()
    np.testing.assert_equal(k,j)
    for k in f:np.testing.assert_equal(f[k],m[k])
    assert not design(o,h[h!=2010],a[h!=2010])[1].all()
def run(out,cache):
    check()
    raw=cache.read_bytes(); assert sha256(raw).hexdigest()==PIN
    log,ambiguous=parse(raw); assert not ambiguous and len(log)==72693
    he=np.array(sorted(log)); aa=np.array([log[h] for h in he])
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    obs,ok,group=design(t-tr.H1,he,aa)
    m=tr.month(t); pred={k:q.copy() for k in ("base",*obs)}; adj=np.zeros(len(t),bool)
    for d in np.unique(m):
        now=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.H1); ev=ok&(m==d)
        if train.sum()<720 or len(np.unique(group[train]))<6 or not ev.any(): continue
        adj|=ev
        for key,z in obs.items(): pred[key][ev]=apply(z,q,y,group,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,reference_sha256=ref,arrival_sha256=PIN,
           coverage=int(ok.sum()),adjustable=int(adj.sum()),months_adjusted=len(np.unique(m[adj])),
           epochs_adjusted=len(np.unique(group[adj])),duplicate_witness_columns=True,
           decisions_vs_shifted=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
           decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
           pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:z[adj] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
    print(json.dumps(r["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--cache",type=Path,required=True)
    a=p.parse_args()
    run(a.out,a.cache)
