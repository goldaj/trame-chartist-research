"""H1-903: first nonsimultaneous refutation of both endpoint-type decoders."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="f9b3d4acbc5636e8ffe2a9ca9e58483b4ed6471c"
def glyph(x,step,mode):
    n,w,_=x.shape
    tab=np.zeros((n,3,3),bool)
    birth=np.zeros((n,2),int)
    z=np.zeros((n,9))
    for j in range(w):
        a,b=x[:,j].T
        active=a>=0
        tab[np.flatnonzero(active),a[active],b[active]]=True
        branching=np.stack([(tab.sum(k)>1).sum(1) for k in (2,1)],axis=1)
        birth[(birth==0)&(branching>0)]=j+1
        lg=birth.max(1);sm=birth.min(1)
        if mode=="first":
            flag=lg>0
        elif mode=="both":
            flag=sm>0
        else:
            flag=(sm>0)&(sm<lg)
        hit=(z[:,0]==0)&flag
        t=birth[hit]
        z[hit]=np.c_[np.ones(hit.sum()),np.full(hit.sum(),(j+1)*step/30),
            np.where(t[:,0]==0,-1,np.where(t[:,1]==0,1,np.sign(t[:,1]-t[:,0]))),np.where(t.min(1)>0,(t.max(1)-t.min(1))*step/30,0),
            a[hit]-1,b[hit]-1,tab[hit].sum((1,2))/9,branching[hit]/3]
    return z


def check():
    x=np.array([[[2,2],[2,0],[0,0]],[[2,2],[0,0],[2,0]]])
    a=glyph(x,1,"full")
    assert a[0,1]==3/30 and a[0,2]==1 and a[0,3]==1/30 and not a[1].any()
    assert glyph(x,1,"both")[1,1]==3/30 and not glyph(x[:,:2],1,"full").any()
    np.testing.assert_array_equal(a,glyph(np.concatenate([x,x[:,:1]],axis=1),1,"full"))
    rng=np.random.default_rng(20261209)
    words=rng.integers(0,3,(100,15,2))
    ans=glyph(words,1,"full")
    for w,q in zip(words,ans):
        left={};right={};ba=bb=None
        for j,(s,t) in enumerate(w,1):
            left.setdefault(s,set()).add(t);right.setdefault(t,set()).add(s)
            if ba is None and len(left[s])>1:ba=j
            if bb is None and len(right[t])>1:bb=j
            if ba is not None and bb is not None:
                assert bool(q[0])==(ba!=bb)
                if ba!=bb:assert q[1]==j/30
                break
        else:assert not q[0]


def fields(x,step):
    x=x.reshape(x.shape[0],x.shape[1]//step,step,5)
    o=x[:,:,0,0];c=x[:,:,-1,3]
    h=x[:,:,:,1].max(2);l=x[:,:,:,2].min(2)
    d=h-l
    active=(x[:,:,:,4].sum(2)>0)&(d>0)
    body=np.sign(c-o).astype(int)+1
    wick=np.sign(np.minimum(o,c)-l-(h-np.maximum(o,c))).astype(int)+1
    return np.where(active[:,:,None],np.stack((body,wick),axis=2),-1)


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,9)) for k in ("full","coarse","first","both")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        u=fields(z,1)
        for k in ("full","first","both"):mat[k][s]=glyph(u,1,k)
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
                        median_refutation_spacing=float(30*np.median(v[hit,3])) if hit.any() else None,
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
