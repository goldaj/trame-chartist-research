"""H1-993: crossing-coupling budget under two unknown intrabar orders."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="H1-993-local-freeze"
W=10

def deltas(o,h,l,c,t):
    b=[z>t for z in (o,h,l,c)]
    x=(b[0]!=b[1]).astype(int)+(b[1]!=b[2])+(b[2]!=b[3])
    y=(b[0]!=b[2]).astype(int)+(b[2]!=b[1])+(b[1]!=b[3])
    return x-y

def scan(o,h,l,c,band):
    u=deltas(o,h,l,c,band);v=deltas(o,h,l,c,-band)
    assert np.isin(u,[-2,0,2]).all() and np.isin(v,[-2,0,2]).all() and (u*v>=0).all()
    aa=((u!=0)&(v==0)).cumsum(1);bb=((u==0)&(v!=0)).cumsum(1);cc=((u!=0)&(v!=0)).cumsum(1)
    n=np.arange(1,o.shape[1]+1)[None,:]
    num=cc*(cc+1);den=(aa+cc+1)*(bb+cc+1)
    masks=(((cc>=2)&(num*3>=den)),cc>=2,(aa+bb+cc)>=3,cc>0)
    out={}
    k=np.arange(len(o))
    for name,p in zip(("front","shared","marginal","first"),masks):
        p=p&(n>=4);j=p.argmax(1);z=p.any(1)
        f=np.c_[(j+1)/W,num[k,j]/den[k,j],cc[k,j]/W,(aa[k,j]-bb[k,j])/W]
        out[name]=f*z[:,None]
    return out

def check():
    o=np.array([[0,1,-2,1,-2,1]],dtype=float);c=np.array([[1,-2,1,-2,1,-2]],dtype=float)
    h=np.maximum(o,c);l=np.minimum(o,c)
    z=scan(o,h,l,c,.5)
    assert z["front"][0,0]==4/W
    np.testing.assert_array_equal(scan(o[:,:4],h[:,:4],l[:,:4],c[:,:4],.5)["front"],z["front"])

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(W,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p[:,:,:4])&(p[:,:,:4]>0),p[:,:,:4],1.0)).transpose(2,0,1)
    ok&=(h>=np.maximum(o,c)).all(1)&(l<=np.minimum(o,c)).all(1)
    h=np.maximum(h,np.maximum(o,c));l=np.minimum(l,np.minimum(o,c))
    ref=c[:,[0]]
    o,h,l,c=(x[:,1:]-ref for x in (o,h,l,c))
    f=scan(o,h,l,c,.003);alt=scan(o,h,l,c,.006)
    r=c-o
    m=np.c_[np.ones(len(end)),np.tanh(r.sum(1)/.05),np.tanh(abs(r).sum(1)/.05),
            (r>0).mean(1),np.tanh((h-l).mean(1)/.02),np.tanh(c[:,-1]/.02)]
    duration=f["front"].copy();duration[:,1:]=0
    f["duration"]=duration;f["wide"]=alt["front"];f["simple"]=np.zeros_like(duration)
    return {k:np.c_[m,v] for k,v in f.items()},ok,f["front"][:,0]>0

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
        mon=has[ii];counts[name]=int(mon.sum())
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
