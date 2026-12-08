"""Encode a causal one-hour shock relay between two exchanges."""
import csv,json,zipfile
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.binance_full import name,load_month,MONTHS
PROTOCOL="ceb053a9e83ed1bd013af218a1437143259c00d1"

def load(folder):
    h={}; src={}
    for m in MONTHS:
        info,v=load_month(folder,m,False);src[m]=info["sha256"]
        nm=name(m)
        with zipfile.ZipFile(folder/nm) as z, z.open(nm.removesuffix(".zip")+".csv") as f:
            for row in csv.reader(line.decode("ascii") for line in f):
                k=int(row[0])//1000+tr.H1
                if k not in v: continue
                op,hi,lo,cl=map(float,row[1:5])
                assert cl==v[k] and k not in h
                if not(np.isfinite([op,hi,lo,cl]).all() and 0<lo<=min(op,cl) and max(op,cl)<=hi):continue
                h[k]=(op,hi,lo,cl)
    ts=np.array(sorted(h))
    return ts,np.array([h[i] for i in ts]),src

def gather(t,x,o):
    wanted=o[:,None]-np.arange(12,0,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return np.log(x[i,:4]),(t[i]==wanted).all(1)

def shock(a):
    r=np.round(a[:,:,3]-a[:,:,0],12)
    z=abs(r[:,8:])/np.maximum(np.median(abs(r[:,:8]),1,keepdims=True),1e-14)
    s=np.where(z>=2,np.sign(r[:,8:]),0)
    return s,z

def pack(x,y):
    return np.c_[x.mean(1),y.mean(1),x[:,-1],y[:,-1]],(x,y)

def relay(a,b):
    def f(x,y):
        ok=(x[:,:-1]!=0)&(y[:,:-1]==0)&(x[:,:-1]==y[:,1:])
        return np.where(ok,y[:,1:],0)
    return pack(f(a,b),f(b,a))

def sync(a,b,x,y):
    same=(a[:,1:]==b[:,1:])&(a[:,1:]!=0)
    return pack(np.where(same&(x[:,1:]>y[:,1:]),a[:,1:],0),
                np.where(same&(x[:,1:]<y[:,1:]),b[:,1:],0))

def check():
    a=np.array([[1,0,1,-1.],[1,0,0,1.]])
    b=np.array([[0,1,1,0.],[0,-1,0,0.]])
    z,(x,y)=relay(a,b)
    np.testing.assert_equal(x,[[1,0,0],[0,0,0]])
    np.testing.assert_equal(y,[[0,1,0],[0,0,0]])
    v=np.tile([0.,1.,-1.,.1],(2,12,1));v[0,-1,3]=.4
    np.testing.assert_allclose(shock(v)[1],shock(v+4)[1])
    ts=np.arange(20)*tr.H1;o=ts[[18]];v=np.exp(v.reshape(24,4)[:20])
    h,m=gather(ts,v,o);v[18:]*=7;h2,m2=gather(ts,v,o)
    assert m.all() and m2.all();np.testing.assert_equal(h,h2)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);bt,bx,src=load(Path("crossvenue02"));o=t-tr.H1
    a,m1=gather(ht,hx,o);b,m2=gather(bt,bx,o)
    ao,m3=gather(ht,hx,o-168*tr.H1);bo,m4=gather(bt,bx,o-168*tr.H1)
    sa,za=shock(a);sb,zb=shock(b);so,_=shock(bo)
    m=np.c_[(sa!=0).mean(1),(sb!=0).mean(1),sa.mean(1),sb.mean(1),sa[:,-1],sb[:,-1]]
    s,v=relay(sa,sb);f,u=sync(sa,sb,za,zb);old,w=relay(sa,so)
    ok=m1&m2&m3&m4
    obs=dict(cross=np.c_[m,s],same=np.c_[m,f],stale=np.c_[m,old],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for k,f in obs.items(): pred[k][ev]=tr.fit(f,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      binance_archive_sha256=src,
      events={k:dict(a=int(np.count_nonzero(c_[0][adj])),b=int(np.count_nonzero(c_[1][adj])),
                     positive=int(sum((z[adj]>0).sum() for z in c_)),
                     negative=int(sum((z[adj]<0).sum() for z in c_)))
           for k,c_ in (("current",v),("same",u),("stale",w))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
