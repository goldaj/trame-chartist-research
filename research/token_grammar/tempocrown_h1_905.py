"""H1-905: change of leading tempo on an exclusive tick of the new leader."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="88c828506214a227b4462975411bbef34eba2abc"
def reduce_tempo(e,x,step,mode):
    n,w,c=e.shape
    last=np.full((n,2),-1)
    gap=np.zeros((n,2),int);total=gap.copy()
    leader=np.zeros(n,int)
    out=np.zeros((n,8))
    for j in range(w):
        now=e[:,j]
        valid=now&(last>=0)
        gap[valid]=j-last[valid]
        last[now]=j
        total+=now
        if mode=="counts":
            signal=np.sign(total[:,0]-total[:,1])
            ready=(total>0).all(1)
        else:
            signal=np.sign(gap[:,1]-gap[:,0])
            ready=(gap>0).all(1)
        signal=np.where(ready,signal,0)
        switch=signal*leader<0
        if mode!="all":
            only_new=np.where(signal>0,now[:,0]&~now[:,1],now[:,1]&~now[:,0])
            switch &= only_new
        hit=switch&(out[:,0]==0)
        out[hit]=np.c_[np.ones(hit.sum()),np.full(hit.sum(),(j+1)*step/30),signal[hit],
                       gap[hit]*step/30,(total[hit,0]-total[hit,1])/(j+1),x[hit,j]]
        leader=np.where(signal!=0,signal,leader)
    return out


def glyph(x,step,mode):
    s=np.sign(np.where(abs(x)>1e-12,x,0))
    e=np.concatenate([np.zeros((len(x),1,2),bool),s[:,:-1]*s[:,1:]<0],axis=1)
    return reduce_tempo(e,x,step,mode)


def check():
    e=np.zeros((1,10,2),bool);x=np.ones(e.shape)
    e[0,[1,3,7,9],0]=True;e[0,[2,5,8],1]=True
    assert reduce_tempo(e,x,1,"all")[0,1]==8/30
    q=reduce_tempo(e,x,1,"full")
    assert q[0,1]==10/30 and q[0,2]==1
    assert not reduce_tempo(e[:,:9],x[:,:9],1,"full").any()
    assert not reduce_tempo(e,x,1,"counts").any()
    np.testing.assert_array_equal(q,reduce_tempo(np.concatenate([e,e[:,:1]],1),np.concatenate([x,x[:,:1]],1),1,"full"))
    # Neutral breaks adjacency; it cannot create a flip that leaps the neutral.
    u=np.array([[[1.,1.],[0.,-1.],[-1.,1.],[1.,-1.]]])
    assert not glyph(u,1,"full").any()


def fields(x,step):
    x=x.reshape(x.shape[0],x.shape[1]//step,step,5)
    o=x[:,:,0,0];c=x[:,:,-1,3]
    h=x[:,:,:,1].max(2);l=x[:,:,:,2].min(2)
    d=h-l
    active=(x[:,:,:,4].sum(2)>0)&(d>0)
    body=np.divide(c-o,d,out=np.zeros_like(d),where=active)
    wick=np.divide(np.minimum(o,c)-l-(h-np.maximum(o,c)),d,out=np.zeros_like(d),where=active)
    return np.stack((body,wick),axis=2)


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,8)) for k in ("full","coarse","all","counts")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        u=fields(z,1)
        for k in ("full","all","counts"):mat[k][s]=glyph(u,1,k)
        mat["coarse"][s]=glyph(fields(z,5),5,"full")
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
    adj=ok[ii];pp={"base":q.copy()}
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
                        median_wick_gap_minutes=float(30*np.median(v[hit,4])) if hit.any() else None,
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    primary=adj&(mat["full"][ii,0]>0)
    overlap=primary&(mat["coarse"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
