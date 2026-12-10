"""Nonlinear readout of the identical H1-938 glyphs."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.affinebreak_h1_938 import make,tr,read,gather,fit,summary
PIN="6509d1a91ed4281ce6bfd7e3d3f3e172f338dc0eeffd0d618a5fea04b9652a96"
SEEDS=(83,149,251)

def rf(x,live,y,test,d,seed):
    a=x[live]
    mu=a.mean(0);sd=np.maximum(.1,a.std(0))
    r=np.random.default_rng(seed)
    W=r.normal(size=(64,a.shape[1]))[:d].T/np.sqrt(a.shape[1])
    phase=r.uniform(0,2*np.pi,64)[:d]
    f=np.sqrt(2/d)*np.cos(((x-mu)/sd)@W+phase)
    return fit(f,y,live,test)

def check():
    x=np.arange(80,dtype=float).reshape(10,8)
    y=(np.arange(10)%2==0)
    train=np.arange(10)<6;ev=np.array([7,8])
    a=rf(x,train,y,ev,16,SEEDS[0])
    x[-1]*=17;y[-1]=~y[-1]
    np.testing.assert_array_equal(a,rf(x,train,y,ev,16,SEEDS[0]))

def run(archive):
    check();root=Path(".");f=root/"input"
    assert sha256(archive.read_bytes()).hexdigest()==PIN
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    h,ok=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=h[:,-1]>h[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    x,good=make(ht,hx,ts-3*tr.H1);x=x["odd"]
    event=(x[:,0]>0)&ok&good
    match=event[ii];ev=ii[match]
    assert len(ev)==3974
    train=(ts<stamp("2017-01-01")-20*tr.H1)&event
    short=train&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()}
    with np.load(archive,allow_pickle=False) as d:
        for key,z in (("t",t),("base",q),("y",y)):np.testing.assert_array_equal(d[key],z)
        for label,mask,key in (("long",train,"cross"),("short",short,"odd_short")):
            pp["native_"+label]=q.copy();pp["native_"+label][match]=np.clip(q[match]+.5*fit(x,yy,mask,ev),0,1)
            np.testing.assert_array_equal(pp["native_"+label],d[key])
            for size in (16,64):
                scores=np.stack([np.clip(q[match]+.5*rf(x,mask,yy,ev,size,s),0,1) for s in SEEDS])
                name="cross" if size==64 and label=="long" else f"fourier{size}_{label}"
                pp[name]=q.copy();pp[name][match]=scores.mean(0)
    out={"n_event":len(ev),"training_long":int(train.sum()),"training_short":int(short.sum()),
         "seed":SEEDS,"archive_sha256":PIN,"reference_sha256":base,"h1_sha256":tr.SOURCE,
         "scores":summary(t,y,p,pp)}
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":run(Path(sys.argv[1]))
