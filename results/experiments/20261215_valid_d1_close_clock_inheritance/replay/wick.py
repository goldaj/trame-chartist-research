from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

def merge(a):
    N,L,C=a.shape
    b=a.reshape((N,L//4,4,C))
    return np.stack((b[:,:,0,0],b[:,:,:,1].max(2),b[:,:,:,2].min(2),b[:,:,-1,3],b[:,:,:,4].sum(2)),axis=-1)

def glyph(a):
    o,h,l,c,v=np.moveaxis(a,-1,0)
    up=h-np.maximum(o,c);down=np.minimum(o,c)-l
    b=c-o
    div=lambda a,b: np.divide(a,b,out=np.zeros_like(a),where=b>0)
    return np.c_[div((up-down).sum(1),(up+down).sum(1)),
                 div(((up-down)*v).sum(1),((up+down)*v).sum(1)),
                 div(b.sum(1),np.abs(b).sum(1)),div((v*(up>down)).sum(1),v.sum(1))]

def past(H,A,origin):
    wanted=origin[:,None]-np.arange(24,0,-1)*tr.H1
    j=np.minimum(np.searchsorted(H,wanted),len(H)-1)
    ok=np.all(H[j]==wanted,axis=1)
    return A[j],ok

def ba(y,hit,idx):
    a=hit[idx];b=y[idx]
    return float((a[b].mean()+a[~b].mean())/2)

def main():
    X=np.arange(100,124,dtype=float);P=np.c_[X,X+2,X-1,X+1,np.arange(2,26)][None,:,:]
    Q=P.copy();Q[:,[0,7]]=Q[:,[7,0]]
    np.testing.assert_array_equal(glyph(P),glyph(Q))
    assert np.max(abs(glyph(merge(P))-glyph(merge(Q))))>1e-10
    f=Path("daily39/private_predictions.npz");assert sha256(f.read_bytes()).hexdigest()==REF
    C=np.load(f);t,y,p,q=[C[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",Path("input"),tr.H1);i=np.searchsorted(ht,tr.END);ht,hx=ht[:i],hx[:i]
    assert sha256(ht.astype("<i8").tobytes()+hx.astype("<f8").tobytes()).hexdigest()==PIN
    origin=t-tr.DAY;a,ok=past(ht,hx,origin)
    test=origin[np.flatnonzero(ok)[0]]
    i=np.searchsorted(ht,test);assert ht[i]==test
    w=hx.copy();w[i]*=7
    z,o=past(ht,w,np.array([test]));np.testing.assert_array_equal(z,a[origin==test])
    b= glyph(a);c=glyph(merge(a));d=glyph(merge(np.roll(a,-2,axis=1)))
    e=glyph(merge(a[:,2:22]));f=glyph(merge(a[:,4:24]))
    obs=[b,c,np.c_[b,c],np.c_[b,d],np.c_[b,e],np.c_[b,f]]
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
        scores.append(dict(ba=ba(y,w,full),brier=float(np.mean((pred[:,i]-y)**2)),ci=ci.tolist(),
          repairs=int((w&~hits[:,0]).sum()),harms=int((~w&hits[:,0]).sum())))
    contrasts={}
    for i,j in [(3,4),(5,6),(3,1),(3,2)]:
        contrasts[f"{i}-{j}"]=np.quantile([ba(y,hits[:,i],d)-ba(y,hits[:,j],d) for d in draws],[.025,.975]).tolist()
    print(json.dumps(dict(n=len(t),source_sha=PIN,ref_sha=REF,eligible=int(ok.sum()),
        adjusted=int(adj.sum()),scores=scores,contrasts=contrasts)))
if __name__=="__main__":main()

