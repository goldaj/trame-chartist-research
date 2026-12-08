"""H1-636: precursor selects which sign recurrence closes the clause."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="97cc17a0decdda8b4b45b73a2e2dc5bfb985032a"
def parse(b,repeat):
    s=np.sign(b)
    prev=np.zeros(len(b));ended=np.zeros_like(b,dtype=bool)
    for i,cur in enumerate(s.T):
        z=prev*cur
        stop=np.where(repeat,z>0,z<0)
        ended[:,i]=stop
        prev=np.where(stop,0,np.where(cur==0,prev,cur))
    return ended
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.round(cl-op,12);pre=np.sign(b[:,:4]);f=b[:,4:12];s=np.sign(f)
    h=((pre>0).sum(1)<=2)&((pre<0).sum(1)<=2)
    k=pre[:,0]*pre[:,1]<0
    m=np.c_[b[:,12:].sum(1)/np.maximum(abs(b).sum(1),1e-14),s.mean(1),h,k]
    def features(ending):
        ii=np.arange(f.shape[1])
        last=np.where(ending,ii,-1).max(1)
        v=f*(ii>last[:,None])
        return np.c_[ending.mean(1),(7-last)/8,(ending*s).mean(1),v.sum(1)/np.maximum(abs(v).sum(1),1e-14)]
    a=parse(f,h);z=parse(f,k);u=parse(f,np.ones(len(x),bool));v=parse(f,np.zeros(len(x),bool))
    return m,features(a),features(z),features(u),features(v),a,(h!=k)
def check():
    a=np.array([[1.,-1,1,1,-1,0.,0.,0.]])
    u=parse(a,np.array([True]));v=parse(a,np.array([False]))
    assert np.flatnonzero(u[0]).tolist()==[3] and np.flatnonzero(v[0]).tolist()==[1,4]
    b=a.copy();b[:,4:]*=-1
    np.testing.assert_equal(parse(b,np.array([True]))[:,:4],u[:,:4])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);x[55:,:4]*=10;g,b=source(t,x,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,u,v,ends,route_diff=encode(x)
    obs=dict(cross=np.c_[m,f],rotation=np.c_[m,r],margins=m,repeat=np.c_[m,u],alternate=np.c_[m,v])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        adj|=te
        for kn,v in obs.items():pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      rule_changed=int(route_diff[adj].sum()),closed=int(ends[adj].sum()),open_tail=int((~ends[adj,-1]).sum()),
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotation"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
