"""H1-1027: GCD routing versus a fourth-event clock at identical coverage."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit



from research.token_grammar.nobeat_h1_1024 import W,words,coords,cuts

PROTOCOL="H1-1027-local-freeze"

def frontiers(w):
    g=cuts(w)[:,1]
    four=(w!=0).cumsum(1)==4
    raw=(four.argmax(1)+1)*four.any(1)
    return g,raw

def check():
    w=np.zeros((2,12),int)
    w[0,[0,2,4,6,9]]=1
    w[1,[0,1,3,6,9]]=-1
    np.testing.assert_equal(frontiers(w),([10,7],[7,7]))
    np.testing.assert_equal(frontiers(w[:,:9]),([0,7],[7,7]))
    np.testing.assert_equal(frontiers(-w),frontiers(w))

def make(t,rows,end):
    a,ok=words(t,rows,end)
    g,four=frontiers(a)
    cut=four*(g>0)
    m=np.c_[np.ones(len(a)),np.mean(a<0,1),np.mean(a==0,1),np.mean(a>0,1),np.mean(a[:,1:]!=a[:,:-1],1),a[:,-1]]
    primary=coords(a,g)
    duration=primary.copy();duration[:,1:]=0
    data=dict(front=primary,matched=coords(a,cut),duration=duration,event_all=coords(a,four),simple=np.zeros_like(primary))
    out={}
    for k,v in data.items():
        w=np.zeros((len(end),m.shape[1]+4));w[ok]=np.c_[m,v];out[k]=w
    return out,ok,out["front"][:,-4]>0

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-3*tr.H1);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.H1;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()))
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
