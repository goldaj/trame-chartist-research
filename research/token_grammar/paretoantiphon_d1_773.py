"""D1-773: M1 Pareto response to the last earlier M3 Pareto call."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="79118c46772b286742d622c6fe4add78dcc8466e"
from research.token_grammar.tripareto_h1_855 import fields,glyph,check as check_trip

def antiphon(fast,slow,mode):
    n,w,d=fast.shape
    out=np.zeros((n,5));recent=np.full(n,-100);sign=np.zeros(n)
    for k in range(w):
        age=k-recent
        live=(out[:,0]==0)&(fast[:,k,0]>0)
        if mode!="fast_only":live&=(age>0)&(age<=4)
        if mode in ("full","fast_call"):live&=sign*fast[:,k,2]<0
        delay=np.zeros(n) if mode=="fast_only" else age/4
        x=np.c_[np.ones(n),np.full(n,(k+1)/48),fast[:,k,2],delay,fast[:,k,3:].mean(1)]
        out[live]=x[live]
        train=slow[:,k,0]>0
        recent[train]=k
        sign[train]=slow[train,k,2]
    return out


def check():
    check_trip()
    a=np.zeros((1,5,6));b=a.copy()
    b[0,0,[0,2]]=1
    a[0,0,[0,2]]=[1,-1]
    a[0,1,[0,2]]=[1,-1]
    z=antiphon(a,b,"full")
    assert z[0,0]==1 and z[0,1]==2/48 and z[0,2]==-1
    assert not antiphon(a[:,:1],b[:,:1],"full").any()
    w=a.copy();w[0,1,2]=1
    assert not antiphon(w,b,"full").any()
    a[0,3,:]=1;b[0,3,:]=1
    np.testing.assert_array_equal(z,antiphon(a,b,"full"))


def forms(ts,x,end):
    hits={k:np.zeros((len(end),5)) for k in ("full","fast_call","fast_only","plain")}
    valid=np.zeros(len(end),bool)
    ch1=np.zeros(len(end),int);ch3=ch1.copy()
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(1439,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix].reshape(-1,30,5)
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).reshape(-1,48*30*5).all(1)
        u,s1=fields(x0,1);v,s3=fields(x0,3)
        f=glyph(u,s1,1).reshape(-1,48,6)
        g=glyph(v,s3,3).reshape(-1,48,6)
        ch1[s]=(f[:,:,0]>0).sum(1)
        ch3[s]=(g[:,:,0]>0).sum(1)
        for key,b in (("full",g),("fast_call",f),("fast_only",g),("plain",g)):
            hits[key][s]=antiphon(f,b,key)
    return hits,valid,ch1,ch3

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
    a,v,c1,c3=forms(mt,mx,end)
    good=oo&v
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    mat=a
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(1440*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy()
            if eligible.any() and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      grammar_sha256=sha256(Path("research/token_grammar/tripareto_h1_855.py").read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,mean_close_minutes=age,calls_m3=int(c3[ii[adj]].sum()),calls_m1=int(c1[ii[adj]].sum()),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
