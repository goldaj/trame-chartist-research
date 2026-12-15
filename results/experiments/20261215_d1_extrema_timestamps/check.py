from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

def glyph(a):
    o,h,l,c,v=np.moveaxis(a,-1,0)
    first=o[:,:1]
    core=np.log(np.column_stack((h.max(1),l.min(1),c[:,-1]))/first)
    times=np.c_[h.argmax(1),l.argmin(1)]/23
    halves=np.column_stack([np.log(h[:,i:i+12].max(1)/l[:,i:i+12].min(1)) for i in [0,12]])
    shifted=np.c_[np.roll(h,8,axis=1).argmax(1),np.roll(l,8,axis=1).argmin(1)]/23
    return [core,np.c_[core,times],np.c_[core,halves],np.c_[core,shifted]]

def past(H,A,origin):
    wanted=origin[:,None]-np.arange(24,0,-1)*tr.H1
    j=np.minimum(np.searchsorted(H,wanted),len(H)-1)
    ok=np.all(H[j]==wanted,axis=1)
    return A[j],ok

def ba(y,hit,idx):
    a=hit[idx];b=y[idx]
    return float((a[b].mean()+a[~b].mean())/2)

def main():
    P=np.ones((1,24,5),float)*100;P[0,2,1]=102;P[0,19,2]=98
    Q=P[:,::-1]
    np.testing.assert_array_equal(glyph(P)[0],glyph(Q)[0])
    assert np.any(glyph(P)[1]!=glyph(Q)[1])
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
    obs=glyph(a)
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
        scores.append(dict(arm=["TWIN","OHLC","dates","halves","rotated"][i],ba=ba(y,w,full),brier=float(np.mean((pred[:,i]-y)**2)),ci=ci.tolist(),
          repairs=int((w&~hits[:,0]).sum()),harms=int((~w&hits[:,0]).sum())))
    contrasts={}
    for i,j in [(2,1),(2,3),(2,4)]:
        contrasts[f"{i}-{j}"]=np.quantile([ba(y,hits[:,i],d)-ba(y,hits[:,j],d) for d in draws],[.025,.975]).tolist()
    print(json.dumps(dict(n=len(t),source_sha=PIN,ref_sha=REF,eligible=int(ok.sum()),
        adjusted=int(adj.sum()),scores=scores,contrasts=contrasts)))
if __name__=="__main__":main()

