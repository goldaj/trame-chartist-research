"""D1-785: hinge decoders on a fixed unique-prefix grammar."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="f699e5ef0462f8cac355f570e225098e974db33e"
from research.token_grammar.prefixwitness_d1_784 import forms,check as check_prefix


def decode(x,mask):
    use=x[:,1:4];sx=x[:,4]
    step=np.zeros(len(x));ii=np.flatnonzero(x[:,0]>0);step[ii[1:]]=sx[ii[:-1]]
    hinges=[];knots=[]
    for j in range(use.shape[1]):
        v=use[mask,j]
        kj=np.unique(np.quantile(v,[.25,.5,.75]));kj=kj[(kj>v.min())&(kj<v.max())]
        knots.append(list(kj))
        hinges.extend(np.maximum(0.,use[:,j]-k) for k in kj)
    c=np.column_stack([use,*hinges])
    z=np.column_stack((c,sx))
    return dict(linear=x,additive=z,full=np.c_[z,c*sx[:,None]],lag=np.c_[z,c*step[:,None]]),knots


def check():
    check_prefix()
    x=np.array([[1,i,i,i,(-1.)**i] for i in range(8)])
    m=np.arange(8)<5
    a,k=decode(x,m)
    assert k==[[1,2,3]]*3
    assert a["additive"][3,3]==2 and a["additive"][0,3]==0
    assert a["lag"][0,-1]==0
    v=x.copy();v[7,1:4]=99
    b,k2=decode(v,m)
    assert k==k2
    for name in a:np.testing.assert_equal(a[name][:7],b[name][:7])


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
    adj=good[ii];pp={"base":q.copy()};detail={}
    qx=a["full"];closed=qx[:,0]>0;c=adj&closed[ii]
    for label,train in (("short",short),("long",rich)):
        eligible=train&closed
        loc=qx.copy();loc[~good]=0
        variants,knots=decode(loc,eligible)
        detail[label]={"knots":knots,"emissions":int(eligible.sum()),"dimensions":{}}
        for name,x in variants.items():
            k=name+"_"+label
            detail[label]["dimensions"][name]=x.shape[1]
            pp[k]=q.copy()
            if eligible.sum()>=40 and c.any():pp[k][c]=np.clip(q[c]+.5*fit(x,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),target_emissions=int(c.sum()),decoder=detail,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
