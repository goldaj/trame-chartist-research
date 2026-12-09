"""D1-820: first prefix where all longest shared subsequences gain length and agree on the final sign."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="1813975808aefc0871653df04ed06ce359b3a492"
def matrix(u,v):
    n,w=u.shape
    last=np.zeros((w+1,n),np.uint8)
    suffix=np.zeros_like(last)
    d=np.zeros((n,w),np.uint8);bits=d.copy()
    for i in range(1,w+1):
        curr=np.zeros_like(last);mask=np.zeros_like(suffix)
        bit=np.where(u[:,i-1]<0,1,2).astype(np.uint8)
        for j in range(1,w+1):
            same=(u[:,i-1]!=0)&(u[:,i-1]==v[:,j-1])
            score=np.where(same,last[j-1]+1,0)
            a=last[j];b=curr[j-1]
            best=np.maximum(np.maximum(a,b),score)
            out=np.where(a==best,suffix[j],0)|np.where(b==best,mask[j-1],0)
            out|=np.where(same&(score==best),bit,0)
            curr[j]=best;mask[j]=out
        d[:,i-1]=curr[i];bits[:,i-1]=mask[i]
        last,suffix=curr,mask
    return d,bits


def glyph(u,v,step):
    d,bits=matrix(u,v)
    lengths=np.c_[np.zeros(len(u),np.uint8),d[:,:-1]]
    both=bits==3;prev=np.c_[np.zeros(len(u),bool),both[:,:-1]]
    uni=(bits==1)|(bits==2)
    first=np.argmax(both,axis=1);known=both.any(1)
    n,m=u.shape
    out={}
    for mode,cond in (("full",prev&uni&(d>lengths)),("unanimous",uni),("depth",d>=4)):
        hit=cond&(d>=4)
        j=hit.argmax(1);closed=hit.any(1);i=np.arange(n)
        pos=np.arange(m)[None,:]<=j[:,None]
        ambage=np.where(known&(first<j),(j-first)*step/60,0)
        typ=bits[i,j]
        z=np.c_[closed,(j+1)*step/360,d[i,j]*step/60,
            (typ==2).astype(int)-(typ==1).astype(int),ambage,
            ((u!=0)&pos).sum(1)/(j+1),((v!=0)&pos).sum(1)/(j+1),lengths[i,j]*step/60]
        z[~closed]=0;out[mode]=z
    return out


def check():
    rng=np.random.default_rng(20261209)
    a=rng.integers(-1,2,(32,8));b=rng.integers(-1,2,(32,8))
    def ref(x):
        out={()}
        for c in x:
            if c:out|={v+(c,) for v in out.copy()}
        return out
    d,z=matrix(a,b)
    for i in range(len(a)):
        for j in range(8):
            common=ref(a[i,:j+1])&ref(b[i,:j+1])
            k=max(map(len,common))
            bs=set(v[-1] for v in common if len(v)==k and k)
            assert d[i,j]==k and z[i,j]==int(-1 in bs)+2*int(1 in bs)
    a=rng.choice((-1,1),(1024,10));b=rng.choice((-1,1),(1024,10))
    f=glyph(a,b,1)
    j=int(np.flatnonzero(f["full"][:,0])[0])
    x=f["full"][j:j+1]
    end=int(round(x[0,1]*360))
    assert not glyph(a[j:j+1,:end-1],b[j:j+1,:end-1],1)["full"].any()
    np.testing.assert_array_equal(x,glyph(a[j:j+1,:end],b[j:j+1,:end],1)["full"])


def fields(x,step):
    q=x.reshape(len(x),6,60//step,step,5)
    o=q[:,:,:,0,0];c=q[:,:,:,-1,3]
    h=q[:,:,:,:,1].max(3);l=q[:,:,:,:,2].min(3)
    v=q[:,:,:,:,4].sum(3)
    a=np.sign(c-o);b=np.sign(np.minimum(o,c)-l-(h-np.maximum(o,c)))
    good=(v>0)&(h>l)
    w=60//step
    return np.where(good,a,0).reshape(-1,w).astype(np.int8),np.where(good,b,0).reshape(-1,w).astype(np.int8)


def forms(ts,x,end):
    hits={k:np.zeros((len(end),8)) for k in ("full","coarse","unanimous","depth")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),224):
        s=slice(a,a+224)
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
