"""Cross-polarity transfer of rules learned on canonicalized hourly bigrams."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.loopnest_h1 import gather,check as check_source
PROTOCOL="336aed0256ba4b5c86989ebbb4e879d9a51c2630"
SEED=20261208

def canon(r,shuffle=False):
    a,b=r[:,:8],r[:,8:]
    o=np.sign(np.round(a.sum(1),12))
    if shuffle:
        i=np.r_[np.random.default_rng(SEED).permutation(7),7];b=b[:,i]
    b=b*o[:,None];den=np.maximum(np.median(abs(a),1),1e-14)
    b=np.clip(b/den[:,None],-4,4)/4
    sig=np.sign(b).astype(int).reshape(-1,4,2)
    l=(sig[:,:,0]+1)*3+sig[:,:,1]+1
    amp=abs(b).reshape(-1,4,2).mean(2)
    f=np.c_[np.column_stack([(l==k).mean(1) for k in range(9)]),
       np.eye(9)[l[:,-1]],amp.mean(1),amp[:,-1],(sig.prod(2)>0).mean(1),(sig.prod(2)<0).mean(1)]
    return o,f

def model(s,o,q,y,train,ev):
    assert not (train&ev).any()
    refl=o<0
    a=np.where(refl,1-q,q); b=np.where(refl,~y,y)
    pred=tr.fit(s,a,b,train,ev)
    return np.where(refl[ev],1-pred,pred)

def check():
    check_source()
    w=np.arange(-7,9)[None,:].astype(float)
    a,b=canon(w);c,d=canon(-w)
    np.testing.assert_equal(a,-c);np.testing.assert_equal(b,d)
    f=np.tile(np.arange(16)-7,(50,1)).astype(float);f[::2]*=-1
    o,x=canon(f);q=np.full(50,.52);y=np.arange(50)%3>0
    train=np.arange(50)<40;ev=~train
    p=model(x,o,q,y,train,ev);y[ev]=~y[ev]
    np.testing.assert_equal(p,model(x,o,q,y,train,ev))

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,ok=gather(ht,hx,t-tr.H1)
    o,f=canon(r);_,w=canon(r,True);ok&=o!=0
    pred={k:q.copy() for k in ("base","cross","same","joint","permuted")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);examples=[]
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        a,b=[np.flatnonzero(train&(o==k)) for k in (-1,1)]
        k=min(len(a),len(b))
        if k<360 or not ev.any(): continue
        masks=[]
        for i in (a[-k:],b[-k:]):
            m=np.zeros(len(t),bool);m[i]=True;masks.append(m)
        examples.append(k);adj|=ev
        for j,orient in enumerate((-1,1)):
            e=ev&(o==orient)
            if not e.any():continue
            pred["cross"][e]=model(f,o,q,y,masks[1-j],e)
            pred["same"][e]=model(f,o,q,y,masks[j],e)
            pred["joint"][e]=model(f,o,q,y,masks[0]|masks[1],e)
            pred["permuted"][e]=model(w,o,q,y,masks[1-j],e)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    sub={}
    for j in (-1,1):
        m=adj&(o==j)
        sub[str(j)]=dict(n=int(m.sum()),scores={k:float(tr.ba(tr.confusion(y[m],a[m],p[m]).sum(0))) for k,a in pred.items()})
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      examples_per_side_minmax=[min(examples),max(examples)],orientations=sub,
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
