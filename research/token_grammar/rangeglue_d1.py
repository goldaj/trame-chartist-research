"""Adjacency segmentation with strictly causal in-range bridges."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.ethpunct_d1 import gather
from research.token_grammar.wickchoir import read,summary
PROTOCOL="d727ec7bde3d28b1a3205ad67f44e15c7fc2d364"
def margins(body):
    return body.sum(1)/np.maximum(abs(body).sum(1),1e-14)
def partition(c,body):
    j=np.arange(1,16);end=np.where(c,j,0).max(1)
    frag=np.where(np.arange(16)>=end[:,None],body,0.)
    return np.c_[c.mean(1),(16-end)/16,margins(frag)]
def encode(x):
    op,hi,lo,cl=x[:,:,:4].transpose(2,0,1)
    def overlap(a,b,c,d):return (a<=d)&(c<=b)
    l,r=np.arange(8,23),np.arange(9,24)
    dis=~overlap(lo[:,l],hi[:,l],lo[:,r],hi[:,r])
    def tape(shift):
        h=l[:,None]-np.arange(4,0,-1)-shift
        a,b=lo[:,h].min(2),hi[:,h].max(2)
        return overlap(lo[:,l],hi[:,l],a,b)&overlap(lo[:,r],hi[:,r],a,b)
    proved,stale=dis&tape(0),dis&tape(4)
    t=np.round(np.log(np.maximum(cl[:,8:],1e-14)/np.maximum(op[:,8:],1e-14)),12)
    m=np.c_[dis.mean(1),margins(t),np.sign(t[:,-1])]
    return m,partition(dis&~proved,t),partition(dis&~stale,t),partition(dis,t),proved,stale
def check():
    x=np.tile([1.,10.,0.,1.,1.],(1,24,1))
    x[0,:4,1]=1.5;x[0,8:10,1:3]=[[2,1],[5,4]]
    a,b,c,d,f,g=encode(x);assert f[0,0] and not g[0,0]
    t=np.arange(100)*tr.H1;x=np.tile([1.,2.,.5,1.1,1.],(100,1));o=t[[90]]-2*tr.H1
    f,k=gather(t,x,o,24);x[89:]*=30;v,h=gather(t,x,o,24)
    assert h.all() and k.all();np.testing.assert_equal(encode(f),encode(v))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=gather(ht,hx,t-tr.DAY-2*tr.H1,24);m,f,r,s,bridge,stale=encode(x)
    obs=dict(cross=np.c_[m,f],lag=np.c_[m,r],unbridged=np.c_[m,s],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);te=ok&(mo==month)
        if train.sum()<90 or not te.any(): continue
        adj|=te
        for kn,v in obs.items(): pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      bridge_count=int(bridge[adj].sum()),stale_count=int(stale[adj].sum()),bridged_days=int(bridge[adj].any(1).sum()),
      word_diff=int((f[adj]!=r[adj]).any(1).sum()),changed_vs_lag=int(((pred["cross"]>p)!=(pred["lag"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
