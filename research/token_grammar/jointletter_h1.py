"""Forecast the joint next hourly letter and marginalize it to BTC direction."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="40c3bcd594dc112cff9aaeacadde757bbcf961fc"

def encode(t,c,v):
    rw=sliding_window_view(np.diff(np.log(c)),9)
    vw=sliding_window_view(v,9)[1:]
    m=np.median(abs(rw[:,:8]),1)
    r=rw[:,-1]; kind=np.sign(r).astype(int)*(1+(abs(r)>m))
    code=(kind+2)*2+(vw[:,-1]>np.median(vw[:,:8],1))
    w=sliding_window_view(t,10)
    ok=np.all(np.diff(w,axis=1)==tr.H1,axis=1)
    return np.r_[np.zeros(9,int),code],np.r_[np.zeros(9,bool),ok]

def dist(z,ctx,train,ev,size):
    u=np.bincount(z[train],minlength=10)+1
    base=u/u.sum()
    hist=np.zeros((size,10));np.add.at(hist,(ctx[train],z[train]),1)
    x=hist[ctx[ev]]+10*base
    return base,x/x.sum(1,keepdims=True)

def check():
    t=np.arange(80)*tr.H1;c=100*np.exp(np.cumsum(np.resize([.001,-.002,.003],80)));v=np.resize([20,10,5],80)
    a,aa=encode(t,c,v)
    c[61:]*=2;v[61:]*=2
    b,bb=encode(t,c,v)
    np.testing.assert_array_equal(a[:61],b[:61]);np.testing.assert_equal(aa,bb)
    train=np.arange(len(t))<50;ev=np.arange(len(t))>=60;ctx=np.arange(len(t))%2
    u,w=dist(a,ctx,train,ev,2)
    a[~train]=(a[~train]+1)%10
    uu,ww=dist(a,ctx,train,ev,2)
    np.testing.assert_equal(u,uu);np.testing.assert_equal(w,ww)

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);letters,known=encode(ht,hx[:,3],hx[:,4])
    k=np.minimum(np.searchsorted(ht,t),len(ht)-1);ks=np.maximum(k[:,None]-np.arange(5),0)
    ok=(k>=4)&known[ks].all(1)&(ht[ks]==t[:,None]-np.arange(5)*tr.H1).all(1)
    l=letters[ks];z=l[:,0]
    assert np.array_equal(y[ok],(z[ok]>=6))
    contexts={"cross":(l[:,2]*10+l[:,1],100),"price":((l[:,2]//2)*5+l[:,1]//2,25),
              "lagged":(l[:,4]*10+l[:,3],100)}
    pred={k:q.copy() for k in ("base",*contexts)}
    letter_names=("unigram",*contexts);loss={k:[] for k in letter_names};acc={k:[] for k in letter_names}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1); ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for key,(ctx,size) in contexts.items():
            b,a=dist(z,ctx,train,ev,size)
            pred[key][ev]=np.clip(q[ev]+.5*(a[:,6:].sum(1)-b[6:].sum()),0,1)
            loss[key].extend(-np.log2(a[np.arange(ev.sum()),z[ev]]));acc[key].extend(a.argmax(1)==z[ev])
        loss["unigram"].extend(-np.log2(b[z[ev]]));acc["unigram"].extend(b.argmax()==z[ev])
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      sign_labels_exact=True,letter_bpc={k:float(np.mean(v)) for k,v in loss.items()},
      letter_top1={k:float(np.mean(v)) for k,v in acc.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
