"""D1-555: distances between chartist clauses, with and without order."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="9ec40a591935a4fedea0db4f09606eb71c74472a"
def edit(a,b):
    n,m=a.shape[1],b.shape[1]
    d=np.empty((n+1,m+1,len(a)),dtype=np.int16)
    d[:,0,:]=np.arange(n+1)[:,None]
    d[0,:,:]=np.arange(m+1)[:,None]
    for i in range(1,n+1):
        for j in range(1,m+1):
            d[i,j]=np.minimum(np.minimum(d[i-1,j],d[i,j-1])+1,
                               d[i-1,j-1]+(a[:,i-1]!=b[:,j-1]))
    return d[-1,-1],d[-2,-2]
def histogram(a,b):
    def measure(x,y):
        return sum(abs((x==i).sum(1)-(y==i).sum(1)) for i in range(9))/2
    return measure(a,b),measure(a[:,:-1],b[:,:-1])
def describe(a,b,dist):
    full,short=dist(a,b)
    h=(a!=b).sum(1)
    return np.c_[full/8,(h-full)/8,short/7]
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.sign(np.round(cl-op,12));w=np.sign(np.round(np.minimum(op,cl)-lo-(hi-np.maximum(op,cl)),12))
    token=((b+1)*3+w+1).astype(int);a,c=token[:,:8],token[:,8:]
    m=np.c_[b[:,:8].mean(1),b[:,8:].mean(1),w[:,:8].mean(1),w[:,8:].mean(1),(a!=c).mean(1)]
    return m,describe(a,c,edit),describe(a,np.roll(c,1,1),edit),describe(a,c,histogram)
def check():
    a=np.arange(8)[None,:];b=np.roll(a,1,1)
    assert edit(a,b)[0].item()==2 and histogram(a,b)[0].item()==0 and (a!=b).sum()==8
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]];f,a=source(t,x,o-2*tr.H1);x[54:,:4]*=10;g,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,seq,shift,hist=encode(x)
    obs=dict(cross=np.c_[m,seq],rotate=np.c_[m,shift],margins=m,histogram=np.c_[m,hist])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      edit_cheaper_than_hamming=int((seq[adj,1]>0).sum()),
      different_hist_words=int((seq[adj]!=hist[adj]).any(1).sum()),
      histogram_decisions_vs_margins=int(((pred['histogram']>p)!=(pred['margins']>p)).sum()),
      different_words=int((seq[adj]!=shift[adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
