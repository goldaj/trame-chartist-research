from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather, fit
from research.token_grammar import triscope as tr

def phrases(prices):
    x=np.diff(np.log(prices),axis=1).reshape(-1,6,4)
    d=np.round(x.sum(2),12); travel=np.abs(x).sum(2)
    f=np.divide(np.maximum(0,travel-abs(d)),travel,out=np.zeros_like(d),where=travel>1e-12)
    return np.sign(d),np.round(f,9)

def pack(s,f):
    out=np.zeros((len(s),3))
    for k in range(2,s.shape[1]):
        win=(out[:,0]==0)&(s[:,k]==s[:,k-2])&(s[:,k]*s[:,k-1]==-1)&(f[:,k]>f[:,k-1])&(f[:,k-1]>f[:,k-2])
        out[win]=np.c_[np.full(len(s),(k+1)/6),s[:,k],f[:,k]-f[:,k-2]][win]
    return out

def check():
    s=np.array([[1,-1,1,1,-1,1]]);f=np.array([[0,.25,.5,.75,.9,1]])
    assert np.array_equal(pack(s,f),[[.5,1,.5]])
    assert not pack(s[:,:3],f[:,:3][:,::-1]).any()
    assert np.array_equal(pack(s[:,:3],f[:,:3]),pack(s,np.r_[f[0,:3],[.75,0,.25]][None,:]))
    q=np.exp(np.r_[0,np.cumsum(np.resize([.03,-.01,-.02,.04,.05,-.03],24))])[None,:]
    for u,v in zip(phrases(q),phrases(100*q)): np.testing.assert_array_equal(u,v)

def run():
    check()
    root=Path("."); folder=root/"input"
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ref=root/"daily39/private_predictions.npz"
    assert sha256(ref.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(ref,allow_pickle=False) as a:
        t,y,prior,base=(a[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END and np.all(np.diff(t)==tr.DAY)
    ht,hx=read("H1",folder,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht<tr.END)&(ht%tr.DAY==0)]
    yt,valid=gather(ht,hx[:,3],ts,tr.DAY,1); target=yt[:,-1]>yt[:,0]
    iz=np.searchsorted(ts,t)
    assert np.array_equal(ts[iz],t) and np.array_equal(target[iz],y)
    pp,ok=gather(ht,hx[:,3],ts-tr.DAY,tr.H1,24)
    assert np.all(ok[iz]&valid[iz])
    s,f=phrases(pp)
    z=pack(s,f)
    closure=np.flatnonzero(z[:,0]>0); assert closure.size>400
    lag=z.copy()
    lag[closure[1:],1:]=z[closure[:-1],1:]
    lag[closure[0],1:]=0
    isclose=z[iz,0]>0
    assert np.all(iz[isclose]>closure[0])
    full_train=(ts<stamp("2017-01-01")-20*tr.DAY)&ok&valid&(z[:,0]>0)
    def predict(x,train):
        b=base.copy()
        b[isclose]=np.clip(b[isclose]+.5*fit(x,target,train,iz[isclose]),0,1)
        return b
    replay=predict(z,full_train)
    assert round(summary(t,y,prior,{"base":base,"cross":replay})["scores"]["cross"]["ba"]*100,3)==54.275
    train=full_train.copy(); train[closure[0]]=False
    preds=dict(base=base,cross=predict(z,train),delay=predict(lag,train),duration=predict(z[:,:1],train))
    cmp=np.array(preds["cross"]>prior)!=np.array(preds["delay"]>prior)
    print(json.dumps(dict(metrics=summary(t,y,prior,preds),n_train=int(train.sum()),n_eval=int(isclose.sum()),
       decisions_true_vs_delayed=int(cmp.sum()),changed_content_at_close=int(np.any(z[iz,1:]!=lag[iz,1:],axis=1)[isclose].sum())),sort_keys=True))
if __name__=="__main__":run()
