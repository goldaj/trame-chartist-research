"""H1-976: four quotient fields at fixed HARMONIC-ROOTS cuts."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.token_grammar.harmonic_h1_975 import clocks,check as check_base,W
from research.trame_parallel.gram_harmonic_quotient import quotient,pack
PROTOCOL="H1-976-local-freeze"

def local(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(W-1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p[:,:,:4])&(p[:,:,:4]>0),p[:,:,:4],1.0)).transpose(2,0,1)
    body=c-o;s=np.sign(np.round(body,12)).astype(int)
    states,(total,time,par,active)=clocks(s)
    den=np.maximum(abs(body).sum(1),1e-12)
    m=np.c_[np.ones(len(end)),np.tanh(body.sum(1)/.1),np.tanh(abs(body).sum(1)/.1),
            total[:,-1]/W,time[:,-1]/W**2,par[:,-1]/W,active[:,-1]/W]
    b=states["front"];hit=b.any(1);j=b.argmax(1);ii=np.arange(len(end))
    common=np.c_[m,np.c_[(j+1)/W,s[ii,j],active[ii,j]/W,
                np.tanh(np.cumsum(body,axis=1)[ii,j]/.05)]*hit[:,None]]
    q=np.zeros((len(end),4));walk=q.copy()
    for i in np.flatnonzero(hit&ok):
        word=list(map(int,s[i,:j[i]+1]))
        q[i]=pack(quotient(word))
        walk[i]=pack(list(map(int,np.cumsum(word))))
    scale=np.array([1.,W,W,W])
    return common,q/scale,walk/scale,ok,hit

def check():
    check_base()
    a=[0,0,-1,1,1,-1];b=[-1,1,0,0,1,-1]
    assert pack(quotient(a))!=pack(quotient(b))
    assert pack(quotient(a))==pack(quotient(a[::-1]))

def make(t,rows,end):
    m,q,w,ok,h=local(t,rows,end)
    _,ql,_,bad,_=local(t,rows,end-tr.DAY)
    zero=np.zeros_like(q)
    return dict(front=np.c_[m,q],walk=np.c_[m,w],simple=np.c_[m,zero],
                lag=np.c_[m,ql*h[:,None]]),ok&bad,h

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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
