"""A two-field novel phrase dictionary anchored inside each daily prefix."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
from research.token_grammar.novelphrase_h1 import parse,recover
PROTOCOL="87781190e3015ffb6cd85d0574f650bc860f3ed5"

def descriptor(price,key):
    p,pend,_=parse(key)
    end=len(price)-len(pend)
    length=len(p[-1])
    shift=price[end-length:end].sum()/(2*length)
    return [len(p)/16,length/16,shift,len(pend)/16]

def letter(r):
    return np.sign(r).astype(int)*(1+(abs(r)>1))

def enrich(z,w):
    return (z+2)*2+w

def check():
    check_source()
    z=np.array([1]*4)
    a=enrich(z,np.array([0,1,1,0]))
    b=enrich(z,np.array([1,1,0,0]))
    assert sorted(a)==sorted(b) and parse(a)[0]!=parse(b)[0]
    p,pend,em=parse(a)
    assert recover(em,pend)==tuple(a)
    assert parse(np.r_[a,0,1])[0][:len(p)]==p

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    r,v,ok=source(ht,hx,t-tr.DAY)
    idx=np.random.default_rng(20261207).permutation(16)
    z=letter(r); hi=(v>1).astype(int)
    marg=np.c_[np.column_stack([(z==k).mean(1) for k in (-2,-1,0,1,2)]),hi.mean(1)]
    fields={"cross":enrich(z,hi),"price":z,"placebo":enrich(z,hi[:,idx])}
    desc={k:np.asarray([descriptor(a,b) for a,b in zip(z,x)]) for k,x in fields.items()}
    obs={"margins":marg,**{k:np.c_[marg,x] for k,x in desc.items()}}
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
      mean_unique_closed_phrases={k:float(v[adj,0].mean()*16) for k,v in desc.items()},
      mean_last_phrase_length={k:float(v[adj,1].mean()*16) for k,v in desc.items()},
      open_origins={k:int((adj&(v[:,-1]>0)).sum()) for k,v in desc.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
