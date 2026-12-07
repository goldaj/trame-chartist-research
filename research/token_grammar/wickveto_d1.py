"""Segment completed hours at a wick/body contradiction."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.margincal_h1 import fit as logistic

PROTOCOL="ae65c457921bb0d2297a036d406802878b31601d"

def ratio(a,b):
    return np.divide(a,b,out=np.zeros_like(a,dtype=float),where=b>0)

def state(x):
    o,h,l,c,_=np.moveaxis(x,-1,0)
    return (np.round(ratio(c-o,h-l),12),
            np.round(ratio(np.minimum(o,c)-l-(h-np.maximum(o,c)),h-l),12),
            np.log(c/o))

def boundary(b,w):
    first=np.cumsum(b*w<0,axis=1)[:,5:18]>=3
    return np.where(first.any(1),6+first.argmax(1),12),first.any(1)

def glyph(b,w,r,k):
    total=np.abs(r).sum(1)
    first=np.arange(24)[None,:]<k[:,None]
    u=[]
    for keep,n in ((first,k),(~first,24-k)):
        sums=lambda a: np.where(keep,a,0).sum(1)
        u.extend((n/24,ratio(sums(r),total),sums(b)/n,sums(w)/n,sums(b*w<0)/n))
    return np.column_stack(u)

def gather(t,x,origin):
    wanted=origin[:,None]-np.arange(23,-1,-1)*tr.H1
    j=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return x[j],(t[j]==wanted).all(1)

def check():
    a=np.ones((2,24))
    w=np.ones_like(a)
    w[0,[0,1,2]]=-1; w[1,[8,10,14]]=-1
    np.testing.assert_array_equal(np.sort(w,axis=1)[0],np.sort(w,axis=1)[1])
    np.testing.assert_array_equal(boundary(a,w)[0],[6,15])
    t=np.arange(30)*tr.H1
    bars=np.repeat([[3.,5.,1.,4.,2.]],30,axis=0)
    bars[2:4]=[2,5,1,3,2]
    first,ok=gather(t,bars,t[[24]])
    bars[25:]*=.2
    second,ok2=gather(t,bars,t[[24]])
    assert ok.all() and ok2.all()
    np.testing.assert_allclose(state(first),state(second*25),atol=1e-12)

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    a,ok=gather(ht,hx,t-tr.DAY)
    lag,lk=gather(ht,hx,t-8*tr.DAY)
    ok&=lk
    b,w,r=state(a)
    k,hit=boundary(b,w)
    b2,w2,_=state(lag)
    k_l,hl=boundary(b2,w2)
    obs=dict(cross=glyph(b,w,r,k),fixed=glyph(b,w,r,np.full(len(t),12)),transport=glyph(b,w,r,k_l))
    pred={k:q.copy() for k in ("base",*obs,"cross_log","fixed_log")}
    adj=np.zeros(len(t),bool)
    m=tr.month(t)
    for d in np.unique(m):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY); ev=ok&(m==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for key,z in obs.items():
            pred[key][ev]=tr.fit(z,q,y,train,ev)
            if key!="transport":
                pred[key+"_log"][ev]=logistic(z,q,p,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    correct=(q>p)==y
    repair={key:[int((~correct&((v>p)==y)).sum()),int((correct&((v>p)!=y)).sum())] for key,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                completed=int((hit&adj).sum()),transport_completed=int((hl&adj).sum()),
                boundary_counts=np.bincount(k[adj],minlength=25)[6:19].tolist(),
                transport_counts=np.bincount(k_l[adj],minlength=25)[6:19].tolist(),
                repairs_damages=repair,
                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{key:v[adj] for key,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    main(p.parse_args().out)
