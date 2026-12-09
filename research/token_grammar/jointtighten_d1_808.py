"""D1-808: growing marginal entropies with a shrinking joint entropy."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="b1d863c5509c2765e4d4ce9b982e30da4f354725"
def ent(x):
    p=x/np.maximum(x.sum(1,keepdims=True),1)
    return -(p*np.log2(np.where(p>0,p,1))).sum(1)


def entropies(x):
    a,b,c,d=x.T
    return np.c_[ent(np.c_[a+b,c+d]),ent(np.c_[a+c,b+d]),ent(x)]


def punctuation(s,v,step):
    n,w=s.shape
    counts=np.zeros((n,4),int)
    r=np.arange(n);pre=np.zeros((n,3))
    out={k:np.zeros((n,7)) for k in ("full","mi","joint")}
    for j in range(w):
        a,b=s[:,j],v[:,j]
        active=(a!=0)&(b!=0)
        g=(2*(a>0)+(b>0));q=active&(counts>0).all(1)
        rr=r[active];counts[rr,g[active]]+=1
        post=entropies(counts);d=post-pre;pre=post
        x,y,z=d.T
        decisions=dict(full=(x>1e-12)&(y>1e-12)&(z<-1e-12),mi=x+y-z>1e-12,joint=z<-1e-12)
        feat=np.c_[np.ones(n),np.full(n,(j+1)*step/360),a,b,d]
        for k,m in decisions.items():
            hit=q&m&(out[k][:,0]==0)
            out[k][hit]=feat[hit]
    return out


def check():
    s=np.array([[-1,-1,1,1,1,-1]])
    v=np.array([[-1,1,-1,1,1,-1]])
    x=punctuation(s,v,1)["full"]
    assert x[0,1]==6/360 and qok(x[0,-3:])
    assert not punctuation(s[:,:5],v[:,:5],1)["full"].any()
    np.testing.assert_array_equal(x,punctuation(np.c_[s,[1]],np.c_[v,[-1]],1)["full"])


def qok(d):
    return d[0]>0 and d[1]>0 and d[2]<0


def letters(x,step):
    q=x.reshape(len(x),6,60//step,step,5)
    o=q[:,:,:,0,0];c=q[:,:,:,-1,3]
    h=q[:,:,:,:,1].max(3);l=q[:,:,:,:,2].min(3)
    on=q[:,:,:,:,4].sum(3)>0
    return (np.where(on,np.sign(c-o),0.),np.where(on,np.sign(np.minimum(o,c)-l-(h-np.maximum(o,c))),0.))


def forms(ts,x,end):
    hits={k:np.zeros((len(end),7)) for k in ("full","coarse","mi","joint")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(359,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        u,v=letters(x0,1)
        ff=punctuation(u.reshape(-1,60),v.reshape(-1,60),1)
        u,v=letters(x0,5);ff["coarse"]=punctuation(u.reshape(-1,12),v.reshape(-1,12),5)["full"]
        for k,r in ff.items():
            z=r.reshape(len(x0),6,7)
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
