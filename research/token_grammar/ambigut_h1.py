"""Average two fully causal analyses of a completed window."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.factortoken_h1 import bits

PROTOCOL="398bd4c685704b1e1bd922a7bd89bbfb0d91d489"

def boundaries(a):
    s=np.sign(np.round(np.cumsum(a-a.mean(1,keepdims=True),axis=1),12))
    x=s[:,2:7]; y=s[:,3:8]
    hit=(x!=0)&(x*y<=0)
    return (np.where(hit.any(1),4+hit.argmax(1),6),
            np.where(hit.any(1),8-hit[:,::-1].argmax(1),6))

def features(a,k):
    total=np.maximum(np.abs(a).sum(1),1e-14)
    prev=np.c_[np.zeros(len(a)),np.cumsum(a,axis=1)]
    idx=np.arange(12)[None,:]
    field=[]
    for keep,n in ((idx<k[:,None],k),(idx>=k[:,None],12-k)):
        net=np.where(keep,a,0).sum(1)/total
        flip=((a[:,1:]*a[:,:-1]<0)&keep[:,1:]&keep[:,:-1]).sum(1)/(n-1)
        w=np.c_[keep[:,0],keep[:,1:]|keep[:,:-1],keep[:,-1]]
        amp=(np.where(w,prev,-np.inf).max(1)-np.where(w,prev,np.inf).min(1))/total
        field.extend((n/12,net,amp,flip))
    return np.column_stack(field)

def check():
    x=np.array([[0,1,1,3,-2,-1,2,2,2,1,1,1,0],
                [0,1,1,1,0,-1,-1,-1,-1,-1,-1,-1,0],
                [0,1,1,1,1,1,1,1,1,1,1,1,0]],float)
    r=np.diff(x,axis=1)
    k,j=boundaries(r)
    np.testing.assert_array_equal(k,[4,4,6]); np.testing.assert_array_equal(j,[6,4,6])
    np.testing.assert_array_equal(boundaries(r*2),[k,j])
    np.testing.assert_array_equal(features(r,k),features(r*2,k))
    tr.check()

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    o=t-tr.H1
    r,ok=tr.take(ht,hx[:,3],o,tr.H1,12)
    old,lk=tr.take(ht,hx[:,3],o-7*tr.DAY,tr.H1,12)
    ok&=lk
    k,j=boundaries(r)
    l,h=boundaries(old)
    maps=dict(early=features(r,k),late=features(r,j),fixed_a=features(r,np.full(len(t),5)),
              fixed_b=features(r,np.full(len(t),7)),stale_a=features(r,l),stale_b=features(r,h))
    pred={key:q.copy() for key in ("base","early","late","cross","fixed","transport")}
    adj=np.zeros(len(t),bool)
    mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1); ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        ph={key:tr.fit(z,q,y,train,ev) for key,z in maps.items()}
        pred["early"][ev]=ph["early"];pred["late"][ev]=ph["late"]
        pred["cross"][ev]=.5*(ph["early"]+ph["late"])
        pred["fixed"][ev]=.5*(ph["fixed_a"]+ph["fixed_b"])
        pred["transport"][ev]=.5*(ph["stale_a"]+ph["stale_b"])
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    s=adj&(k!=j)
    correct=(q>p)==y
    repair={key:[int((~correct&((v>p)==y)).sum()),int((correct&((v>p)!=y)).sum())] for key,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                boundary_counts={key:np.bincount(z[adj],minlength=9)[4:9].tolist() for key,z in (("early",k),("late",j),("stale_a",l),("stale_b",h))},
                mean_cut_separation=float((j[adj]-k[adj]).mean()),repair=repair,
                logscore_bits={key:bits(y,v) for key,v in pred.items()},
                pooled=summary(t,y,p,pred),ambiguous=summary(t[s],y[s],p[s],{key:v[s] for key,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,ambiguous=s,**pred)
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
