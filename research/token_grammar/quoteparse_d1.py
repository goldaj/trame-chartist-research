"""D1-583: an exact small quotation grammar, emitting after a bounded buffer."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="0c3579375f3d43574c6088ba0df6365e58b01eb8"
def vocab(x):return {tuple(x[i:i+3]) for i in range(len(x)-2)}
def parse(x,d,fixed=False):
    buf=[];out=[]
    for j,b in enumerate(x):
        buf.append((j,int(b)))
        if len(buf)<3:continue
        vals=tuple(v for _,v in buf)
        quote=vals in d
        n=3 if quote or fixed else 1
        out.append((j,quote,tuple(buf[:n])))
        buf=buf[n:]
    assert sorted([i for _,_,x in out for i,_ in x]+[i for i,_ in buf])==list(range(len(x)))
    return out,buf
def pack(o,b,k=8):
    q=sum(len(x) for _,ok,x in o if ok);l=k-q-len(b)
    last=max((j for j,ok,_ in o if ok),default=-1)
    return [q/k,l/k,(k-1-last)/k,sum(v for _,ok,x in o if ok for _,v in x)/k]
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.round(cl-op,12); span=np.round(hi-lo,12)
    z=np.where(abs(b)>.1*span,np.sign(b),0).astype(int)
    a,c=z[:,:8],z[:,8:]
    m=np.c_[a.mean(1),c.mean(1),abs(a).mean(1),abs(c).mean(1)]
    f,r,u=[],[],[]
    for p,w in zip(a,c):
        d=vocab(p);dr={a[::-1] for a in d}
        assert len(d)==len(dr)
        f.append(pack(*parse(w,d)));r.append(pack(*parse(w,dr)));u.append(pack(*parse(w,d,True)))
    return m,np.asarray(f),np.asarray(r),np.asarray(u)
def check():
    d=vocab([1,1,-1,-1,-1,-1,-1,-1]);w=[1,1,-1,-1,1,1,-1,0];dr={a[::-1] for a in d}
    assert parse(w,d)[0][0][:2]==(2,True) and parse(w,dr)[0][0][:2]==(2,False)
    for book,fixed in ((d,False),(dr,False),(d,True)):
        trace,buf=parse(w,book,fixed)
        for k in range(len(w)+1):assert parse(w[:k],book,fixed)[0]==[e for e in trace if e[0]<k]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,seq,shift,reverse=encode(x)
    obs=dict(cross=np.c_[m,seq],reversed=np.c_[m,shift],margins=m,fixed=np.c_[m,reverse])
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
      quoted_origins=int((seq[adj,0]>0).sum()),quoted_letters=int(round(8*seq[adj,0].sum())),
      pending_origins=int((seq[adj,:2].sum(1)<1).sum()),
      different_words=int((seq[adj]!=shift[adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_reversed=int(((pred["cross"]>p)!=(pred["reversed"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
