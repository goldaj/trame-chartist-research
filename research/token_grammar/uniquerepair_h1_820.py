"""H1-820: first unique deletion balancing two voices."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="10cf86ab1cbefb5f15f12477d1c73a781fb699e5"
def pack(body,wick,minute,mode="full"):
    n,w=body.shape
    out=np.zeros((n,5))
    rows=np.arange(n)
    v=wick if mode!="body" else np.zeros_like(wick)
    cc=np.zeros((n,9),int); first=np.full((n,9),-1)
    sb=np.zeros(n,int);sv=np.zeros(n,int)
    for k in range(w):
        s=(body[:,k]+1)*3+v[:,k]+1
        g=first[rows,s]<0
        first[rows[g],s[g]]=k
        cc[rows,s]+=1
        sb+=body[:,k];sv+=v[:,k]
        if k<3:continue
        potential=(abs(sb)<=1)&(abs(sv)<=1)&((sb!=0)|(sv!=0))&(out[:,0]==0)
        r=rows[potential]
        key=(sb[r]+1)*3+sv[r]+1
        ok=(cc[r,key]>=1) if mode=="any" else (cc[r,key]==1)
        ix=r[ok];j=first[ix,key[ok]]
        out[ix]=np.c_[np.ones(len(ix)),np.full(len(ix),(k+1)*minute/60),
                      (j+1)*minute/60,body[ix,j],wick[ix,j]]
        if out[:,0].all():break
    return out


def check():
    a=np.array([[-1,1,0,0,-1]]); b=np.array([[0,1,-1,-1,1]])
    x=pack(a,b,1)
    assert x[0,1]==5/60 and x[0,2]==1/60
    assert pack(a,b,1,"any")[0,1]==4/60
    np.testing.assert_array_equal(x,pack(np.c_[a,[0]],np.c_[b,[0]],1))


def make(t,x,end):
    n=len(end)
    mats={k:np.zeros((n,5)) for k in ("full","coarse","any","body")}
    ok=np.zeros(n,bool)
    for a in range(0,n,1600):
        s=slice(a,a+1600)
        times=end[s,None]-60*np.arange(59,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)&(z[:,:,4]>0).any(1)
        for step in (1,5):
            count=60//step
            o=z[:,::step,0];c=z[:,step-1::step,3]
            h=z[:,:,1].reshape(-1,count,step).max(2);l=z[:,:,2].reshape(-1,count,step).min(2)
            eps=o*1e-12
            sign=lambda vv: (vv>eps).astype(int)-(vv< -eps).astype(int)
            b=sign(c-o); v=sign((h-np.maximum(o,c))-(np.minimum(o,c)-l))
            if step==1:
                for k in ("full","any","body"):
                    mats[k][s]=pack(b,v,1,k)
            else:
                mats["coarse"][s]=pack(b,v,5)
    return mats,ok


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
            pp[k]=q.copy();pp[k][adj]=np.clip(q[adj]+.5*fit(qx,yy,train,ii[adj]),0,1)
    pp["cross"]=pp.pop("full_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*60),
                        median_pivot_min=float(np.median(v[hit,2])*60))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
