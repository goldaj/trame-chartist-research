"""H1-837: first new edge that closes a cycle among nine OHLC states."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="4debae6650fa3c38c5a892a311bdff44c1f74404"
def scan(q,step,mode="full",offset=0):
    n,w=q.shape;rows=np.arange(n)
    out=np.zeros((n,5)); ed=np.zeros((n,9,9),dtype=bool)
    ids=np.broadcast_to(np.arange(9),(n,9)).copy()
    see=np.zeros((n,9),dtype=bool)
    see[rows,q[:,0]]=True
    count=np.zeros(n,dtype=int)
    for k in range(1,w):
        a,b=q[:,k-1],q[:,k]
        x,y=b//3,b%3
        adj=abs(a//3-x)+abs(a%3-y)==1
        new=adj&~ed[rows,a,b]
        before=see[rows,b]
        see[rows,b]=True
        ia,ib=ids[rows,a],ids[rows,b]
        hit=new&(before if mode=="visit" else (ia==ib))&(out[:,0]==0)
        ed[rows[new],a[new],b[new]]=True
        ed[rows[new],b[new],a[new]]=True
        count+=new
        join=new&(ia!=ib)
        ids=np.where(join[:,None]&(ids==ib[:,None]),ia[:,None],ids)
        out[hit]=np.c_[np.ones(n),np.full(n,(k+1+offset)*step/60),x-1,y-1,count/12][hit]
    return out


def classify(a):
    o,h,l,c,v=np.moveaxis(a,-1,0)
    d=h-l
    b=np.divide(c-o,d,out=np.zeros_like(d),where=d>0)
    w=np.divide((h-np.maximum(o,c))-(np.minimum(o,c)-l),d,out=np.zeros_like(d),where=d>0)
    bin3=lambda r:(r>.2).astype(int)+(r>=-.2)
    return bin3(np.round(b,12)),bin3(np.round(w,12))


def check():
    a=np.array([[0,1,4,3,0]])
    z=scan(a,1)
    assert z[0,1]==5/60 and z[0,4]==4/12
    assert not scan(a[:,:4],1)[0,0]
    assert not scan(np.array([[0,1,4,1,0]]),1)[0,0]
    np.testing.assert_array_equal(z,scan(np.c_[a,[3]],1))
    b=np.array([[0,1,8,7,0,3,6,7]])
    assert scan(b,1,"visit")[0,0] and not scan(b,1)[0,0]


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,5)) for k in ("full","coarse","visit","shift")}
    ok=np.zeros(n,bool)
    for a in range(0,n,1600):
        s=slice(a,a+1600)
        times=end[s,None]-60*np.arange(30,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix][:,1:,:]
        ok[s]=(t[ix]==times).all(1)&(z[:,:,4]>0).any(1)
        zl=np.concatenate((np.log(z[:,:,:4]),z[:,:,4:5]),axis=2)
        b,w=classify(zl)
        mat["full"][s]=scan(3*b+w,1)
        mat["visit"][s]=scan(3*b+w,1,"visit")
        mat["shift"][s]=scan(3*b[:,1:]+w[:,:-1],1,offset=1)
        gr=zl.reshape(len(zl),6,5,5)
        agg=np.stack((gr[:,:,0,0],gr[:,:,:,1].max(2),gr[:,:,:,2].min(2),gr[:,:,-1,3],gr[:,:,:,4].sum(2)),axis=2)
        b,w=classify(agg)
        mat["coarse"][s]=scan(3*b+w,5)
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
                        median_edge_count=float(np.median(v[hit,4]*12)) if hit.any() else None,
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
