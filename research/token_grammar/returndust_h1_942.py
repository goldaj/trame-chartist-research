"""H1-942: timestamped energy of three excursions in an integer walk."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="af4a41788ede90acd38345d118a23b10bc7faca5b352265d56baccbe43105cbb"

def energy(d):
    e=d*d
    return e.sum(1),e@np.arange(1,d.shape[1]+1)

def scan(d,mode):
    n,L=d.shape
    out=np.zeros((n,8))
    path=d.cumsum(1)
    peak=np.zeros(n)
    sign=np.zeros(n)
    count=np.zeros(n,int)
    amps=np.zeros((n,3))
    for k in range(L):
        v=path[:,k]
        start=(v!=0)&(peak==0)
        sign[start]=np.sign(v[start]);peak=np.maximum(peak,abs(v))
        done=(v==0)&(peak>0)&(count<3)
        rows=np.flatnonzero(done)
        amps[rows,count[rows]]=peak[rows];count[rows]+=1
        closes=done&(count==3)
        if mode!="any":closes&=amps.max(1)>amps.min(1)
        ix=np.flatnonzero(closes)
        a=d[ix,:k+1]
        if mode=="permuted":
            perm=np.arange(k+1)
            for i in (0,1):perm[i::2]=perm[i::2][::-1]
            a=a[:,perm]
        E,P=energy(a)
        pos=P/np.maximum(E,1)/(k+1)
        if mode=="masked":pos*=0
        out[ix]=np.c_[np.ones(len(ix)),np.full(len(ix),(k+1)/12),np.sort(amps[ix],axis=1)/36,
                      sign[ix],E/(9*(k+1)),pos]
        peak[v==0]=0
    return out

def parse(x,mode):
    o,h,l,c=x[:,:,0],x[:,:,1],x[:,:,2],x[:,:,3]
    b=c-o;q=np.minimum(1,abs(b)/np.maximum(h-l,1e-12))
    d=(np.sign(b)*np.minimum(3,np.floor(3*q)+1)).astype(int)
    return scan(d,mode)

def check():
    vals=np.array([[0,1,0,1,0,2,0,3,4],[0,1,0,2,0,1,0,3,4]])
    d=np.diff(vals,axis=1)
    E,P=energy(d);assert E.tolist()==[22,22] and P.tolist()==[125,113]
    z=scan(d,"timed")
    assert (z[:,1]==.5).all() and z[0,-1]!=z[1,-1]
    np.testing.assert_array_equal(z[:,:-1],scan(d,"masked")[:,:-1])
    np.testing.assert_array_equal(z,scan(d[:,:6],"timed"))
    a=np.array([[1,-1,1,-1,1,-1]])
    assert not scan(a,"timed").any() and scan(a,"any")[0,0]

def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,8)) for k in ("timed","masked","any","permuted")}
    ok=np.zeros(n,bool)
    for a in range(0,n,2048):
        s=slice(a,a+2048)
        times=end[s,None]-tr.H1*np.arange(11,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1);z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        for k in mat:mat[k][s]=parse(z,k)
    return mat,ok

def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    mat,complete=make(ht,hx,end)
    ok=oo&complete
    embargo=stamp("2017-01-01")-20*tr.H1
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&ok
    rich=(ts<embargo)&ok
    adj=ok[ii];pp={"base":q.copy()}
    assert rich.sum()>short.sum()>15000 and adj.any()
    for name,qx in mat.items():
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            closed=qx[:,0]>0;c=closed[ii]&adj
            pp[k]=q.copy()
            if c.any() and (train&closed).sum()>=40:pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,train&closed,ii[c]),0,1)
    pp["cross"]=pp.pop("timed_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_hours=float(np.median(v[hit,1])*12) if hit.any() else None,
                        
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    primary=adj&(mat["timed"][ii,0]>0)
    overlap=primary&(mat["any"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    correct=(pp["cross"]>p)==y; refok=(q>p)==y
    result["decision_changes"]={"repairs":int((correct&~refok).sum()),"degradations":int((~correct&refok).sum())}
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
