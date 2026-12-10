"""One-field ETH quote ablation on the H1-928 world-token clock."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.triangleecho_h1_864 import tape
from research.token_grammar.worldstate_h1_904 import tr,read,terms
from research.token_grammar.worldtoken_d1_839 import tris,freq,cond
H=3600

def sg(v):
    return np.sign(np.round(np.diff(v,axis=-1),12)[...,-1]).astype(int)+1

def decode(own,z,y,m):
    prior=np.broadcast_to(freq(y[m],27),(len(y),27))
    parent=cond(own,y,m,27,prior)
    return parent if z is None else cond(3*own+z,y,m,27,parent)

def check():
    x=np.array([[1.,2.,3.],[1.,2.,0.],[8.,8.,8.]])
    np.testing.assert_array_equal(sg(x),sg(x+5))
    a=np.array([1,0,2,2]);y=np.array([2,4,0,2]);m=np.array([1,1,1,0],bool)
    # Relabeling the invariant context's code does not change predictions.
    np.testing.assert_array_equal(decode(a,np.zeros(4,int),y,m),decode(a,np.ones(4,int),y,m))

def run():
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,H);ok=hx[:,4]>0;ht=ht[ok];btc=np.log(hx[ok,3])
    start=lambda x:int(np.datetime64(x,"s").astype(int))
    split=start("2021-04-01")
    t=np.arange(start("2020-01-01"),tr.END,H);o=t-3*H
    grid=o[:,None]-np.arange(6,-1,-1)*H
    def series(v,clock):
        k=np.array(sorted(v));p=np.array([v[j] for j in k])
        j=np.minimum(np.searchsorted(k,clock),len(k)-1)
        return p[j],(k[j]==clock).all(1)
    j=np.minimum(np.searchsorted(ht,grid),len(ht)-1)
    v=terms(btc[j]);b=tris(v[:,4],v[:,5],v[:,2])
    bok=(ht[j]==grid).all(1)
    tapes={k:tape(root,k) for k in ("ETHBTC","ETHUSDT","BTCUSDT")}
    direct,de=series(tapes["ETHBTC"][0],grid)
    eth,ee=series(tapes["ETHUSDT"][0],grid)
    bit,be=series(tapes["BTCUSDT"][0],grid)
    eth_lag,le=series(tapes["ETHUSDT"][0],grid-24*H)
    valid=bok[:-1]&bok[1:]&de[:-1]&ee[:-1]&be[:-1]&le[:-1]
    train=valid&(t[1:]<split-20*H)
    test=valid&(t[:-1]>=split)
    assert 5000<test.sum()<=6599 and train.sum()>720 and t[1:][train].max()<o[:-1][test].min()
    own,y=b[:-1],b[1:]
    names={"btc_only":None,"ETHBTC":sg(direct)[:-1],"ETHUSDT":sg(eth)[:-1],"ETHUSDT_minus_BTCUSDT":sg(eth-bit)[:-1],"BTCUSDT_only":sg(bit)[:-1],"ETHUSDT_lag24h":sg(eth_lag)[:-1]}
    model={k:decode(own,z,y,train)[test] for k,z in names.items()}
    y=y[test];order=np.arange(len(y))
    losses={k:-np.log2(v[order,y]) for k,v in model.items()}
    _,ix=np.unique(tr.month(t[1:][test]),return_inverse=True)
    ct=np.bincount(ix);draws=np.random.default_rng(20261210).integers(len(ct),size=(2000,len(ct)))
    def score(k):
        l=losses[k];d=l-losses["btc_only"];m=np.bincount(ix,d)
        z=m[draws].sum(1)/ct[draws].sum(1)
        return {"bits":float(l.mean()),"exact":int((model[k].argmax(1)==y).sum()),"delta_vs_BTC":float(d.mean()),"ci95":np.quantile(z,[.025,.975]).tolist()}
    a=names["ETHBTC"];s=names["ETHUSDT_minus_BTCUSDT"]
    print(json.dumps({"train":int(train.sum()),"test":int(test.sum()),"scores":{k:score(k) for k in model},
          "same_direct_vs_synthetic":int((a[test]==s[test]).sum()),"same_direct_vs_ETHUSDT":int((a[test]==names["ETHUSDT"][test]).sum()),
          "code_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),"bitstamp_sha256":tr.SOURCE,
          "source_zips":{k:x[1] for k,x in tapes.items()},"rejected_rows":{k:x[2] for k,x in tapes.items()}},indent=2,sort_keys=True))
if __name__=="__main__":run()
