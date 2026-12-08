"""Observed rhythm of successive block arrivals, H1-557."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.arrivalspan_h1 import parse

from research.token_grammar.cancelwall_h1 import source
PROTOCOL="6cb938385b4047386828df0ee680a6c23836a4df"
PIN="92b0f7347fd67a95fe5bb7473534b1d7194ad509c21b6f51013cbf62ab7d5560"
H=tr.H1*1000
def glyph(s,w,b):
    hi=(s>0)&(w>0)
    return np.c_[hi.mean(1),((s<0)&(w<0)).mean(1),(s*w<0).mean(1),(b*hi).mean(1)]
def blockcounts(end,he,a):
    assert (np.diff(a)>=0).all() and (np.diff(he)>0).all()
    edges=end[:,None]*1000-np.arange(8,-1,-1)[None,:]*H
    idx=np.searchsorted(a,edges,side="right")-1
    safe=np.maximum(idx,0)
    ok=(idx[:,0]>=0)&(edges[:,-1]<=a[-1])
    ok&=(he[safe[:,-1]]-he[safe[:,0]])==(idx[:,-1]-idx[:,0])
    return np.diff(idx,axis=1),ok
def design(o,ts,x,he,arrival):
    end=o-tr.H1
    a,good=source(ts,x,end)
    c,ok=blockcounts(end,he,arrival);ok&=good
    mx=np.round(a[:,8:,1]-a[:,8:,2],12);body=np.sign(np.round(a[:,8:,3]-a[:,8:,0],12))
    s=np.sign(mx-np.median(mx,axis=1)[:,None])
    w=np.sign(c-np.median(c,axis=1)[:,None])
    marg=np.c_[s.mean(1),w.mean(1),(s!=0).mean(1),(w!=0).mean(1),body.mean(1),(body*(s>0)).mean(1)]
    rot=np.roll(w,3,axis=1);np.testing.assert_equal(np.sort(w,axis=1),np.sort(rot,axis=1))
    v=glyph(s,w,body);u=glyph(s,rot,body)
    return dict(cross=np.c_[marg,v],rotate=np.c_[marg,u],margins=marg),ok,(v!=u).any(1)
def check():
    s=np.array([[1]*4+[-1]*4]); w=s.copy(); b=np.ones_like(s)
    assert glyph(s,w,b)[0,0]==.5 and glyph(s,np.roll(w,3,axis=1),b)[0,0]<.5
    h=np.arange(100,134);a=np.arange(8,42)*(H//4);t=np.array([10*tr.H1])
    f,g=blockcounts(t,h,a);assert g.all()
    m,z=blockcounts(t,np.r_[h,h[-1]+1],np.r_[a,a[-1]+H]);assert z.all()
    np.testing.assert_equal(f,m)
    k=h!=119;assert not blockcounts(t,h[k],a[k])[1].any()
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
    obs,ok,zer=design(t-tr.H1,ht,hx,he,aa)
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
    print(json.dumps(r,indent=2))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--cache",type=Path,required=True)
    a=p.parse_args()
    run(a.out,a.cache)
