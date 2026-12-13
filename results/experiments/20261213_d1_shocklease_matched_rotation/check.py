from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar import shocklease_d1 as sh
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

def summarize(row):
    c,a=sh.parse(row)
    x=np.r_[c[:,:3].ravel()/16,c[:,3]/np.maximum(c[:,1],1)/4,a/5]
    counts=tuple(c[:,:3].sum(0))+(int((a>0).sum()),)
    return x,counts

def witness(row):
    p=np.flatnonzero(row);x,m=summarize(row)
    prev={tuple(row[p])};data=[]
    for i in range(1,len(p)):
        seq=np.roll(row[p],i)
        if tuple(seq) in prev:continue
        prev.add(tuple(seq))
        r=row.copy();r[p]=seq
        a,b=summarize(r)
        if b==m:data.append(a)
    return x,np.mean(data,axis=0) if data else x,len(data)

def ba(y,hit,idx):
    a=hit[idx];b=y[idx]
    return float((a[b].mean()+a[~b].mean())/2)

def main():
    sh.check()
    assert witness(np.array([1,-1,1,-1]))[2]==1
    assert witness(np.array([1,1,1,1]))[2]==0
    f=Path("daily39/private_predictions.npz")
    assert sha256(f.read_bytes()).hexdigest()==REF
    C=np.load(f);t,y,p,q=[C[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",Path("input"),tr.H1);i=np.searchsorted(ht,tr.END);ht,hx=ht[:i],hx[:i]
    assert sha256(ht.astype("<i8").tobytes()+hx.astype("<f8").tobytes()).hexdigest()==PIN
    a,ok=tr.take(ht,hx[:,3],t-tr.DAY-2*tr.H1,tr.H1,22)
    z=sh.features(a);idx=np.arange(16)
    marg=np.c_[(z<0).mean(1),(z>0).mean(1),z.sum(1)/16,np.mean(z*idx,axis=1)/15,
               a.sum(1)/np.maximum(abs(a).sum(1),1e-14)]
    W=[witness(row) for row in z]
    n=np.array([v[2] for v in W]);x=np.stack([v[0] for v in W]);w=np.stack([v[1] for v in W])
    elig=ok&(n>0);obs=[np.c_[marg,x],np.c_[marg,w],marg]
    pred=np.tile(q[:,None],(1,4));adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=elig&(t<start-20*tr.DAY);ev=elig&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for i,s in enumerate(obs,1):pred[ev,i]=tr.fit(s,q,y,train,ev)
    assert adj.any() and np.array_equal(pred[~adj,:],np.tile(q[~adj,None],(1,4)))
    hits=(pred>p[:,None])==y[:,None];full=np.arange(len(t));g=[full[mo==j] for j in np.unique(mo)]
    rng=np.random.default_rng(20261213)
    draws=[np.concatenate([g[i] for i in b]) for b in rng.integers(len(g),size=(1000,len(g)))]
    scores=[]
    for i,w in enumerate(hits.T):
        ci=np.quantile([ba(y,w,d)-ba(y,hits[:,0],d) for d in draws],[.025,.975])
        scores.append(dict(ba=ba(y,w,full),brier=float(np.mean((pred[:,i]-y)**2)),ci=ci.tolist(),
          repairs=int((w&~hits[:,0]).sum()),harms=int((~w&hits[:,0]).sum()),adjusted_ba=ba(y,w,full[adj])))
    diff=np.quantile([ba(y,hits[:,1],d)-ba(y,hits[:,2],d) for d in draws],[.025,.975])
    print(json.dumps(dict(n=len(t),source_sha=PIN,ref_sha=REF,eligible=int(elig.sum()),
        adjusted=int(adj.sum()),witness_total=int(n[elig].sum()),c_vs_w=diff.tolist(),scores=scores)))
if __name__=="__main__":main()
