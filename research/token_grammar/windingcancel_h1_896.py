"""H1-896: cancellation of an oriented loop at its anchor."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="6c75909477bdd96a6792b8448b3b831c873cbe0d"
def glyph(letters,active,step):
    n,w=letters.shape
    out={k:np.zeros((n,7)) for k in ("full","nonzero","allthree")}
    previous=np.full(n,-1);root=previous.copy();opened=previous.copy();first=np.zeros(n)
    balance=np.zeros(n,int);peak=balance.copy();visited=balance.copy()
    age=balance.copy();visits=balance.copy()
    for j in range(w):
        p=letters[:,j];good=active[:,j]
        empty=good&(root<0)
        cont=good&~empty
        broken=~good
        balance[broken]=0;peak[broken]=0;visited[broken]=0;opened[broken]=-1;first[broken]=0
        age[broken]=0;visits[broken]=0;root[broken]=-1;previous[broken]=-1
        root[empty]=p[empty]
        d=(p-previous)%3
        balance+=np.where(cont,np.where(d==2,-1,d),0)
        peak=np.maximum(peak,abs(balance))
        visited |= np.where(good,1<<p,0)
        age+=good;visits+=good&(p==root)
        previous[good]=p[good]
        returned=cont&(p==root)
        assert not (balance[returned]%3).any()
        loop=returned&(balance!=0)
        open_now=loop&(opened<0)
        opened[open_now]=j;first[open_now]=np.sign(balance[open_now])
        choose={"full":returned&(balance==0)&(opened>=0),
                "nonzero":loop,"allthree":returned&(visited==7)}
        z=np.c_[np.ones(n),np.full(n,(j+1)*step/60),root-1,first,
                np.where(opened>=0,(j-opened)*step/60,0.),peak*step/60,
                visits/np.maximum(age,1)]
        for k,r in choose.items():
            hit=r&(out[k][:,0]==0)
            out[k][hit]=z[hit]
    return out


def check():
    x=np.array([[0,1,2,0,2,1,0]])
    a=np.ones_like(x,bool)
    z=glyph(x,a,1)["full"]
    assert z.tolist()==[[1.,7/60,-1.,1.,3/60,3/60,3/7]]
    assert not glyph(x[:,:6],a[:,:6],1)["full"].any()
    assert glyph(x,a,1)["nonzero"][0,1]==4/60
    np.testing.assert_array_equal(z,glyph(np.c_[x,[1]],np.c_[a,[True]],1)["full"])
    a[0,4]=False
    assert not glyph(x,a,1)["full"].any()


def fields(x,step):
    x=x.reshape(x.shape[0],x.shape[1]//step,step,5)
    o=x[:,:,0,0];c=x[:,:,-1,3]
    h=x[:,:,:,1].max(2);l=x[:,:,:,2].min(2)
    d=h-l
    active=(x[:,:,:,4].sum(2)>0)&(d>0)
    body=np.divide(c-o,d,out=np.zeros_like(d),where=active)
    return np.where(body>1/3,2,np.where(body<-1/3,0,1)),active


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,7)) for k in ("full","coarse","nonzero","allthree")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(59,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        for k,v in glyph(*fields(z,1),1).items():mat[k][s]=v
        mat["coarse"][s]=glyph(*fields(z,5),5)["full"]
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
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*60) if hit.any() else None,
                        median_winding_peak=float(np.median(v[hit,5])*60) if hit.any() else None,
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
