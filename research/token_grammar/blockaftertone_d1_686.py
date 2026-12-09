"""D1-686: pair block gaps with strictly earlier price signs."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.arrivalspan_h1 import parse


from research.token_grammar.creditstate_d1 import apply
PROTOCOL="b850bda9f50a8b9939e93c61d193c45253be2182"
PIN="92b0f7347fd67a95fe5bb7473534b1d7194ad509c21b6f51013cbf62ab7d5560"
H=tr.H1*1000
def prices(ms,pc,events):
    i=np.searchsorted(ms,events,side="left")-1;j=np.maximum(i,1)
    ok=(i>=1)&(events-ms[j]>0)&(events-ms[j]<=H)&(ms[j]-ms[j-1]==H)
    return np.sign(np.round(np.log(pc[j]/pc[j-1]),12)),ok
def design(o,he,arrival,ht,hx):
    assert np.all(np.diff(arrival)>=0) and np.all(np.diff(he)>0)
    limit=o*1000-H;idx=np.searchsorted(arrival,limit,side="right")-1
    i=np.maximum(idx,48);w=i[:,None]-np.arange(48,-1,-1)
    raw=arrival[w];heights=he[w];dd=np.diff(raw,axis=1);age=limit-raw[:,-1]
    ok=(idx>=48)&(limit<=arrival[-1])&(age<=3*H)&(age>=0)
    ok&=(np.diff(heights,axis=1)==1).all(1)&(dd>=0).all(1)&(dd<=3*H).all(1)
    p,v=prices(ht*1000,hx,raw[:,1:]);ok&=v.all(1)
    g=2*(dd>np.median(dd,axis=1,keepdims=True)).astype(int)-1
    block=lambda x:x.reshape(-1,4,12).mean(2)
    m=np.c_[age/(3*H),dd.mean(1)/(3*H),block(p),block(g)]
    return dict(cross=np.c_[m,block(p*g)],rotated=np.c_[m,block(p*np.roll(g,11,axis=1))],margins=m),ok,heights[:,-1]//2016
def check():
    ms=np.arange(100)*H;x=np.exp(np.sin(np.arange(100)/3))
    ts=ms[[25,27]]
    p,ok=prices(ms,x,ts);assert ok.all()
    xx=x.copy();xx[27:]*=2
    np.testing.assert_equal(prices(ms,xx,ts)[0],p)
    assert not prices(np.delete(ms,26),np.delete(x,26),ts)[1][-1]
    h=np.arange(2000,2120);a=10*H+np.arange(1,121)*(H//4);o=np.array([28*tr.H1,29*tr.H1])
    f,g,k=design(o,h,a,ms//1000,x);assert g.all()
    future=x.copy();future[28:]*=2
    m,b,j=design(o,np.r_[h,h[-1]+1],np.r_[a,a[-1]+H],ms//1000,future);assert b.all()
    np.testing.assert_equal(k,j)
    for k in f:np.testing.assert_equal(f[k],m[k])
    assert not design(o,h[h!=2040],a[h!=2040],ms//1000,x)[1].all()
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
    obs,ok,group=design(t-tr.DAY,he,aa,ht,hx[:,3])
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
           reordered_rows=int(np.any(obs["cross"][adj,10:]!=obs["rotated"][adj,10:],axis=1).sum()),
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

