"""Align prior complete UTC-day ordinal corridors by their hour group."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.wickveto_d1 import gather

PROTOCOL="229561c0981a7b996664824f584b990493d680e4"

def word(a):
    assert a.shape[1:]==(24,5)
    b=a.reshape(-1,4,6,5)
    lo=b[:,:,:,2].min(2); hi=b[:,:,:,1].max(2)
    norm=np.maximum(np.log(hi.max(1)/lo.min(1)),1e-14)
    anchor=a[:,0,0,None]
    return np.round(np.stack((np.log(lo/anchor)/norm[:,None],np.log(hi/anchor)/norm[:,None]),2),12)

def margins(a):
    return np.c_[a.mean(2),np.diff(a,axis=2)[:,:,0]]

def cross(a,b):
    low=np.minimum(a[:,:,0],b[:,:,0])
    high=np.maximum(a[:,:,1],b[:,:,1])
    top=np.minimum(a[:,:,1],b[:,:,1])
    bottom=np.maximum(a[:,:,0],b[:,:,0])
    area=np.maximum(top-bottom,0)/np.maximum(high-low,1e-14)
    direction=np.sign(a.mean(2)-b.mean(2))
    return np.c_[area,area*direction]

def check():
    a=np.array([[[0,1],[1,2],[2,3],[3,4]]],float)
    b=np.roll(a,2,axis=1)
    np.testing.assert_array_equal(np.sort(margins(a)),np.sort(margins(b)))
    assert np.all(cross(a,a)[0,:4]==1) and not cross(a,b).any()
    ht=np.arange(28)*tr.H1
    x=np.repeat([[3.,5.,1.,4.,2.]],28,axis=0)
    x[12:22,1]*=1.2
    p,pk=gather(ht,x,ht[[24]])
    x[25:]*=.2
    q,qk=gather(ht,x*3,ht[[24]])
    assert pk.all() and qk.all()
    np.testing.assert_array_equal(word(p),word(q))

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    a,ok=gather(ht,hx,t-tr.DAY)
    b,bk=gather(ht,hx,t-2*tr.DAY)
    ok&=bk
    a,b=word(a),word(b)
    m=np.c_[margins(a),margins(b)]
    c=cross(a,b);r=cross(a,np.roll(b,2,axis=1))
    modes=dict(marginal=m,cross=np.c_[m,c],rotation=np.c_[m,r])
    pred={k:q.copy() for k in ("base",*modes)}
    adj=np.zeros(len(t),bool)
    mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY); ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for key,z in modes.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    correct=(q>p)==y
    repair={key:[int((~correct&((v>p)==y)).sum()),int((correct&((v>p)!=y)).sum())] for key,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                iou_mean=float(c[adj,:4].mean()),rotated_iou_mean=float(r[adj,:4].mean()),repairs_damages=repair,
                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{key:v[adj] for key,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
