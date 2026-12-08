"""Observed rhythm of successive block arrivals, H1-557."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.arrivalspan_h1 import parse

PROTOCOL="5e7fecce464cc63f15d9d58af00f73011db4c5d4"
PIN="92b0f7347fd67a95fe5bb7473534b1d7194ad509c21b6f51013cbf62ab7d5560"
H=tr.H1*1000

def glyph(z):
    p=z[:,:-1]*z[:,1:]
    run=(z[:,0]!=0).astype(int);longest=run.copy()
    for i in range(1,z.shape[1]):
        run=np.where(p[:,i-1]>0,run+1,(z[:,i]!=0).astype(int))
        longest=np.maximum(longest,run)
    return np.c_[(p<0).mean(1),(p>0).mean(1),p[:,-1],longest/12]
def design(o,ts,x,he,arrival):
    assert np.all(np.diff(arrival)>=0) and np.all(np.diff(he)>0)
    limit=o*1000-H
    idx=np.searchsorted(arrival,limit,side="right")-1
    i=np.maximum(idx,12);w=i[:,None]-np.arange(12,-1,-1)
    raw=arrival[w]; h=he[w];dd=np.diff(raw,axis=1);age=limit-raw[:,-1]
    ok=(idx>=12)&(limit<=arrival[-1])&(age<=3*H)&(age>=0)
    ok&=(np.diff(h,axis=1)==1).all(1)&(dd>=0).all(1)&(dd<=3*H).all(1)
    z=np.sign(dd-np.median(dd,axis=1)[:,None])
    marg=np.c_[(z<0).mean(1),(z>0).mean(1),dd.std(1)/np.maximum(dd.mean(1),1),age/(3*H)]
    a=glyph(z);b=glyph(z[:,np.r_[0:12:2,1:12:2]])
    return dict(cross=np.c_[marg,a],rotate=np.c_[marg,b],margins=marg),ok,(a!=b).any(1)
def check():
    z=np.tile([-1,1],(1,6));assert glyph(z)[0,0]==1
    assert glyph(z[:,np.r_[0:12:2,1:12:2]])[0,0]<.1
    h=np.arange(100,134);a=np.arange(8,42)*(H//4);o=np.array([9*tr.H1])
    f,g,_=design(o,None,None,h,a);assert g.all()
    m,b,_=design(o,None,None,np.r_[h,h[-1]+1],np.r_[a,a[-1]+H]);assert b.all()
    for k in f:np.testing.assert_equal(f[k],m[k])
    assert not design(o,None,None,h[h!=119],a[h!=119])[1].any()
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
    obs,ok,zer=design(t-tr.H1,ht,hx[:,3],he,aa)
    m=tr.month(t); pred={k:q.copy() for k in ("base",*obs)}; adj=np.zeros(len(t),bool)
    for d in np.unique(m):
        now=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.H1); ev=ok&(m==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,reference_sha256=ref,arrival_sha256=PIN,
           coverage=int(ok.sum()),adjustable=int(adj.sum()),months_adjusted=len(np.unique(m[adj])),
           words_differ_from_permutation=int(zer[adj].sum()),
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
