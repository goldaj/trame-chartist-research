"""D1-891: transfer redundant return paths to UTC days."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from functools import cache
from research.trame_parallel.gram_return_redundant import reached,first, audit as synth
from research.trame_parallel.valid_redundant_density import ids,arcs
from research.trame_parallel.valid_midnight_marker import check_midnight
PROTOCOL="D1-891-preregistered"
W=24

@cache
def states(mask,at,anchor):
    if at==anchor:return (False,False,False)
    s={a for a in arcs if mask&ids[a]}
    route=reached(s,at,anchor)
    return route,(at,anchor) in s,route and all(reached(s-{a},at,anchor) for a in s)

def encode(x):
    firsts=np.zeros((len(x),3,4));last=np.zeros((len(x),2));hot=np.zeros((len(x),4))
    for j,row in enumerate(x):
        anchor=int(row[0]);prev=anchor;mask=0;event=[False]*3
        for k,r in enumerate(row[1:],2):
            r=int(r);mask|=ids.get((prev,r),0)
            for u,yes in enumerate(states(mask,r,anchor)):
                if yes and not event[u]:
                    firsts[j,u]=[k/W,mask.bit_count()/12.,(r//2)*2-1,(r%2)*2-1]
                    event[u]=True
            prev=r
        last[j]=(mask.bit_count()/12.,float(prev==anchor))
        for r in row:hot[j,r]+=1/W
    return firsts,last,hot

def check():
    check_midnight(1577836800)
    w=(0,1,0,1,2,0,1)
    f,_,_=encode([w,w+(0,)])
    np.testing.assert_array_equal(np.rint(f[:,:,0]*W),np.array([first(w)]*2))
    assert f[0,2,0]==7/W and f[0,0,0]==4/W
    np.testing.assert_array_equal(f[0],f[1])

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(W,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p[:,:,:4])&(p[:,:,:4]>0),p[:,:,:4],1.0)).transpose(2,0,1)
    body=(c-o)[:,1:];wl=(np.minimum(o,c)-l)>(h-np.maximum(o,c))
    bits=2*(body>0).astype(int);w=wl[:,1:].astype(int);lag=wl[:,:-1].astype(int)
    f,stats,hot=encode(bits+w);s,_,_=encode(bits+lag)
    common=np.c_[np.ones(len(end)),np.tanh(body.sum(1)/.05),np.tanh(abs(body).sum(1)/.05),stats,hot]
    x=f[:,2,:]
    return dict(front=np.c_[common,x],path=np.c_[common,f[:,0,:]],direct=np.c_[common,f[:,1,:]],
           simple=np.c_[common,np.zeros_like(x)],lag=np.c_[common,s[:,2,:]]),ok,x[:,0]>0

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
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
