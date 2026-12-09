"""D1-813: paired collapse of the convex upper and lower envelopes."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="6c87e9d084fceba1e2070eadd21163f55917bd91"
def drops(x,active,step,orientation):
    n,w=x.shape
    stack=np.zeros((n,w),int);height=np.zeros(n,int)
    cnt=np.zeros((n,w),int);depth=np.zeros((n,w))
    for j in range(w):
        allowed=active[:,j]
        while True:
            i=np.flatnonzero(allowed&(height>=2))
            if not len(i):break
            a=stack[i,height[i]-2];b=stack[i,height[i]-1]
            z=((x[i,j]-x[i,b])*(b-a)-(x[i,b]-x[i,a])*(j-b))*step
            hit=z*orientation>1e-12
            if not hit.any():break
            k=i[hit]
            depth[k,j]=(j-b[hit])*step/60
            cnt[k,j]+=1;height[k]-=1
            allow_mask=np.zeros(n,bool);allow_mask[k]=True
            allowed=allow_mask
        i=np.flatnonzero(active[:,j])
        stack[i,height[i]]=j;height[i]+=1
    return cnt,depth


def glyph(top,bottom,c,o,active,step,mode):
    n,w=top.shape
    if mode=="close":top=bottom=c
    a,u=drops(top,active,step,1)
    b,v=drops(bottom,active,step,-1)
    cand=(a>=2)&(b>=2)
    if mode!="any":cand&=a==b
    j=cand.argmax(1);hit=cand.any(1);i=np.arange(n)
    out=np.c_[hit,(j+1)*step/360,a[i,j]/w,b[i,j]/w,(u[i,j]+v[i,j])/2,np.sign(c[i,j]-o[i,j])]
    out[~hit]=0
    return out


def check():
    x=np.array([[3.,4.,4.,10.]])
    c=np.array([[0.,0.,0.,1.]])
    a=np.ones_like(x,bool)
    z=glyph(x,-x,c,np.zeros_like(c),a,1,"full")
    assert z.tolist()==[[1.,4/360,.5,.5,2/60,1.]]
    assert not glyph(x[:,:3],-x[:,:3],c[:,:3],np.zeros_like(c[:,:3]),a[:,:3],1,"full").any()
    assert not glyph(x,-x,c,np.zeros_like(c),a,1,"close").any()
    x=np.c_[x,[18.]];c=np.c_[c,[-3.]]
    q=glyph(x,-x,c,np.zeros_like(c),np.c_[a,[True]],1,"full")
    np.testing.assert_array_equal(q[:,[0,1,4,5]],z[:,[0,1,4,5]])


def fields(x,step):
    q=x.reshape(len(x),6,60//step,step,5)
    active=q[:,:,:,:,4]>0
    hi=np.where(active,q[:,:,:,:,1],-np.inf).max(3)
    lo=np.where(active,q[:,:,:,:,2],np.inf).min(3)
    n=60//step
    valid=active.any(3)
    return (np.log(np.where(valid,hi,1.)).reshape(-1,n),np.log(np.where(valid,lo,1.)).reshape(-1,n),
            np.log(q[:,:,:,-1,3]).reshape(-1,n),np.log(q[:,:,:,0,0]).reshape(-1,n),valid.reshape(-1,n))


def forms(ts,x,end):
    hits={k:np.zeros((len(end),6)) for k in ("full","coarse","any","close")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(359,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        u,v=fields(x0,1),fields(x0,5)
        for k,r,st,mode in (("full",u,1,"full"),("coarse",v,5,"full"),("any",u,1,"any"),("close",u,1,"close")):
            z=glyph(*r,st,mode).reshape(len(x0),6,6)
            flag=z[:,:,0]>0
            j=flag.argmax(1); f=z[np.arange(len(z)),j]
            f[:,1]+=j/6
            f[~flag.any(1)]=0
            hits[k][s]=f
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
