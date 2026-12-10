"""D1-854: first palindrome after collapsing adjacent duplicate types."""
import sys
import numpy as np
import json
from hashlib import sha256
from pathlib import Path
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="4427738d7b4a331c8834652859e8f38b63a27e65"

def scan(types,mode):
    a=[];starts=[]
    out=np.zeros(8)
    for k,t in enumerate(types):
        if mode!="raw" and a and t==a[-1]:continue
        a.append(t);starts.append(k)
        if len(a)<5:continue
        A,B,C,D,E=a[-5:]
        if A!=E or A in (B,C,D):continue
        if mode!="plain" and (B!=D or B==C):continue
        j0,j1,j2,j3,j4=starts[-5:]
        out[:]=[1,(k+1)/24,A//3-1,A%3-1,((j2-j1)-(j4-j3))/24,
                (j3-j2)/24,(j1-j0)/24,(k-j0+1)/(k+1)]
        if mode=="ablated":out[2:]=0
        break
    return out

def parse(x,mode):
    o,h,l,c,v=x.T
    types=3*(np.sign(c-o).astype(int)+1)+np.sign(h-np.maximum(o,c)-np.minimum(o,c)+l).astype(int)+1
    return scan(types,mode)

def check():
    a=[1,2,2,3,2,1]
    z=scan(a,"full")
    assert z[1]==6/24 and z[4]==1/24
    np.testing.assert_array_equal(z,scan(a+[1,5,4,8],"full"))
    assert not scan(a,"raw").any() and scan([1,2,3,2,1],"raw")[0]
    assert not scan([1,2,3,4,1],"full").any() and scan([1,2,3,4,1],"plain")[0]

def forms(ts,x,end):
    hits={k:np.zeros((len(end),8)) for k in ("full","raw","ablated","plain")}
    good=np.zeros(len(end),bool)
    for i,t in enumerate(end):
        expect=t-tr.H1*np.arange(23,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expect),len(ts)-1)
        if not (ts[ix]==expect).all() or not np.isfinite(x[ix]).all() or (x[ix,4]<0).any():continue
        good[i]=True
        for k in hits:hits[k][i]=parse(x[ix],k)
    return hits,good

def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    a,v=forms(ht,hx,end)
    good=oo&v
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    train_emissions={}
    mat=a
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(24*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy();train_emissions[k]=int(eligible.sum())
            if eligible.sum()>=40 and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    primary=adj&(mat["full"][ii,0]>0);overlap=primary&(mat["raw"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,train_emissions=train_emissions,mean_close_hours=age,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
