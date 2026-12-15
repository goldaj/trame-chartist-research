from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

def debt(r):
    total=np.abs(r).sum()
    if not total:return np.zeros(3)
    x=0.;last=0;direction=0;length=[]
    for j,c in enumerate(r,1):
        x+=c
        if abs(x)>=.2*total:
            direction+=int(np.sign(x));length.append(j-last);last=j;x=0.
    return np.array([direction,len(r) and (np.mean(length)/len(r) if length else 0.),x/total])

def glyph(a):
    op,hi,lo,cl,v=np.moveaxis(a,-1,0)
    r=np.diff(np.log(np.c_[op[:,0],cl]),axis=1)
    x=np.c_[np.zeros(len(r)),np.cumsum(r,axis=1)]
    core=np.c_[r.sum(1),np.abs(r).sum(1),np.ptp(x,axis=1),np.mean(r>0,axis=1)]
    real=np.asarray([debt(z) for z in r])
    reverse=np.asarray([debt(z[::-1]) for z in r])
    no_duration=real.copy();no_duration[:,1]=0
    return [core,np.c_[core,real],np.c_[core,no_duration],np.c_[core,reverse]]

def past(H,A,origin):
    wanted=origin[:,None]-np.arange(23,-1,-1)*tr.H1
    j=np.minimum(np.searchsorted(H,wanted),len(H)-1)
    ok=np.all(H[j]==wanted,axis=1)
    return A[j],ok

def ba(y,hit,idx):
    a=hit[idx];b=y[idx]
    return float((a[b].mean()+a[~b].mean())/2)

def main():
    r=np.array([3.,-2.,-1.,2.,-2.])
    f=np.c_[np.zeros(2),np.cumsum([r,r[::-1]],axis=1)]
    np.testing.assert_equal(np.ptp(f,axis=1),[3,3])
    assert not np.array_equal(debt(r),debt(r[::-1]))
    np.testing.assert_allclose(debt(r*8),debt(r))
    f=Path("daily39/private_predictions.npz");assert sha256(f.read_bytes()).hexdigest()==REF
    C=np.load(f);t,y,p,q=[C[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",Path("input"),tr.H1);i=np.searchsorted(ht,tr.END);ht,hx=ht[:i],hx[:i]
    assert sha256(ht.astype("<i8").tobytes()+hx.astype("<f8").tobytes()).hexdigest()==PIN
    origin=t-tr.DAY;a,ok=past(ht,hx,origin)
    test=origin[np.flatnonzero(ok)[0]]
    i=np.searchsorted(ht,test);assert ht[i]==test and ht[i+1]==test+tr.H1
    w=hx.copy();w[i+1]*=7
    z,o=past(ht,w,np.array([test]));np.testing.assert_array_equal(z,a[origin==test])
    assert np.all(t==origin+tr.DAY)
    from research.token_grammar.wickchoir import bars
    dt,dx=bars(ht,hx,tr.DAY,tr.H1);D=dict(zip(dt,dx[:,3]))
    np.testing.assert_equal(np.array([D[k]>D[j] for j,k in zip(origin,t)]),y)
    obs=glyph(a)
    for x,z in zip(glyph(a[:20]),glyph(a[:20]*8)):np.testing.assert_allclose(x,z,atol=1e-12)
    pred=np.tile(q[:,None],(1,len(obs)+1));adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for i,s in enumerate(obs,1):pred[ev,i]=tr.fit(s,q,y,train,ev)
    assert adj.any() and np.array_equal(pred[~adj,:],np.tile(q[~adj,None],(1,len(obs)+1)))
    hits=(pred>p[:,None])==y[:,None];full=np.arange(len(t));g=[full[mo==j] for j in np.unique(mo)]
    rng=np.random.default_rng(20261213)
    draws=[np.concatenate([g[i] for i in v]) for v in rng.integers(len(g),size=(1000,len(g)))]
    scores=[]
    for i,w in enumerate(hits.T):
        ci=np.quantile([ba(y,w,d)-ba(y,hits[:,0],d) for d in draws],[.025,.975])
        scores.append(dict(arm=["TWIN","continuous","debt","debt_no_duration","debt_reversed"][i],ba=ba(y,w,full),brier=float(np.mean((pred[:,i]-y)**2)),ci=ci.tolist(),
          repairs=int((w&~hits[:,0]).sum()),harms=int((~w&hits[:,0]).sum())))
    contrasts={}
    for i,j in [(2,1),(2,3),(2,4)]:
        contrasts[f"{i}-{j}"]=np.quantile([ba(y,hits[:,i],d)-ba(y,hits[:,j],d) for d in draws],[.025,.975]).tolist()
    print(json.dumps(dict(n=len(t),source_sha=PIN,ref_sha=REF,eligible=int(ok.sum()),
        adjusted=int(adj.sum()),scores=scores,contrasts=contrasts)))
if __name__=="__main__":main()
