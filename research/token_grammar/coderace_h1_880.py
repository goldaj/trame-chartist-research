"""H1-880: code-length preference changes after a fixed prefix."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="dcbb355afb7d74c1a72e88d2b58e5fe54d2b67bb"
def finished(diff,was,n,is_new,mode):
    s=np.where(abs(diff)>=1,np.sign(diff),0)
    ok=(n>=8)&is_new&(s!=0)
    hit=ok if mode=="first" else ok&(s*was<0)
    was=np.where(ok&(was==0),s,was)
    return hit,was,s


def glyph(b,w,active,step,mode):
    n,jmax=b.shape;r=np.arange(n)
    out=np.zeros((n,6));cnt=np.ones((n,2,3,3),float);cost=np.zeros((n,2))
    pb=np.ones(n,int);pw=np.ones(n,int);ww=np.ones(n,int)
    seen=np.zeros(n,bool);num=np.zeros(n);initial=np.zeros(n)
    for k in range(jmax):
        v=b[:,k]+1;a=active[:,k]
        route=np.column_stack((pb,ww if mode=="lag" else pw))
        c=cnt[r[:,None],np.arange(2),route]
        p=c[r[:,None],np.arange(2),v[:,None]]/c.sum(2)
        enc=a&seen
        cost[enc]-=np.log2(p[enc]);num+=enc
        rr=np.flatnonzero(enc)
        cnt[rr[:,None],np.arange(2),route[rr],v[rr,None]]+=1
        hit,initial,ss=finished(cost[:,0]-cost[:,1],initial,num,enc,mode)
        hit&=out[:,0]==0
        out[hit]=np.c_[np.ones(n),np.full(n,(k+1)*step/30),ss,b[:,k],
                 cost.min(1)/np.maximum(num,1)/4,num/(k+1)][hit]
        ww[a]=pw[a];pw[a]=w[a,k]+1;pb[a]=v[a];seen|=a
    return out


def check():
    was=np.array([0.]);seen=[]
    for z in (1.3,.7,-.6,-1.2):
        hit,was,s=finished(np.array([z]),was,np.array([8]),np.array([True]),"full")
        seen.append(bool(hit[0]))
    assert seen==[False,False,False,True]
    b=np.tile(np.array([[1,-1,0,1,-1,1,1,-1,1,1]]),(2,2))
    x=glyph(b,b,np.ones_like(b,bool),1,"full")
    assert not x.any()
    np.testing.assert_array_equal(x,glyph(b[:,:12],b[:,:12],np.ones_like(b[:,:12],bool),1,"full"))


def fields(x,step):
    x=x.reshape(-1,30//step,step,5)
    o=x[:,:,0,0];c=x[:,:,-1,3]
    b=np.sign(np.round(np.log(c)-np.log(o),12)).astype(int)
    w=np.sign(np.round((x[...,1].max(2)+x[...,2].min(2)-o-c)/o,12)).astype(int)
    return b,w,x[...,4].sum(2)>0


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,6)) for k in ("full","coarse","first","lag")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        u=fields(z,1);v=fields(z,5)
        for k,r,st,mode in (("full",u,1,"full"),("lag",u,1,"lag"),("first",u,1,"first"),("coarse",v,5,"full")):
            mat[k][s]=glyph(*r,st,mode)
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
            if c.any() and (train&closed).sum()>=40:pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,train&closed,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*30) if hit.any() else None,
                        median_winner_bits_per_letter=float(4*np.median(v[hit,4])) if hit.any() else None,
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
