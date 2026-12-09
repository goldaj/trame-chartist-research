"""D1-807: return to agreement across all binary parenthesizations."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="f853e59b9cd2e9107405567cfd07ebbcf128d911"
def lut():
    table=np.zeros((8,8),np.uint8)
    for a in range(8):
        for b in range(8):
            for i in range(3):
                for j in range(3):
                    if (a>>i)&(b>>j)&1:
                        table[a,b]|=1<<(int(np.sign(i+j-2))+1)
    return table

LUT=lut()
POP=np.array([i.bit_count() for i in range(8)])
SIGN=np.array([0,-1,0,0,1,0,0,0])


def masks(s):
    n,w=s.shape
    d=np.zeros((n,w,w+1),np.uint8)
    for i in range(w):d[:,i,i+1]=1<<(s[:,i]+1)
    for length in range(2,w+1):
        for a in range(w-length+1):
            b=a+length
            for k in range(a+1,b):
                d[:,a,b]|=LUT[d[:,a,k],d[:,k,b]]
    return d[:,0,1:]


def punctuation(s,mode):
    n,w=s.shape
    out=np.zeros((n,6));count=np.zeros(n);max_pop=np.ones(n)
    if mode=="extreme":
        sets=np.zeros((n,w),int)
        l=s[:,0].copy()
        for j in range(w):
            if j:l=np.sign(l+s[:,j])
            r=s[:,j].copy()
            for k in range(j-1,-1,-1):r=np.sign(r+s[:,k])
            sets[:,j]=(1<<(l+1))|(1<<(r+1))
    else:sets=masks(s)
    for j in range(w):
        p=POP[sets[:,j]];this=SIGN[sets[:,j]]
        eligible=(out[:,0]==0)&(j>=2)&(this!=0)
        if mode!="free":eligible&=count>0
        z=np.c_[np.ones(n),np.full(n,(j+1)*5/360),np.full(n,(j+1)/8),this,
                 max_pop/3,count/max(1,j)]
        out[eligible]=z[eligible]
        count+=p>1;max_pop=np.maximum(max_pop,p)
    return out


def check():
    q=np.array([[1,1,-1,1],[-1,-1,1,-1]])
    np.testing.assert_array_equal(masks(q),[[4,4,6,4],[1,1,3,1]])
    z=punctuation(q,"full")
    assert [*z[:,1]]==[20/360,20/360] and [*z[:,3]]==[1,-1]
    assert not punctuation(q[:,:3],"full").any()
    np.testing.assert_array_equal(z,punctuation(np.c_[q,[-1.,1.]].astype(int),"full"))
    assert not punctuation(np.ones((1,5),int),"full").any()
    assert punctuation(np.ones((1,5),int),"free")[0,0]==1


def letters(x):
    q=x.reshape(len(x),9,8,5,5)
    vol=q[:,:,:,:,4]
    minute=np.where(vol>0,np.sign(q[:,:,:,:,3]-q[:,:,:,:,0]),0.)
    native=np.where(vol.sum(3)>0,np.sign(q[:,:,:,-1,3]-q[:,:,:,0,0]),0.)
    return np.sign(minute.sum(3)).astype(int),native.astype(int)


def forms(ts,x,end):
    hits={k:np.zeros((len(end),6)) for k in ("full","coarse","extreme","free")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(359,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        u,v=letters(x0)
        for k,r,mode in (("full",u,"full"),("coarse",v,"full"),("extreme",u,"extreme"),("free",u,"free")):
            z=punctuation(r.reshape(-1,8),mode).reshape(len(r),9,6)
            flag=z[:,:,0]>0
            j=flag.argmax(1); f=z[np.arange(len(z)),j]
            f[:,1]+=j/9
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
