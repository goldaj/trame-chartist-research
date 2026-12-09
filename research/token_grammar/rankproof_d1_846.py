"""D1-846: groupwise suffix sign counts certify ordinal aggregate sign."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.halfplaneseal_h1_915 import fields

PROTOCOL="3c68a18b1dc2925abb67a8add5531d7f1a942bc5"

def proof(x):
    v=np.round(x,12)
    ix=np.argsort(abs(v),axis=1,kind="stable")
    y=np.take_along_axis(v,ix,axis=1);ss=np.sign(y)
    m=abs(y)
    group=np.concatenate([np.ones((len(m),1),bool),m[:,1:]!=m[:,:-1]],1)&(m>0)
    tail=ss[:,::-1].cumsum(1)[:,::-1]
    direct=tail[:,0];ori=np.sign(direct)
    signed=tail*ori[:,None]
    margin=np.where(group,signed,x.shape[1]).min(1)
    return ori,margin,(ss!=0).sum(1),group.sum(1)

def seal(b,step):
    n,w=b.shape
    out={k:np.zeros((n,9)) for k in ("full","actual","majority")}
    for j in range(5,w+1):
        active=np.logical_or.reduce([out[k][:,0]==0 for k in out])
        if not active.any():break
        i=np.flatnonzero(active)
        x=b[i,:j];ori,margin,count,groups=proof(x)
        mix=(x>1e-12).any(1)&(x< -1e-12).any(1)
        net=x.mean(1);total=np.sign(np.round(x,12)).sum(1)/j
        for k,r,s in (("full",mix&(ori!=0)&(margin>=0),ori),("actual",mix&(abs(net)>1e-12),np.sign(net)),
                     ("majority",mix&(ori!=0),ori)):
            good=r&(out[k][i,0]==0)
            if good.any():
                result=np.c_[np.ones(len(i)),np.full(len(i),j*step/360),s,margin/j,
                     net,total,np.median(abs(x),axis=1),(count-groups)/j,np.sign(x[:,-1])]
                out[k][i[good]]=result[good]
    return out

def check():
    x=np.array([[-.1,-.2,.3,.4,.5,-1.]])
    q=seal(x,1)
    assert q["full"][0,1]==5/360 and q["full"][0,2]==1
    np.testing.assert_array_equal(q["full"],seal(x[:,:5],1)["full"])
    t=np.array([[.2,.2,.3,-.4,-.9],[.1,-.1,.2,-.2,.3]])
    o,g,_,_=proof(t)
    assert o.tolist()==[1,1] and g[0]<0 and g[1]==1
    rng=np.random.default_rng(20261209)
    y=rng.integers(-6,7,(80,8))/7
    a,m,*_=proof(y)
    r=(a!=0)&(m>=0)
    for k in [0,.5,1,2,4,10]:
        f=np.sign(y)*(0.2+abs(y)**k)
        assert np.all(np.sign(f[r].sum(1))==a[r])

def phrase(x,step):
    return seal(fields(x.reshape(-1,60,5),step)[:,:,0],step)

def forms(ts,x,end):
    hits={k:np.zeros((len(end),9)) for k in ("full","coarse","actual","majority")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(359,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        u=phrase(x0,1)
        u["coarse"]=phrase(x0,5)["full"]
        for k,r in u.items():
            z=r.reshape(len(x0),6,9);flag=z[:,:,0]>0
            j=flag.argmax(1);f=z[np.arange(len(z)),j]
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
