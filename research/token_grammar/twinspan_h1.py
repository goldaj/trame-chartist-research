"""Inter-market interval letters, with a choice of causal coordinate frame."""
import csv,json,zipfile
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.binance_full import name,load_month,MONTHS
PROTOCOL="966c3b3873ae91b37d3180151c77bb945f6d113a"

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

def pack(a,b):
    base=np.median(b[:,:8,3]-a[:,:8,3],axis=1)
    a=a[:,8:];b=b[:,8:]
    def f(u,v):
        x,y=u[:,:,2],u[:,:,1];z,w=v[:,:,2],v[:,:,1]
        rng=np.maximum(np.maximum(y,w)-np.minimum(x,z),1e-14)
        inter=np.maximum(np.minimum(y,w)-np.maximum(x,z),0)/rng
        asym=(np.maximum(w-y,0)-np.maximum(x-z,0))/rng
        center=(w+z-y-x)/(2*rng)
        glyph=(z<x).astype(int)+2*(w>y)
        return np.c_[inter.mean(1),inter[:,-1],asym.mean(1),asym[:,-1],
            center.mean(1),center[:,-1],np.column_stack([(glyph==k).mean(1) for k in range(4)]),
            np.eye(4)[glyph[:,-1]]],inter
    adj=b-base[:,None,None]
    z,over=f(a,adj);o,_=f(a-a[:,:,0,None],b-b[:,:,0,None])
    ar=a[:,:,1]-a[:,:,2];br=b[:,:,1]-b[:,:,2]
    width=(br-ar)/np.maximum(br+ar,1e-14)
    cd=np.clip((adj[:,:,3]-a[:,:,3])/np.maximum(br+ar,1e-14),-2,2)/2
    marg=np.c_[width.mean(1),width[:,-1],cd.mean(1),cd[:,-1],
             np.sign(a[:,:,3]-a[:,:,0]).mean(1),np.sign(b[:,:,3]-b[:,:,0]).mean(1)]
    return marg,z,o,over

def check():
    a=np.tile([0.,1.,-1.,0.],(2,12,1));b=a.copy()
    b[0,-1,1]=1.7;b[1,-1,2]=-1.7
    m,z,_,_=pack(a,b)
    np.testing.assert_equal(m[0],m[1]);assert not np.array_equal(z[0],z[1])
    np.testing.assert_allclose(pack(a+3,b-4)[1],z,atol=1e-14)
    ts=np.arange(20)*tr.H1;x=np.exp(a.reshape(24,4)[:20]);o=ts[[18]]
    before,c=gather(ts,x,o);x[18:]*=5;after,d=gather(ts,x,o)
    assert c.all() and d.all();np.testing.assert_equal(before,after)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);bt,bx,src=load(Path("crossvenue02"));o=t-tr.H1
    a,m1=gather(ht,hx,o);b,m2=gather(bt,bx,o)
    ao,m3=gather(ht,hx,o-168*tr.H1);bo,m4=gather(bt,bx,o-168*tr.H1)
    m,s,f,over=pack(a,b);_,old,_,_=pack(ao,bo)
    ok=m1&m2&m3&m4
    obs=dict(cross=np.c_[m,s],open_frame=np.c_[m,f],stale=np.c_[m,old],margins=m)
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
      binance_archive_sha256=src,mean_overlap=float(over[adj].mean()),latest_disjoint=int((over[adj,-1]==0).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
