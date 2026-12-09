"""H1-770: paired symbolic exclusion traffic, not market simulation."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word

PROTOCOL="91dd03aebeac9db879480143a747257d88aec5a8"
def step(x,coupled):
    plus=(x==1)&(np.roll(x,-1,2)==0)
    minus=(x==-1)&(np.roll(x,1,2)==0)
    plus[:,:,-1]=False;minus[:,:,0]=False
    if coupled:
        other=x[:,::-1,:]
        plus&=np.roll(other,-1,2)!=-1
        minus&=np.roll(other,1,2)!=1
    mp=plus&~np.roll(minus,-2,2);mn=minus&~np.roll(plus,2,2)
    y=x.copy();y[mp|mn]=0
    y[np.roll(mp,1,2)]=1;y[np.roll(mn,-1,2)]=-1
    return y,(mp.sum(2)-mn.sum(2))/16
def traj(w,coupled):
    x=w.copy();g=[]
    for _ in range(4):
        x,z=step(x,coupled);g.append(z)
    for k in (-1,1):np.testing.assert_equal((x==k).sum(2),(w==k).sum(2))
    return np.concatenate(g,axis=1)
def arms(w):
    g=w.reshape(-1,2,2,8)
    base=np.c_[g.mean(3).reshape(-1,4),abs(g).mean(3).reshape(-1,4)]
    p=w.copy();p[:,1]=np.roll(p[:,1],3,1)
    return dict(cross=np.c_[base,traj(w,True)],uncoupled=np.c_[base,traj(w,False)],
        rotated=np.c_[base,traj(p,True)],fields=base)
def check():
    w=np.zeros((1,2,16),dtype=int);w[0,0,[0,2]]=[1,-1]
    a,_=step(w,False);np.testing.assert_equal(a,w)
    w[0,0,2]=0;w[0,1,1]=-1
    a,_=step(w,True);np.testing.assert_equal(a,w)
    b,_=step(w,False);assert b[0,0,1]==1 and b[0,1,0]==-1
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[60]]-2*tr.H1;f,g=source(t,x,o);x[59:,:4]*=10;ff,gg=source(t,x,o)
    assert g.all() and gg.all()
    np.testing.assert_equal(word(f),word(ff))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1)
    choices=arms(word(x).astype(int))
    pred={k:q.copy() for k in ("base",*choices)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        if len(hist)<720 or not ev.any():continue
        train=np.zeros(len(t),bool);train[hist]=True;adj|=ev
        assert t[train].max()<t[ev].min()
        for k,v in choices.items():pred[k][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      relative_change={k:float(np.mean(np.any(v[adj,8:]!=choices["cross"][adj,8:],axis=1))) for k,v in choices.items() if k in ("uncoupled","rotated")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


