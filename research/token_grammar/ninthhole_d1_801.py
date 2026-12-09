"""D1-801: first mirror revisit around a missing grid cell."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="59c7f83c12510f702a6374d25300859923fb977d"
from research.token_grammar.typecapture_h1_886 import fields

def punctuation(s,active,step,mode):
    n,w=s.shape
    counts=np.zeros((n,9),int)
    filled=np.zeros(n,int); lim=np.full(n,-1)
    out=np.zeros((n,6));r=np.arange(n)
    for j in range(w):
        p=s[:,j];act=active[:,j]
        old=counts[r,p]
        new=act&(old==0)
        if mode=="entry":
            counts[r[act],p[act]]+=1
            filled+=new
            hit=(out[:,0]==0)&(filled==8)&new
            lim=np.where(hit,j,lim)
        else:
            hit=(out[:,0]==0)&(filled==8)&act&(old>0)
        hole=(counts==0).argmax(1)
        mirror=8-hole
        if mode=="full":hit&=p==mirror
        if mode!="entry":
            counts[r[act],p[act]]+=1
            filled+=new
            lim=np.where((filled==8)&(lim<0),j,lim)
        v=np.c_[np.ones(n),np.full(n,(j+1)*step/90),hole//3-1,hole%3-1,
                  counts[r,mirror]/max(1,j+1),(j-lim)/max(1,j+1)]
        out[hit]=v[hit]
    return out


def check():
    a=np.array([[0,1,2,3,4,5,6,7,0]])
    ok=np.ones_like(a,bool)
    f=punctuation(a,ok,1,"full")
    assert f.tolist()==[[1.,9/90,1.,1.,2/9,1/9]]
    b=a.copy();b[0,-1]=8
    assert not punctuation(b,ok,1,"full").any()
    b[0,-1]=7
    assert not punctuation(b,ok,1,"full").any()
    assert punctuation(b,ok,1,"any")[0,1]==9/90
    np.testing.assert_array_equal(f,punctuation(np.c_[a,[8]],np.c_[ok,[True]],1,"full"))
    assert punctuation(b,ok,1,"entry")[0,1]==8/90


def forms(ts,x,end):
    hits={k:np.zeros((len(end),6)) for k in ("full","coarse","any","entry")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(89,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        u,v,m=fields(x0,1); z=3*(u+1)+v+1
        for k in ("full","any","entry"):hits[k][s]=punctuation(z,m,1,k)
        u,v,m=fields(x0,5);hits["coarse"][s]=punctuation(3*(u+1)+v+1,m,5,"full")
    return hits,valid


def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    a,v=forms(mt,mx,end)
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
        counts[name]=int(closed.sum());age[name]=float(90*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy();train_emissions[k]=int(eligible.sum())
            if eligible.sum()>=40 and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    primary=adj&(mat["full"][ii,0]>0);overlap=primary&(mat["coarse"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,train_emissions=train_emissions,mean_close_minutes=age,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
