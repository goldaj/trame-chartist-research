"""Transfer closed sign-word syntax across candle surface types."""
from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.priceecho_h1 import source,check as check_source
from research.token_grammar.wickchoir import read,summary
P="4ba3b86835f01c6a365242b19357146008b74eb1"
SEED=20261208
def parse(x):
    sign=np.sign(x);age=np.ones(len(x),int)
    n=np.zeros(len(x),int);last=n.copy();a=x[:,0].copy();b=abs(a)
    for j in range(1,x.shape[1]):
        cut=sign[:,j]!=sign[:,j-1];n+=cut
        last=np.where(cut,a/np.maximum(b,1e-14),last)
        age=np.where(cut,1,age+1)
        a=np.where(cut,x[:,j],a+x[:,j]);b=np.where(cut,abs(x[:,j]),b+abs(x[:,j]))
    return np.c_[n/16,age/16,np.sign(last),last],2*(sign[:,-1].astype(int)+1)+age%2
def grammar(a):
    op,hi,lo,cl=np.moveaxis(a,-1,0);r=np.round(cl-op,12)
    strength=np.clip(abs(r)/np.maximum(hi-lo,1e-14),0,1)
    return r,strength[:,-1]>=.5,np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),strength.mean(1),strength[:,-1]]
def check():
    check_source()
    a=np.array([[1.,-1.,1.,-1.]]);b=np.array([[1.,1.,-1.,-1.]])
    assert parse(a)[0][0,0]!=parse(b)[0][0,0]
    x=np.log(np.tile([10.,14.,9.,11.],(1,16,1)))
    for u,v in zip(grammar(x),grammar(x+10)):np.testing.assert_allclose(u,v,atol=1e-11)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.H1)
    # This separate array is an auxiliary LABEL only.
    ix=np.minimum(np.searchsorted(ht,t),len(ht)-1);aux_ok=ht[ix]==t
    target=np.sign(np.round(np.log(hx[ix,3]/hx[ix,0]),12)).astype(int)+1
    r,surface,m=grammar(a)
    x,state=parse(r);perm=np.r_[np.random.default_rng(SEED).permutation(15),15];f,_=parse(r[:,perm])
    obs=dict(cross=np.c_[m,x],local=np.c_[m,x],shuffled=np.c_[m,f],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    mo=tr.month(t);adj=np.zeros(len(t),bool);aux=np.zeros(3,int)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        past=ok&(t<start-20*tr.H1)
        idx=[np.flatnonzero(past&(surface==g)) for g in (False,True)]
        k=min(map(len,idx))
        if k<360:continue
        matched=[np.isin(np.arange(len(t)),i[-k:]) for i in idx]
        for j,g in enumerate((False,True)):
            ev=ok&(mo==month)&(surface==g)
            if not ev.any():continue
            adj|=ev
            for kn,v in obs.items():
                pred[kn][ev]=tr.fit(v,q,y,matched[j if kn=="local" else 1-j],ev)
            tr0=matched[1-j]&aux_ok;ev0=ev&aux_ok
            base=int(np.argmax(np.bincount(target[tr0],minlength=3)))
            counts=np.bincount(3*state[tr0]+target[tr0],minlength=18).reshape(6,3)
            mode=np.where(counts.sum(1)>0,np.argmax(counts,axis=1),base)
            aux+=int(ev0.sum()),int((target[ev0]==mode[state[ev0]]).sum()),int((target[ev0]==base).sum())
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      body_dominant=int((adj&surface).sum()),word_count_changed_permuted_pct=float(100*(x[adj,0]!=f[adj,0]).mean()),
      auxiliary=dict(n=int(aux[0]),token_correct=int(aux[1]),majority_correct=int(aux[2])),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
