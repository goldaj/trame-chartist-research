"""Chronological closure at first coverage of the sign bigram alphabet."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.margincal_h1 import fit as logistic

PROTOCOL="de56b672696156642b4a295d2c25f2cdd7629318"

def boundary(r):
    s=np.sign(r)
    mask=np.zeros(len(r),np.int8)
    k=np.full(len(r),12)
    hit=np.zeros(len(r),bool)
    for i in range(1,18):
        j=2*(s[:,i-1]>0).astype(int)+(s[:,i]>0)
        mask|=np.where((s[:,i-1]!=0)&(s[:,i]!=0),1<<j,0).astype(np.int8)
        if i>=5:
            take=(mask==15)&~hit
            k[take]=i+1
            hit|=take
    return k,hit

def glyph(r,k):
    total=np.maximum(np.abs(r).sum(1),1e-14)
    prev=np.c_[np.zeros(len(r)),np.cumsum(r,axis=1)]
    idx=np.arange(24)[None,:]
    u=[]
    for where,n in ((idx<k[:,None],k),(idx>=k[:,None],24-k)):
        net=np.where(where,r,0).sum(1)/total
        flip=((r[:,1:]*r[:,:-1]<0)&where[:,1:]&where[:,:-1]).sum(1)/(n-1)
        w=np.c_[where[:,0],where[:,1:]|where[:,:-1],where[:,-1]]
        amp=(np.where(w,prev,-np.inf).max(1)-np.where(w,prev,np.inf).min(1))/total
        u.extend((n/24,net,flip,amp))
    return np.column_stack(u)

def check():
    a=np.array([1,1,-1,-1,1,-1]*4,float)
    b=np.r_[np.ones(12),-np.ones(12)]
    arr=np.stack([a,b])
    k,h=boundary(arr)
    np.testing.assert_array_equal(k,[6,12])
    np.testing.assert_array_equal(h,[True,False])
    np.testing.assert_array_equal(boundary(arr*500)[0],k)
    np.testing.assert_allclose(glyph(arr,k),glyph(arr*500,k))
    tick=np.arange(30)*tr.H1
    price=np.exp(np.r_[0,np.cumsum(np.resize(a/100,29))])
    first,ok=tr.take(tick,price,tick[[24]],tr.H1,24)
    price[25:]*=.2
    second,ok2=tr.take(tick,price,tick[[24]],tr.H1,24)
    assert ok.all() and ok2.all()
    np.testing.assert_array_equal(first,second)

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    a,ok=tr.take(ht,hx[:,3],t-tr.H1,tr.H1,24)
    lag,lk=tr.take(ht,hx[:,3],t-169*tr.H1,tr.H1,24)
    ok&=lk
    k,hit=boundary(a)
    k_l,hl=boundary(lag)
    obs=dict(cross=glyph(a,k),fixed=glyph(a,np.full(len(t),12)),transport=glyph(a,k_l))
    pred={k:q.copy() for k in ("base",*obs,"cross_log","fixed_log")}
    adj=np.zeros(len(t),bool)
    m=tr.month(t)
    for d in np.unique(m):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1); ev=ok&(m==d)
        if train.sum()<720 or not ev.any(): continue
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
