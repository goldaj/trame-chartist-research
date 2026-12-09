"""D1-786: exact exchange of candle rankings between two channels."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="fadde49d3c267eaf786a43a462048179dec44a64"
def scan(ret,vol,mode):
    n,w,_=ret.shape
    actual=vol
    if mode=="lag":vol=np.concatenate((np.zeros((n,1,3)),vol[:,:-1]),axis=1)
    sos=lambda x:np.argsort(np.argsort(x,axis=2,kind="stable"),axis=2,kind="stable")
    x=sos(ret);v=sos(vol)
    unique=lambda x:(np.diff(np.sort(x,axis=2),axis=2)>0).all(2)
    ok=(vol>0).all(2)&(actual>0).all(2)&unique(ret)&unique(vol)
    prevx=x[:,:-1];prevv=v[:,:-1]
    y=x[:,1:] if mode=="stay" else v[:,1:]
    z=v[:,1:] if mode=="stay" else x[:,1:]
    possible=ok[:,1:]&ok[:,:-1]&(prevx!=prevv).any(2)&(prevx==y).all(2)&(prevv==z).all(2)
    r=np.arange(n);j=possible.argmax(1);closed=possible.any(1)
    before=x[r,j];after=x[r,j+1]
    odd=((before[:,0]>before[:,1]).astype(int)+(before[:,0]>before[:,2])+(before[:,1]>before[:,2]))%2
    out=np.c_[closed,(j+2)/w,np.sign(ret[r,j+1,2]),np.sign(after[:,2]-before[:,2]),1-2*odd]
    out[~closed]=0
    return out


def check():
    p=np.array([[[0,1,2],[2,0,1],[1,2,0],[0,2,1.]]])
    v=np.array([[[3,1,2],[1,2,3],[2,3,1],[1,3,2.]]])
    q=scan(p,v,"full")
    assert q[0,0]==1 and q[0,1]==.5 and q[0,3]==-1
    v[0,2:]=0
    np.testing.assert_equal(q,scan(p,v,"full"))
    v[0,1]=v[0,0]
    assert not scan(p,v,"full").any()


def parts(x,step):
    z=x.reshape(-1,360//(3*step),3,step,5)
    r=np.round(np.log(z[:,:,:,-1,3])-np.log(z[:,:,:,0,0]),12)
    return r,z[...,4].sum(3)


def forms(ts,x,end):
    hits={k:np.zeros((len(end),5)) for k in ("full","coarse","stay","lag")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(359,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        u=parts(x0,1);v=parts(x0,5)
        for k,r,mode in (("full",u,"full"),("stay",u,"stay"),("lag",u,"lag"),("coarse",v,"full")):
            hits[k][s]=scan(*r,mode)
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
        counts[name]=int(closed.sum());age[name]=float(360*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy();train_emissions[k]=int(eligible.sum())
            if eligible.sum()>=40 and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,train_emissions=train_emissions,mean_close_minutes=age,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
