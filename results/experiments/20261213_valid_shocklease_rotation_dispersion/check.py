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
    return x,np.mean(data,axis=0) if data else x,len(data),data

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
    rng=np.random.default_rng(20261213)
    eligible_ids=np.flatnonzero(elig)
    all_var=np.stack([np.var(W[i][3],axis=0) for i in eligible_ids])
    for _ in range(32):
        selected=w.copy()
        for k in eligible_ids:selected[k]=W[k][3][rng.integers(n[k])]
        obs.append(np.c_[marg,selected])
    pred=np.tile(q[:,None],(1,len(obs)+1));adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=elig&(t<start-20*tr.DAY);ev=elig&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for i,s in enumerate(obs,1):pred[ev,i]=tr.fit(s,q,y,train,ev)
    assert adj.any() and np.array_equal(pred[~adj,:],np.tile(q[~adj,None],(1,len(obs)+1)))
    hits=(pred>p[:,None])==y[:,None];full=np.arange(len(t));g=[full[mo==j] for j in np.unique(mo)]
    s=np.array([ba(y,h,full) for h in hits.T])
    b=((pred-y[:,None])**2).mean(0)
    assert adj.sum()==839 and elig.sum()==942 and np.isclose(s[1],0.5476625769758492,rtol=0,atol=1e-12)
    print(json.dumps(dict(n=len(t),source_sha=PIN,ref_sha=REF,eligible=int(elig.sum()),
        adjusted=int(adj.sum()),matched_origins_with_multiple=int((n[elig]>1).sum()),
        extra_variance_mean=all_var.mean(0).tolist(),
        fixed_ba=s[:4].tolist(),fixed_brier=b[:4].tolist(),
        witness_ba_quantile=np.quantile(s[4:],[0,.25,.5,.75,1]).tolist(),
        witness_brier_quantile=np.quantile(b[4:],[0,.25,.5,.75,1]).tolist(),
        witnesses_beating_or_tying=int((s[4:]>=s[1]).sum()),witness_count=32)))
if __name__=="__main__":main()
