"""D1-852: disagreement between candle-count and signed-volume votes."""
import sys
import numpy as np
import json
from hashlib import sha256
from pathlib import Path
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="50972513f0cea3ff6d5dbd5d56bebd805ca45abb"

def parse(direction,volume,step,mode):
    out=np.zeros(8)
    for k in range(4,len(direction)+1):
        s,v=direction[:k],volume[:k]
        vv=v.sum()
        if vv<=0:continue
        w=v/vv; sv=s@w; svote=s.sum()
        if svote*sv>=-1e-12:continue
        j=int(np.argmax(v)); n2=svote-s[j]; d2=sv-s[j]*w[j]
        if mode!="plain" and n2*d2>=-1e-12:continue
        out[:]=[1,k*step/24,svote/k,sv,n2/(k-1),d2,w[j],j*step/24]
        if mode in ("plain","ablated"):out[4:]=0
        break
    return out

def check():
    s=np.array([1.,1.,1.,-1.,-1.,1.]);w=np.array([1.,1.,1.,8.,8.,100.])
    a=parse(s,w,1,"full")
    assert a[1]==5/24 and parse(s,w,1,"plain")[1]==4/24
    np.testing.assert_array_equal(a,parse(s[:5],w[:5],1,"full"))
    np.testing.assert_allclose(a,parse(s,73*w,1,"full"),atol=1e-12)
    assert not parse(s[:4],w[:4],1,"full").any()
    assert not parse(s,np.ones(len(s)),1,"full").any()

def forms(ts,x,end):
    hits={k:np.zeros((len(end),8)) for k in ("full","coarse","ablated","plain")}
    good=np.zeros(len(end),bool)
    for i,t in enumerate(end):
        expect=t-tr.H1*np.arange(23,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expect),len(ts)-1)
        if not (ts[ix]==expect).all() or not np.isfinite(x[ix]).all() or (x[ix,4]<0).any():continue
        good[i]=True
        for step,k in ((1,"full"),(2,"coarse")):
            z=x[ix].reshape(-1,step,5)
            direction=np.sign(z[:,-1,3]-z[:,0,0]);volume=z[:,:,4].sum(1)
            hits[k][i]=parse(direction,volume,step,k)
            if step==1:
                hits["ablated"][i]=parse(direction,volume,step,"ablated")
                hits["plain"][i]=parse(direction,volume,step,"plain")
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
    primary=adj&(mat["full"][ii,0]>0);overlap=primary&(mat["coarse"][ii,0]>0)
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
