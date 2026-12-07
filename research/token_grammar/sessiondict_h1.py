"""LZ78 dictionary reset once per UTC session, not on every prediction."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

from research.token_grammar.novelphrase_h1 import parse,check as check_base
PROTOCOL="3cf691e88e9e044f8c94ca4ab5f99b65a08d36bf"

def symbols(path,n):
    s=max(float(np.median(abs(path[24-n:32-n]))),1e-14)
    v=path[-n:]
    return np.sign(v).astype(int)*(1+(abs(v)>s))

def ages(origin,shift):
    return (((origin-1-shift*tr.H1)%tr.DAY)//tr.H1+1).astype(int)

def desc(row,fixed=False):
    if fixed:
        p=[tuple(row[j:j+3]) for j in range(0,len(row)-2,3)];pend=tuple(row[len(p)*3:])
    else:
        p,pend,_=parse(row)
    if not p:return [0,0,0,0,len(pend)/24]
    last=p[-1];sgn=np.sign(sum(last));freq=np.mean([np.sign(sum(x))==sgn for x in p])
    return [len(p)/24,len(last)/24,sum(last)/(2*len(last)),freq,len(pend)/24]

def check():
    check_base()
    origin=np.arange(48)*tr.H1
    assert ages(origin,0)[[0,1,24,25]].tolist()==[24,1,24,1]
    assert ages(origin,12)[[0,12,13]].tolist()==[12,24,1]
    values=np.resize([.001,-.002,.003],60)
    a=symbols(values[0:32],3)
    b=symbols(values[1:33],4)
    np.testing.assert_array_equal(a,b[:3])
    assert parse(b)[0][:len(parse(a)[0])]==parse(a)[0]

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    a,ok=tr.take(ht,hx[:,3],t-tr.H1,tr.H1,32)
    h=ages(t-tr.H1,0); dh=ages(t-tr.H1,12)
    z=[symbols(row,m) for row,m in zip(a,h)]
    w=[symbols(row,m) for row,m in zip(a,dh)]
    rolling=[symbols(row,24) for row in a]
    marg=np.c_[np.array([[(row==k).mean() for k in (-2,-1,0,1,2)] for row in z]),h/24]
    descs={k:np.asarray([desc(row,f) for row in seq]) for k,seq,f in
           (("cross",z,False),("fixed",z,True),("shifted",w,False),("rolling",rolling,False))}
    obs={"margins":marg,**{k:np.c_[marg,x] for k,x in descs.items()}}
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1); ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for k,s in obs.items(): pred[k][ev]=tr.fit(s,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                mean_phrase_counts={k:float(v[adj,0].mean()*24) for k,v in descs.items()},
                open_origins={k:int((adj&(v[:,-1]>0)).sum()) for k,v in descs.items()},
                mean_session_age=float(h[adj].mean()), pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
