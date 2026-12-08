"""H1-539: cumulative trade count sets a clause boundary."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.s3r_exotic.binance_flows import load_flows,window,check as check_source
PROTOCOL="fbd7c206ca16968812f7d24e1a48523b7f3bb17e"
def border(x):
    limit=2*np.median(x[:,:8],axis=1)
    g=np.cumsum(x[:,8:],axis=1)>=limit[:,None]
    return np.where(g.any(1),g.argmax(1)+1,0)
def flow(x,m):
    v=x[:,:,0]*m;n=(2*x[:,:,1]-x[:,:,0])*m;d=v.sum(1)
    return np.divide(n.sum(1),d,out=np.zeros(len(d)),where=d>0)
def cut(x,j):
    k=np.arange(8)[None,:]<j[:,None]
    return np.c_[j/8,flow(x[:,8:],k),flow(x[:,8:],~k)]
def encode(x):
    xx=x[:,::-1];v,n=xx[:,:,0],xx[:,:,2]
    j,k=border(n),border(v)
    m=np.c_[flow(xx[:,:8],1),flow(xx[:,8:],1),(xx[:,:8,3]>0).mean(1),(xx[:,8:,3]>0).mean(1)]
    return m,cut(xx,j),cut(xx,k),cut(xx,np.full(len(x),2)),((v>0)&(n>0)).all(1),j,k
def check():
    check_source()
    x=np.tile([12.,8.,3.,1.],(1,16,1));x[0,7,2]=8
    m,z,w,o,ok,j,k=encode(x);assert ok.all() and j[0]==1 and k[0]==2
    x[0,:8,2]=.1;assert encode(x)[-2][0]==0
    tape={i*tr.H1:(3,1,1,1) for i in range(50)};o=np.array([40])*tr.H1
    a,m=window(o-tr.H1,tape,16);tape[40*tr.H1]=(1,0,1,-1)
    b,n=window(o-tr.H1,tape,16);assert m.all() and n.all()
    np.testing.assert_equal(a,b);del tape[39*tr.H1];assert not window(o-tr.H1,tape,16)[1].any()
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    tape,src,bad=load_flows(Path("crossvenue02"));x,ok=window(t-2*tr.H1,tape,16)
    m,z,w,v,pv,j,k=encode(x);ok&=pv
    obs=dict(cross=np.c_[m,z],volume=np.c_[m,w],fixed=np.c_[m,v],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      binance_archive_sha256=src,binance_bad_rows=bad,
      differing_bounds=int((j[adj]!=k[adj]).sum()),
      closed_coverage={n:float((u[adj]>0).mean()) for n,u in (("count",j),("volume",k))},
      decisions_vs_volume=int(((pred["cross"]>p)!=(pred["volume"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
