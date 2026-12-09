"""D1-770: a scheduled dual-price vote inspired by partitioned benchmarks."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="35a4d8f28b872b0f2a2ffe6658a0619993459326"
def ends(t,hour):
    from datetime import datetime,timezone
    from zoneinfo import ZoneInfo
    out=[]
    for q in t:
        d=datetime.fromtimestamp(int(q)-1,timezone.utc)
        d=d.replace(hour=hour,minute=0,second=0,microsecond=0,tzinfo=ZoneInfo("Europe/London"))
        out.append(int(d.timestamp()))
    return np.array(out)

def weighted(close,v):
    i=np.argsort(close,axis=-1,kind="stable")
    f=np.take_along_axis(v,i,axis=-1).cumsum(-1)
    j=(f>=f[...,-1:]/2).argmax(-1,keepdims=True)
    s=np.take_along_axis(close,i,axis=-1)
    return np.take_along_axis(s,j,axis=-1)[...,0]

def read_vote(z,term=False):
    n,w,k=z.shape
    assert w%5==0
    close=z[:,:,3];v=z[:,:,4]
    groups=weighted(close.reshape(n,-1,5),v.reshape(n,-1,5))
    a=z[:,0,0]
    out=np.zeros((n,5))
    for j in range(2,w//5+1):
        if term and j<w//5:continue
        mu=groups[:,:j].mean(1)
        whole=weighted(close[:,:j*5],v[:,:j*5])
        move0=np.round(mu/a-1,12);move1=np.round(whole/a-1,12)
        hit=(move0*move1<0)&(out[:,0]==0)
        x=np.c_[np.ones(n),np.full(n,j/12),np.sign(move0),
                np.clip(move0,-.01,.01)/.01,np.clip(move1,-.01,.01)/.01]
        out[hit]=x[hit]
    return out


def forms(ts,x,t):
    e=ends(t,16)
    a={}
    good=np.ones(len(t),bool)
    for k,end in (("full",e),("prior",ends(t,14)),("fixed",t-8*3600),("term",e)):
        expected=end[:,None]-60*np.arange(59,-1,-1)
        i=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        z=x[i]
        v=z[:,:,4].reshape(-1,12,5)
        good&=(ts[i]==expected).all(1)&(v.sum(2)>0).all(1)
        a[k]=read_vote(z,k=="term")
    return a,good,e!=t-8*3600


def check():
    x=np.ones((1,15,5));x[:,:,0]=10
    x[0,:5,3]=8;x[0,5:10,3]=13;x[0,10:,3]=4
    x[0,:5,4]=10
    z=read_vote(x)
    assert z[0,1]==2/12 and z[0,2]==1
    assert not read_vote(x[:,:5]).any()
    np.testing.assert_array_equal(z,read_vote(x[:,:10]))
    t=np.array([np.datetime64("2018-01-03","s"),np.datetime64("2018-07-03","s")]).astype(int)
    np.testing.assert_array_equal(t-ends(t,16),[8*3600,9*3600])

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2016-12-03"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    a,v,dst=forms(mt,mx,end)
    good=oo&v
    b2019=stamp("2019-01-01")
    embargo=b2019-20*tr.DAY
    short=(ts>=stamp("2018-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii]&(t>=b2019);pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>300 and adj.sum()>1000
    mat=a
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(60*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy()
            if eligible.any() and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),n_dst=int((adj&dst[ii]).sum()),counts=counts,mean_close_minutes=age,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
