"""D1-823: distinguishing which tile starts an exact heterogeneous tiling."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="dc3f05742eff733176be2a2cba0b2777c691789b"
def tilings(a,b,plain=False):
    n,w=a.shape
    masks=np.zeros((n,w+1),np.uint8)
    for k in range(2,w+1):
        sf=(a[:,k-2]*a[:,k-1]<0)|plain
        bf=(b[:,k-3]*b[:,k-2]<0)&(b[:,k-3]==b[:,k-1]) if k>=3 else np.zeros(n,bool)
        if plain and k>=3:bf[:]=True
        a0=1 if k==2 else masks[:,k-2]
        b0=2 if k==3 else masks[:,k-3] if k>=4 else 0
        masks[:,k]=np.where(sf,a0,0)|np.where(bf,b0,0)
    return masks


def glyph(body,wick,active,step):
    n,w=body.shape;i=np.arange(n)
    age=np.maximum.accumulate(np.where(~active,np.arange(w),-1),axis=1)
    ix=(active.cumsum(1)-1)[active]; row=np.where(active)[0]
    a=np.zeros_like(body);b=a.copy();minute=np.full(body.shape,-1,int);silence=minute.copy()
    a[row,ix]=body[active];b[row,ix]=wick[active]
    minute[row,ix]=np.where(active)[1]
    silence[row,ix]=age[active]
    primary=tilings(a,b);plain=tilings(a,b,True)
    result={}
    for mode,c in (("full",primary),("unique",primary),("plain",plain)):
        current=c[:,1:];prev=c[:,:-1]
        unique=(current==1)|(current==2)
        hit=(unique&(prev==3)) if mode=="full" else unique if mode=="unique" else current>0
        hit&=(minute>=0)&(np.arange(w)[None,:]>=5)
        j=hit.argmax(1);closed=hit.any(1);when=minute[i,j]
        flag=lambda g:(g==2).astype(int)-(g==1).astype(int)
        z=np.c_[closed,(when+1)*step/360,(j+1)*step/60,flag(current[i,j]),flag(prev[i,j]),
            np.where(silence[i,j]>=0,(when-silence[i,j])*step/60,0),a[i,j],b[i,j]]
        z[~closed]=0;result[mode]=z
    return result


def check():
    a=np.array([[1,-1,1,1,-1,1]])
    b=np.array([[1,-1,1,-1,1,-1]])
    v=np.ones_like(a,bool)
    assert tilings(a,b)[0].tolist()==[0,0,1,2,0,3,2]
    z=glyph(a,b,v,1)["full"]
    assert z[0,1]==6/360 and z[0,3]==1
    assert not glyph(a[:,:5],b[:,:5],v[:,:5],1)["full"].any()
    np.testing.assert_array_equal(z,glyph(np.c_[a,[0]],np.c_[b,[0]],np.c_[v,[False]],1)["full"])
    rng=np.random.default_rng(20261209)
    p=rng.integers(-1,2,(30,10));q=rng.integers(-1,2,(30,10))
    ans=tilings(p,q)
    def ref(x,y):
        if not len(x):return [()]
        out=[]
        if len(x)>=2 and x[0]*x[1]<0:out.extend((1,)+z for z in ref(x[2:],y[2:]))
        if len(x)>=3 and y[0]*y[1]<0 and y[0]==y[2]:out.extend((2,)+z for z in ref(x[3:],y[3:]))
        return out
    for i in range(len(p)):
        for k in range(1,11):
            a={z[0] for z in ref(p[i,:k],q[i,:k])}
            assert sum(a)==ans[i,k]


def fields(x,step):
    q=x.reshape(len(x),6,60//step,step,5)
    o=q[:,:,:,0,0];c=q[:,:,:,-1,3]
    h=q[:,:,:,:,1].max(3);l=q[:,:,:,:,2].min(3)
    v=q[:,:,:,:,4].sum(3)
    a=np.sign(c-o);b=np.sign(np.minimum(o,c)-l-(h-np.maximum(o,c)))
    w=60//step
    return a.reshape(-1,w).astype(np.int8),b.reshape(-1,w).astype(np.int8),(v>0).reshape(-1,w)


def forms(ts,x,end):
    hits={k:np.zeros((len(end),8)) for k in ("full","coarse","unique","plain")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(359,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        u=glyph(*fields(x0,1),1)
        u["coarse"]=glyph(*fields(x0,5),5)["full"]
        for k,r in u.items():
            z=r.reshape(len(x0),6,8);flag=z[:,:,0]>0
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
