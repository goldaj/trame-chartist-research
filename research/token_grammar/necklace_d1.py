"""Compare cyclic-word canonicalisation, time reversal and recoverable phase."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="e9259f8e5b29d3c50116c3c189fb538afcc97904"
POW=1<<np.arange(7,-1,-1)
def words(s):
    u=np.stack([np.roll(s,-k,axis=1)@POW for k in range(8)],axis=1)
    rev=np.stack([np.roll(s[:,::-1],-k,axis=1)@POW for k in range(8)],axis=1)
    return u[:,0],u.min(1),u.argmin(1),np.minimum(u.min(1),rev.min(1))
def vocab():
    return [np.unique(v) for v in words((np.arange(256)[:,None]&POW)!=0)]
def encode(v,alphabet):
    i=np.searchsorted(alphabet,v)
    np.testing.assert_equal(alphabet[i],v)
    return np.eye(len(alphabet))[i]
def check():
    check_source();raw=np.arange(256);bits=(raw[:,None]&POW)!=0
    d,c,ph,cr=words(bits)
    assert len(set(c))==36 and len(set(cr))==30
    np.testing.assert_equal(c,words(np.roll(bits,1,axis=1))[1])
    assert np.any(c!=words(bits[:,::-1])[1])
    for p in range(8):
        mask=ph==p
        np.testing.assert_equal(np.roll((c[mask,None]&POW)!=0,p,axis=1)@POW,d[mask])
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    s=np.sign(r);w=words(r.reshape(-1,8,2).sum(2)>0);vocabularies=vocab()
    raw,neck,phase,brace=[encode(a,b) for a,b in zip(w,vocabularies)]
    m=np.c_[s.mean(1),s[:,-1],np.clip(abs(r).mean(1),0,4)/4,np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,neck],phase=np.c_[m,neck,phase],bracelet=np.c_[m,brace],
             raw=np.c_[m,raw],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t);unseen={k:0 for k in ("necklace","raw","bracelet")}
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,z in obs.items(): pred[kn][ev]=tr.fit(z,q,y,train,ev)
        for k,j in (("necklace",1),("raw",0),("bracelet",3)):
            unseen[k]+=int((~np.isin(w[j][ev],w[j][train])).sum())
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      alphabet_possible=dict(zip(("raw","necklace","phase","bracelet"),map(len,vocabularies))),
      alphabet_observed={k:int(np.unique(z[ok]).size) for k,z in zip(("raw","necklace","phase","bracelet"),w)},
      unseen_training_origins=unseen,pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
