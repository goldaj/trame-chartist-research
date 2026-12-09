"""D1-825: strict inverted order of remainders with exclusive carry and conserved full order."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="b5aab230053e15cf3ecdade3d89eca953c550279"
def glyph(x,step):
    v=np.cumsum(x,axis=1); q=v//4; r=v%4
    prev=lambda a:np.concatenate([np.zeros((len(a),1)+a.shape[2:],dtype=a.dtype),a[:,:-1]],axis=1)
    inc=q!=prev(q)
    single=(inc.sum(2)==1)
    sig=np.sign(v[:,:,0]-v[:,:,1])
    digit=np.sign(r[:,:,0]-r[:,:,1])
    turn=digit*prev(digit)<0
    stable=(sig!=0)&(sig==prev(sig))&(prev(digit)==prev(sig))
    valid=np.arange(x.shape[1])[None,:]>=3
    mass=np.abs(x).sum(2).cumsum(1)
    out={}
    for mode,c in (("full",single&turn&stable),("quotient",single),("remainder",turn)):
        h=c&valid; j=h.argmax(1);closed=h.any(1);u=np.arange(len(x))
        now=q[u,j];rem=r[u,j];c=inc[u,j].astype(int)
        z=np.c_[closed,(j+1)*step/360,rem/3,sig[u,j],c[:,0]-c[:,1],
            (now[:,0]-now[:,1])/(1+abs(now).sum(1)),
            (v[u,j,0]-v[u,j,1])/np.maximum(mass[u,j],1)]
        z[~closed]=0;out[mode]=z
    return out


def check():
    x=np.array([[[1,1],[1,1],[1,0],[1,0]]])
    r=glyph(x,1)
    assert r["full"][0,1]==4/360 and r["full"][0,2]==0 and r["full"][0,3]==2/3
    assert r["full"][0,4]==r["full"][0,5]==1
    assert not glyph(np.concatenate([x[:,:3],[[[1,3]]]],1),1)["full"].any()
    assert not glyph(x[:,:3],1)["full"].any()
    np.testing.assert_array_equal(r["full"],glyph(np.concatenate([x,[[[-4,3]]]],1),1)["full"])
    rng=np.random.default_rng(20261209)
    words=rng.integers(-4,5,(100,15,2))
    ans=glyph(words,1)["full"]
    s=lambda a:(a>0)-(a<0)
    for w,z in zip(words,ans):
        u=v=0
        for j,(a,b) in enumerate(w,1):
            na,nb=u+int(a),v+int(b)
            before,based=divmod(u,4),divmod(v,4)
            after,nextd=divmod(na,4),divmod(nb,4)
            if (j>=4 and ((before[0]!=after[0])!=(based[0]!=nextd[0]))
                and s(before[1]-based[1])*s(after[1]-nextd[1])<0
                and s(u-v) and s(u-v)==s(na-nb)==s(before[1]-based[1])):
                assert z[0] and z[1]==j/360
                break
            u,v=na,nb
        else:assert not z[0]


def fields(x,step):
    q=x.reshape(len(x),6,60//step,step,5)
    o=q[:,:,:,0,0];c=q[:,:,:,-1,3]
    h=q[:,:,:,:,1].max(3);l=q[:,:,:,:,2].min(3)
    v=q[:,:,:,:,4].sum(3)
    d=h-l
    good=(v>0)&(d>0)
    a=np.divide(4*(c-o),d,out=np.zeros_like(d),where=good)
    b=np.divide(4*(np.minimum(o,c)-l-(h-np.maximum(o,c))),d,out=np.zeros_like(d),where=good)
    w=60//step
    return (np.trunc(np.round(np.stack((a,b),-1),12)).reshape(-1,w,2).astype(int),)


def forms(ts,x,end):
    hits={k:np.zeros((len(end),8)) for k in ("full","coarse","quotient","remainder")}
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
