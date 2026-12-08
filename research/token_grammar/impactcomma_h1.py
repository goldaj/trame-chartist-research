"""H1-699: body clauses delimited by range-volume disagreement."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="741ded8767469296796d993edb9ff726450b4802"
def signs(z):
    p=np.lib.stride_tricks.sliding_window_view(z,4,axis=1)[:,:-1]
    return np.sign(z[:,4:]-np.median(p,axis=2))
def choose(r,v):
    return np.where(r*v<0,r,0)
def parse(seq,punc):
    start=0;z=0;out=[]
    for j,x in enumerate(seq):
        k=punc[j]
        if k:
            out.append((j,j-start,int(np.sign(z)),k));start=j;z=0
        z+=x
    return out,len(seq)-start,int(np.sign(z))
def desc(seq,p):
    c,age,tail=parse(seq,np.r_[np.zeros(4),p])
    n=max(1,len(c))
    return [len(c)/12,sum(k for _,_,_,k in c)/n,sum(d for _,d,_,_ in c)/(n*16),
        sum(s for _,_,s,_ in c)/n,c[-1][2] if c else 0,age/16,tail]
def fields(x,v):
    r=signs(x[:,:,1]-x[:,:,2]);z=signs(v)
    b,w=word(x).transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),w.mean(1),abs(w).mean(1),r.mean(1),z.mean(1)]
    ses={k:np.c_[m,np.array([desc(u,v) for u,v in zip(b,p)])] for k,p in
        dict(cross=choose(r,z),rotated=choose(r,np.roll(z,2,axis=1)),volume=np.where(z>0,1,0)).items()}
    ses["margins"]=m
    return ses
def extract(ht,hx,end):
    x,ok=source(ht,hx,end)
    wanted=end[:,None]-np.arange(15,-1,-1)*tr.H1
    ix=np.minimum(np.searchsorted(ht,wanted),len(ht)-1)
    return x,hx[ix,4],ok
def check():
    a=np.array([[1.,1.,1.,1.,3.,1.]])
    z=np.array([[2.,2.,2.,2.,1.,2.]])
    p=choose(signs(a),signs(z))[0];np.testing.assert_equal(p,[1,0])
    np.testing.assert_equal(p,choose(signs(a),signs(z*100))[0])
    seq=[1,-1,1,1,-1,1,0,-1]; punct=[0,0,0,0,1,0,-1,0]
    for k in range(len(seq)+1):
        assert parse(seq[:k],punct[:k])[0]==[e for e in parse(seq,punct)[0] if e[0]<k]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,v,a=extract(t,x,o);g=x.copy();g[54:]*=10;g,u,b=extract(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(f,v),fields(g,u))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,v,ok=extract(ht,hx,end);fs=fields(x,v)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()), comma_windows=int(np.sum(fs['cross'][adj,6]>0)),
      feature_rows_changed={k:int(np.any(v[adj,6:]!=fs["cross"][adj,6:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
