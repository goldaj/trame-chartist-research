"""Detect rare four-letter words composed of supported trigrams."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="2e3e25c512a1d1d7b4d331acd02feb5521699020"
SEED=20261208

def words(s):
    return sum(s[:,j:s.shape[1]-3+j]*6**(3-j) for j in range(4))

def counts(w,mask):
    z=w[mask].ravel()
    return tuple(np.bincount(k,minlength=n) for k,n in
                 ((z,1296),(z//6,216),(z%216,216)))

def encode(w,counts_,r):
    full,pre,suf=counts_
    rare=full[w]<=1
    composed=rare&(pre[w//6]>=20)&(suf[w%216]>=20)
    signed=np.where(r[:,3:]>0,1,-1)
    def pack(a):
        return np.c_[a.mean(1),(a*signed).mean(1)]
    return pack(composed),pack(rare),composed,rare

def check():
    check_source()
    assert words(np.array([[0,1,2]])).shape==(1,0)
    assert words(np.array([[0,1,2,3]])).item()==51
    motif=np.array([[51],[50],[51+216],[1295]])
    train=np.array([True,True,True,False])
    w=np.repeat(motif,[1,20,20,1],axis=0)
    m=np.repeat(train,[1,20,20,1])
    c=counts(w,m)
    a,rr,hit,_=encode(w,c,np.zeros((len(w),4)))
    assert hit[0,0] and not hit[1,0] and not hit[-1,0] and rr[-1,0]==1
    w[-1,0]=51
    assert all(np.array_equal(i,j) for i,j in zip(c,counts(w,m)))

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1); r,v,ok=source(ht,hx,t-tr.DAY)
    def grammar(v_):
        return words((r>0).astype(int)*3+(v_>=.75)+(v_>1.25).astype(int))
    ii=np.r_[np.random.default_rng(SEED).permutation(15),15]
    actual,shuffled=grammar(v),grammar(v[:,ii])
    margins=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1),0,4)/4,
                  np.clip(v.mean(1),0,4)/4]
    pred={k:q.copy() for k in ("base","cross","raw_rare","shuffled","margins")}
    adj=np.zeros(len(t),bool);mo=tr.month(t); totals={}
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        c,f,zc,zf=encode(actual,counts(actual,train),r)
        w,_,zw,_=encode(shuffled,counts(shuffled,train),r)
        for k,z in (("typed",zc),("plain",zf),("shuffled",zw)):
            totals[k]=totals.get(k,0)+int(z[ev].sum())
        for k,u in dict(cross=np.c_[margins,c],raw_rare=np.c_[margins,f],
                        shuffled=np.c_[margins,w],margins=margins).items():
            pred[k][ev]=tr.fit(u,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v_[~adj],q[~adj]) for v_ in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      words=int(adj.sum())*actual.shape[1],rare_words=totals,pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
