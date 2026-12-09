"""D1-665: right-censored inter-block waiting on one observer timeline."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.arrivalspan_h1 import parse
from research.token_grammar.cancelwall_h1 import source

from research.token_grammar.creditstate_d1 import apply
PROTOCOL="25c9c0b57520f81200676d009f2030c4a49f472b"
PIN="92b0f7347fd67a95fe5bb7473534b1d7194ad509c21b6f51013cbf62ab7d5560"
H=tr.H1*1000
def duration(dd,a):
    live=dd>=a[:,None];k=live.sum(1)
    exc=np.maximum(dd-a[:,None],0).sum(1)/np.maximum(k,1)/(3*H)
    return np.c_[(k+1)/50,exc]
def design(o,he,arrival,s):
    assert np.all(np.diff(arrival)>=0) and np.all(np.diff(he)>0)
    limit=o*1000-H;idx=np.searchsorted(arrival,limit,side="right")-1
    i=np.maximum(idx,48);w=i[:,None]-np.arange(48,-1,-1)
    raw=arrival[w]; h=he[w];dd=np.diff(raw,axis=1);age=limit-raw[:,-1]
    ok=(idx>=48)&(limit<=arrival[-1])&(age<=3*H)&(age>=0)
    ok&=(np.diff(h,axis=1)==1).all(1)&(dd>=0).all(1)&(dd<=3*H).all(1)
    group=h[:,-1]//2016
    m=np.c_[age/(3*H),dd.mean(1)/(3*H),
            (dd[:,24:]>np.median(dd[:,:24],axis=1)[:,None]).mean(1),s]
    a=duration(dd,age);b=duration(dd,dd[:,-1])
    return dict(cross=np.c_[m,a,a*s[:,None]],rotated=np.c_[m,b,b*s[:,None]],margins=m),ok,group
def check():
    w=np.repeat(np.arange(1,49)[None,:],2,axis=0)*H//60
    a=np.array([H//2,2*H]);p=duration(w,a)
    np.testing.assert_equal(p[:,0],[20/50,1/50]);assert p[0,1]>0 and p[1,1]==0
    h=np.arange(2000,2120);a=np.arange(1,121)*(H//4);o=np.array([18*tr.H1,19*tr.H1]);s=np.array([1.,-1.])
    f,g,k=design(o,h,a,s);assert g.all()
    m,b,j=design(o,np.r_[h,h[-1]+1],np.r_[a,a[-1]+H],s);assert b.all()
    np.testing.assert_equal(k,j)
    for k in f:np.testing.assert_equal(f[k],m[k])
    assert not design(o,h[h!=2040],a[h!=2040],s)[1].all()
def run(out,cache):
    check()
    raw=cache.read_bytes(); assert sha256(raw).hexdigest()==PIN
    log,ambiguous=parse(raw); assert not ambiguous and len(log)==72693
    he=np.array(sorted(log)); aa=np.array([log[h] for h in he])
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    x,priceok=source(ht,hx,t-tr.DAY-2*tr.H1);s=np.sign(np.round(x[:,-1,3]-x[:,-1,0],12))
    obs,ok,group=design(t-tr.DAY,he,aa,s);ok&=priceok
    m=tr.month(t); pred={k:q.copy() for k in ("base",*obs)}; adj=np.zeros(len(t),bool)
    for d in np.unique(m):
        now=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.DAY); ev=ok&(m==d)
        if train.sum()<90 or len(np.unique(group[train]))<6 or not ev.any(): continue
        adj|=ev
        for key,z in obs.items(): pred[key][ev]=apply(z,q,y,group,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,reference_sha256=ref,arrival_sha256=PIN,
           coverage=int(ok.sum()),adjustable=int(adj.sum()),months_adjusted=len(np.unique(m[adj])),
           epochs_adjusted=len(np.unique(group[adj])),
           reordered_rows=int(np.any(obs["cross"][adj,4:]!=obs["rotated"][adj,4:],axis=1).sum()),
           decisions_vs_shifted=int(((pred["cross"]>p)!=(pred["rotated"]>p)).sum()),
           repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
           pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:z[adj] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--cache",type=Path,required=True)
    a=p.parse_args()
    run(a.out,a.cache)
