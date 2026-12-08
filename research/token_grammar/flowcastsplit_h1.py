"""H1-705: split aggregate flow by number versus mean size."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.binance_flows import load_flows,window
from research.token_grammar.typedstack_d1 import word
PROTOCOL="413e7a6f244eac3d96fc29e0e5025ac028f138d2"
def compare(v):
    prev=np.lib.stride_tricks.sliding_window_view(v,5,axis=1)[:,:-1]
    return np.sign(v[:,5:]-np.median(prev,axis=2))
def tags(s,n):
    return np.where(s*n<0,s,0)
def get(t,tape):
    v,ok=window(t,tape,17);v=v[:,::-1,:]
    vol,buy,n,_=v.transpose(2,0,1)
    f=np.divide(2*buy-vol,vol,out=np.zeros_like(vol),where=vol>0)
    s=np.divide(vol,n,out=np.zeros_like(vol),where=n>0)
    return f,compare(s),compare(n),ok&(vol>0).all(1)&(n>0).all(1)
def pack(x,b,p):
    z=[]
    for j in (-1,1):
        m=p==j;n=np.maximum(1,m.sum(1))
        z.extend([m.mean(1),(x*m).sum(1)/n,(x*b*m).sum(1)/n])
    return np.stack(z,1)
def check():
    a=np.array([[5.,5.,5.,5.,5.,2.,8.,5.]])
    n=np.array([[2.,2.,2.,2.,2.,4.,1.,2.]])
    s=compare(a);c=compare(n)
    np.testing.assert_equal(tags(s,c),[[-1,1,0]])
    np.testing.assert_equal(compare(a*2),s)
    aa=a.copy();aa[0,-1]*=10
    np.testing.assert_equal(compare(aa)[:,:-1],s[:,:-1])
    o=np.array([50*tr.H1]);tape={i*tr.H1:(4.,3.,1.,1.) for i in range(80)}
    f=get(o,tape)
    for k in list(tape):
        if k>o[0]:tape[k]=(4.,0.,1.,-1.)
    g=get(o,tape)
    np.testing.assert_equal(f,g)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);a=word(x)[:,0]
    tape,pins,invalid=load_flows(Path("crossvenue02"));f,s,n,good=get(end,tape);ok&=good
    q0=f[:,5:];b=a[:,-12:];sign=np.where(abs(q0)>.05,np.sign(q0),0)
    m=np.c_[b.mean(1),b[:,-4:].mean(1),q0.mean(1),q0[:,-4:].mean(1),
            s.mean(1),s[:,-4:].mean(1),n.mean(1),n[:,-4:].mean(1)]
    label=tags(s,n);rot=np.roll(label,3,axis=1)
    np.testing.assert_equal((label==-1).sum(1),(rot==-1).sum(1))
    np.testing.assert_equal((label==1).sum(1),(rot==1).sum(1))
    labs={k:pack(sign,b,v) for k,v in dict(cross=label,size=s,rotated=rot).items()}
    fs={k:np.c_[m,v] for k,v in labs.items()};fs["margins"]=m
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      binance_checksums=pins,invalid=invalid,dialect_counts={k:int((label[adj]==j).sum()) for k,j in (('small_busy',-1),('large_quiet',1))},
      differences={k:int(np.any(v[adj]!=labs["cross"][adj],axis=1).sum()) for k,v in labs.items() if k!="cross"},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
