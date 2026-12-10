"""D1-850: earliest conflict between two syntactic cancel rules."""
import sys
import numpy as np
import json
from hashlib import sha256
from pathlib import Path
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="5179e5cc14e3ec6fca51fab8582e6d79d323043e"

def parse(b,w,br,wr,step,mode):
    out=np.zeros(9)
    A=(b[1:]==b[:-1])&(b[1:]!=0)&(w[1:]==-w[:-1])&(w[1:]!=0)
    B=(w[1:]==w[:-1])&(w[1:]!=0)&(b[1:]==-b[:-1])&(b[1:]!=0)
    rule=A.astype(int)+2*B.astype(int)
    ok=(rule[:-1]>0)&(rule[1:]>0)
    ok&=(rule[:-1]==rule[1:]) if mode=="repeat" else (rule[:-1]!=rule[1:])
    if ok.any():
        i=int(ok.argmax()); j=i+2
        out[:]=[1,(j+1)*step/24,rule[i]/2,br[j],wr[j],b[i],w[i],
                (br[j]-br[i])/2,(wr[j]-wr[i])/2]
        if mode=="ablated":out[5:]=0
    return out

def block(x,step):
    z=x.reshape(-1,step,5)
    o=z[:,0,0];c=z[:,-1,3];h=z[:,:,1].max(1);l=z[:,:,2].min(1)
    h0=np.maximum(h-l,1e-12)
    return (c-o)/h0,(h-np.maximum(o,c)-np.minimum(o,c)+l)/h0


def check():
    b=np.array([1.,1.,-1.,-1.]);w=np.array([1.,-1.,-1.,1.])
    x=parse(b,w,b,w,1,"full")
    assert x[1]==3/24 and x[2]==.5
    np.testing.assert_array_equal(x,parse(b[:3],w[:3],b[:3],w[:3],1,"full"))
    assert parse(b[:3][::-1],w[:3][::-1],b[:3][::-1],w[:3][::-1],1,"full")[2]==1
    w[2]=1;b[2]=1
    assert not parse(b[:3],w[:3],b[:3],w[:3],1,"full").any()
    assert parse(b[:3],w[:3],b[:3],w[:3],1,"repeat")[0]
    x=np.array([[10.,14.,8.,12.,1.],[12.,15.,11.,14.,1.]])
    u=x.copy();u[:,:4]*=10
    np.testing.assert_allclose(block(x,1),block(u,1),atol=1e-12)

def forms(ts,x,end):
    hits={k:np.zeros((len(end),9)) for k in ("full","coarse","ablated","repeat")}
    good=np.zeros(len(end),bool)
    for i,t in enumerate(end):
        expect=t-tr.H1*np.arange(23,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expect),len(ts)-1)
        if not (ts[ix]==expect).all() or not np.isfinite(x[ix]).all():continue
        good[i]=True
        for step,k in ((1,"full"),(2,"coarse")):
            br,wr=block(x[ix],step)
            sym=lambda v: (v>.2).astype(int)-(v<-.2).astype(int)
            b,w=sym(br),sym(wr)
            hits[k][i]=parse(b,w,br,wr,step,k)
            if step==1:
                hits["ablated"][i]=parse(b,w,br,wr,step,"ablated")
                hits["repeat"][i]=parse(b,w,br,wr,step,"repeat")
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
