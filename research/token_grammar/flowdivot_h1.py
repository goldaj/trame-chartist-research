"""H1-692: flow/price conflict as punctuation with censored resolution."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.binance_flows import load_flows,window
from research.token_grammar.typedstack_d1 import word
PROTOCOL="df4dda949cbba76f26cf465ec5e7f8f33acecaeb"
def scan(a,b,fixed=False):
    cuts=[];resolved=[];prefix=0
    for i,(u,v) in enumerate(zip(a,b)):
        sign=int(u*v)
        if cuts and cuts[-1]==i-1:resolved.append((i,sign,int(u)))
        prefix=prefix+1 if sign==-1 else 0
        if ((i+1)%4==0 if fixed else prefix==2):cuts.append(i);prefix=0
    return cuts,resolved
def pack(a,b,fixed=False):
    c,r=scan(a,b,fixed)
    n=max(1,len(r))
    return [len(c)/8,(len(a)-1-c[-1])/16 if c else 1.,sum(x==1 for _,x,_ in r)/n,
            sum(u for _,_,u in r)/n,(len(c)-len(r))/max(1,len(c))]
def get(t,tape):
    v,ok=window(t,tape,17);v=v[:,::-1,:]
    vol,buy,_,body=v.transpose(2,0,1)
    f=np.divide(2*buy-vol,vol,out=np.zeros_like(vol),where=vol>0)
    return f,body.astype(int),ok&(vol>0).all(1)
def check():
    a=[1,1,1,1];b=[-1,-1,1,1];c=[-1,1,-1,1]
    assert sorted(b)==sorted(c) and scan(a,b)==([1],[(2,1,1)]) and scan(a,c)==([],[])
    for k in range(len(a)+1):
        chosen,r=scan(a[:k],b[:k]);assert chosen==[i for i in scan(a,b)[0] if i<k]
        assert r==[v for v in scan(a,b)[1] if v[0]<k]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
    tape={i*tr.H1:(4.,3.,1.,1.) for i in range(80)}
    f,d,a=get(o,tape)
    for k in list(tape):
        if k>o[0]:tape[k]=(4.,0.,1.,-1.)
    g,e,b=get(o,tape)
    np.testing.assert_equal(f,g);np.testing.assert_equal(d,e);np.testing.assert_equal(a,b)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);a=word(x)[:,0]
    tape,pins,invalid=load_flows(Path("crossvenue02"));f,c,good=get(end,tape);ok&=good
    delay=np.where(abs(f[:,:-1])>.05,np.sign(f[:,:-1]),0).astype(int)
    now=np.where(abs(f[:,1:])>.05,np.sign(f[:,1:]),0).astype(int)
    p0=c[:,1:]
    m=np.c_[a.mean(1),a[:,-4:].mean(1),f[:,1:].mean(1),f[:,-4:].mean(1),p0.mean(1),p0[:,-4:].mean(1)]
    labs={k:np.array([pack(u,v,fix) for u,v in zip(a,b)]) for k,(b,fix) in 
          dict(cross=(now,False),fixed=(now,True),delay=(delay,False),price=(p0,False)).items()}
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
      binance_checksums=pins,invalid=invalid,with_cut=int(((labs["cross"][:,0]>0)&adj).sum()),
      differences={k:int(np.any(v[adj]!=labs["cross"][adj],axis=1).sum()) for k,v in labs.items() if k!="cross"},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
