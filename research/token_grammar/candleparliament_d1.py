"""D1-592: nontransitive majority order over candle blocks."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="4f9dc9b497578b2aed0a1c5fdcbf3df813cd198f"
from itertools import combinations
def vals(x,v):
    op,hi,lo,cl=x.transpose(2,0,1)
    span=np.round(hi-lo,12)
    w=np.round(hi-np.maximum(op,cl)-np.minimum(op,cl)+lo,12)
    b=np.round(cl-op,12)
    p=[np.divide(k,span,out=np.zeros_like(k),where=span>0) for k in (b,w)]
    return np.round(np.stack([v.reshape(-1,4,4).mean(2) for v in (*p,np.log1p(v))],2),12)
def compare(r):
    return np.sign(r[:,:,None,:]-r[:,None,:,:]).astype(int)
def ranks(v):
    return (3+compare(v).sum(2))/6
def board(r):return np.sign(compare(r).sum(3))
def fields(a):
    s=np.stack([np.stack([a[:,i,j],a[:,j,k],a[:,k,i]],1) for i,j,k in combinations(range(4),3)],1)
    return np.c_[(s==1).all(2).mean(1),(s==-1).all(2).mean(1),
                 a[:,-1,:].sum(1)/3,(a[:,np.triu_indices(4,1)[0],np.triu_indices(4,1)[1]]==0).mean(1)]
def check():
    r=np.array([[[3,1,2],[2,3,1],[1,2,3],[0,0,0]]])
    assert np.array_equal(fields(board(r))[0,:2],[.25,0])
    assert np.all(fields(board(r.sum(2,keepdims=True)))[:,:2]==0)
    assert np.all(ranks(np.ones((1,4,3)))==.5)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(vals(f,np.ones((1,16))),vals(g,np.ones((1,16))))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1;x,ok=source(ht,hx,end)
    i=np.minimum(np.searchsorted(ht,end[:,None]-np.arange(15,-1,-1)*tr.H1),len(ht)-1)
    assert np.array_equal(ht[i][ok],(end[:,None]-np.arange(15,-1,-1)*tr.H1)[ok])
    r=ranks(vals(x,hx[i,4]));f=r.reshape(len(r),12)
    rr=r.copy();rr[:,:,2]=np.roll(r[:,:,2],1,axis=1)
    aligned=fields(board(r));shift=fields(board(rr));ranked=fields(board(r.sum(2,keepdims=True)))
    assert np.all(ranked[:,:2]==0)
    fs=dict(cross=np.c_[f,aligned],rotate=np.c_[f,shift],order=np.c_[f,ranked],margins=f)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      cycles=int(((aligned[:,:2]>0).any(1)&adj).sum()),cycles_when_volume_turned=int(((shift[:,:2]>0).any(1)&adj).sum()),
      changed_vs_order=int(((pred["cross"]>p)!=(pred["order"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
