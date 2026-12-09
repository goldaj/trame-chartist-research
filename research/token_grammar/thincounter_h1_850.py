"""H1-850: the middle run is longest in time and smallest in volume."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="5a736a5397e7280e7736998d57d5245a40faa1b4"
def scan(s,v,step,mode="full"):
    n,w=s.shape;out=np.zeros((n,5))
    active=np.zeros(n,bool);length=np.zeros(n,dtype=int);amount=np.zeros(n)
    ss=np.zeros((n,3),dtype=int);ll=ss.copy();vv=np.zeros((n,3))
    for k in range(1,w):
        now=s[:,k]
        change=now!=s[:,k-1]
        ended=change&active
        ss[ended]=np.c_[ss[ended,1:],s[ended,k-1]]
        ll[ended]=np.c_[ll[ended,1:],length[ended]]
        vv[ended]=np.c_[vv[ended,1:],amount[ended]]
        hit=ended&(out[:,0]==0)&(ss[:,0]==ss[:,2])&(ss[:,0]*ss[:,1]<0)&(vv>0).all(1)
        if mode!="volume":hit&=(ll[:,1]>ll[:,0])&(ll[:,1]>ll[:,2])
        if mode!="length":hit&=(vv[:,1]<vv[:,0])&(vv[:,1]<vv[:,2])
        ls=ll.sum(1);vs=vv.sum(1)
        a=np.divide(ll[:,1],ls,out=np.zeros(n),where=ls>0)
        b=np.divide(vv[:,1],vs,out=np.zeros(n),where=vs>0)
        out[hit]=np.c_[np.ones(n),np.full(n,k*step/60),ss[:,1],a,b][hit]
        start=change&(now!=0)
        keep=~change&active
        length=np.where(start,1,np.where(keep,length+1,0))
        amount=np.where(start,v[:,k],np.where(keep,amount+v[:,k],0.))
        active=start|keep
        clear=now==0
        ss[clear]=0;ll[clear]=0;vv[clear]=0
    return out


def check():
    s=np.array([[0,1,-1,-1,1,0]])
    v=np.array([[0.,8.,2.,1.,7.,0.]])
    z=scan(s,v,1)
    assert z[0,1]==5/60 and z[0,2]==-1 and z[0,3]==.5 and z[0,4]==1/6
    assert not scan(s[:,:5],v[:,:5],1)[0,0]
    t=s.copy();t[:,0]=1
    assert not scan(t,v,1)[0,0]
    np.testing.assert_array_equal(z,scan(np.c_[s,[1]],np.c_[v,[3]],1))


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,5)) for k in ("full","coarse","volume","length")}
    ok=np.zeros(n,bool)
    sign=lambda x:np.sign(np.round(x,12)).astype(int)
    for a in range(0,n,1600):
        s=slice(a,a+1600)
        times=end[s,None]-60*np.arange(35,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]; raw=z[:,1:,4]
        ok[s]=(t[ix]==times).all(1)&(raw[:,-30:]>0).any(1)
        lp=np.log(z[:,:,3]);m=sign(np.diff(lp,axis=1))[:,-31:]
        for mode in ("full","volume","length"):mat[mode][s]=scan(m,raw[:,-31:],1,mode)
        mat["coarse"][s]=scan(sign(np.diff(lp[:,::5],axis=1)),raw.reshape(-1,7,5).sum(2),5)
    return mat,ok


def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    mat,complete=make(mt,mx,end)
    ok=oo&complete
    embargo=stamp("2017-01-01")-20*tr.H1
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&ok
    rich=(ts<embargo)&ok
    adj=ok[ii];pp={"base":q.copy()};counts={}
    assert rich.sum()>short.sum()>15000 and adj.any()
    for name,qx in mat.items():
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            closed=qx[:,0]>0;c=closed[ii]&adj
            pp[k]=q.copy()
            if c.any() and (train&closed).any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,train&closed,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*60) if hit.any() else None,
                        median_middle_duration_share=float(np.median(v[hit,3])) if hit.any() else None,
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
