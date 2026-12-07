"""Reflected debit accounts as causal clause boundaries."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="b234cf6ae90484ee0b86da9d996eda4e14af07a8"
TH=2.5
DEBIT=.25

def parser(r,carry):
    pos=neg=0.;ends=[];sign=0;length=0
    for i,x in enumerate(r,1):
        pos=max(0.,pos+x-DEBIT);neg=max(0.,neg-x-DEBIT)
        if max(pos,neg)<TH: continue
        length=i-(ends[-1] if ends else 0);ends.append(i)
        sign=1 if pos>=neg else -1
        pos=max(0,pos-TH) if carry and sign>0 else 0.
        neg=max(0,neg-TH) if carry and sign<0 else 0.
    age=len(r)-(ends[-1] if ends else 0)
    return np.array([len(ends)/16,sign,length/16,
                     np.clip((pos-neg)/TH,-1,1),min((pos+neg)/TH,2),age/16]),ends

def same_cuts(r,ends):
    length=ends[-1]-(ends[-2] if len(ends)>1 else 0) if ends else 0
    boundary=ends[-1] if ends else 0
    tail=r[boundary:]
    sg=np.sign(sum(r[boundary-length:boundary])) if length else 0
    return np.array([len(ends)/16,sg,length/16,np.clip(sum(tail)/TH,-1,1),
                     min(sum(abs(tail))/TH,2),len(tail)/16])

def check():
    check_source()
    a=np.array([2.,2.,-2.,-2.,.5,.5]); b=a[[0,2,1,3,4,5]]
    assert sorted(a)==sorted(b) and parser(a,True)[1]!=parser(b,True)[1]
    c=np.array([4.,1.5,0.])
    assert parser(c,True)[1]==[1,2] and parser(c,False)[1]==[1]
    x,ends=parser(c,True); y=same_cuts(c,ends)
    np.testing.assert_array_equal(x[[0,2,5]],y[[0,2,5]])
    d=np.r_[c,[3.,3.]]
    assert parser(d,True)[1][:len(ends)]==ends

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    rows=[parser(a,True) for a in r]
    x=np.array([f for f,_ in rows]);f=np.array([parser(a,False)[0] for a in r])
    w=np.array([same_cuts(a,edges) for a,(_,edges) in zip(r,rows)])
    np.testing.assert_array_equal(x[:,[0,2,5]],w[:,[0,2,5]])
    marg=np.c_[np.clip(r.sum(1),-12,12)/12,np.clip(abs(r).mean(1),0,4)/4,
               np.clip(r[:,-1],-4,4)/4]
    obs=dict(cross=np.c_[marg,x],reset=np.c_[marg,f],samecuts=np.c_[marg,w],margins=marg)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY); ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for k,s in obs.items(): pred[k][ev]=tr.fit(s,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      mean_clauses={k:float(ar[adj,0].mean()*16) for k,ar in (("cross",x),("reset",f),("samecuts",w))},
      open_origins={k:int((adj&(ar[:,5]>0)).sum()) for k,ar in (("cross",x),("reset",f),("samecuts",w))},
      different_frontiers=int(sum(len(rows[i][1])!=len(other) or rows[i][1]!=other for i,other in ((i,parser(r[i],False)[1]) for i in np.flatnonzero(adj)))),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
