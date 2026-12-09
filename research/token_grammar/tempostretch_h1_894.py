"""H1-894: proportional repetition of a run-duration triplet."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="cf350041858cdfc90ed11b51f2808acd3781c665"
def glyph(s,v,step):
    n,w=s.shape
    lens=np.zeros((n,6),int);vols=np.zeros((n,6));count=np.zeros(n,int)
    age=np.zeros(n,int);mass=np.zeros(n);prev=np.zeros(n,int)
    out={k:np.zeros((n,7)) for k in ("full","order","same")}
    for j in range(w):
        p=s[:,j];move=p!=prev
        broken=p==0
        count[broken]=0
        end=move&~broken&(prev!=0)
        lens[end,:5]=lens[end,1:];lens[end,5]=age[end]
        vols[end,:5]=vols[end,1:];vols[end,5]=mass[end]
        count+=end
        eligible=np.flatnonzero(end&(count>=6))
        if eligible.size:
            i=eligible
            a,b=lens[i,:3],lens[i,3:]
            da,db=a.sum(1),b.sum(1)
            shape=(a!=a[:,0,None]).any(1)
            prop=(a*db[:,None]==b*da[:,None]).all(1)
            stretch=(2*db>=3*da)|(3*db<=2*da)
            order=(np.sign(a[:,:,None]-a[:,None,:])==np.sign(b[:,:,None]-b[:,None,:])).all((1,2))
            u=vols[i,:3].sum(1)/da;t=vols[i,3:].sum(1)/db
            val=np.c_[np.ones(len(i)),np.full(len(i),(j+1)*step/90),prev[i],(db-da)/(da+db),
                     a[:,0]/da,a[:,1]/da,(t-u)/(t+u)]
            for k,cond in (("full",stretch&prop),("order",stretch&order),("same",(a==b).all(1))):
                hit=shape&cond&(out[k][i,0]==0)
                out[k][i[hit]]=val[hit]
        age[move]=0;mass[move]=0
        age+=p!=0;mass+=np.where(p!=0,v[:,j],0);prev=p
    return out


def check():
    a=np.repeat([1,-1,1,-1,1,-1,1],[1,2,1,2,4,2,1])[None,:]
    v=np.ones_like(a,float)
    z=glyph(a,v,1)["full"]
    assert z.tolist()==[[1.,13/90,-1.,1/3,1/4,1/2,0.]]
    assert not glyph(a[:,:-1],v[:,:-1],1)["full"].any()
    assert not glyph(a,v,1)["same"].any()
    np.testing.assert_array_equal(z,glyph(np.c_[a,[0]],np.c_[v,[1.]],1)["full"])
    a[0,4]=0
    assert not glyph(a,v,1)["full"].any()


def fields(x,step):
    z=x.reshape(x.shape[0],x.shape[1]//step,step,5)
    v=z[:,:,:,4].sum(2)
    s=np.where(v>0,np.sign(z[:,:,-1,3]-z[:,:,0,0]),0.)
    return s.astype(int),v


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,7)) for k in ("full","coarse","order","same")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(89,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        p,w=fields(z,1)
        got=glyph(p,w,1)
        for k,r in got.items():mat[k][s]=r
        p,w=fields(z,5)
        mat["coarse"][s]=glyph(p,w,5)["full"]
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
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*90) if hit.any() else None,
                        median_normalized_tempo_change=float(np.median(v[hit,3])) if hit.any() else None,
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
