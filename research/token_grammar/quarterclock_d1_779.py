"""D1-779: emission clocks and observed closes separated from 5m geometry."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="4401183874679db5ae398e9c7dbb25366c7b9669"
from research.token_grammar import unseenquarters_h1_863 as original

def glyph(z,low,high,step,mode):
    n,w,d=z.shape
    out=np.zeros((n,5))
    amplitude=np.maximum(high-low,1e-14)
    centers=low[:,None]+amplitude[:,None]*(np.arange(4)+.5)/4
    seen=np.zeros((n,4),bool);covered=seen.copy();count=np.zeros(n,int)
    for j in range(w):
        p,h,l,c,v=z[:,j,:].T
        live=v>0
        lo=np.minimum(p,c);hi=np.maximum(p,c)
        bridged=(lo[:,None]<=centers)&(hi[:,None]>=centers)&(lo<hi)[:,None]&live[:,None]
        count+=(bridged&~covered).any(1)
        covered|=bridged
        tick=(j+1)*step
        place=(c-low)/amplitude
        slot=np.floor(place*4).clip(0,3).astype(int)
        good=live&(place>=0)&(place<1)
        if mode!="sampled_closes" or tick%5==0:
            seen[np.flatnonzero(good),slot[good]]=True
        if mode!="minute" and tick%5:continue
        empty=~seen
        hit=(out[:,0]==0)&covered.all(1)&(count>=2)&(high>low)&(empty.sum(1)>=2)
        x=np.c_[np.ones(n),np.full(n,tick/30),
                np.clip((c-p)/amplitude,-1,1),empty@np.array([1,2,4,8])/15,count/4]
        out[hit]=x[hit]
    return out


def check():
    original.check()
    ends=np.array([0.,2.,3.8,.2,1.2,2.1])
    o=ends[:-1];c=ends[1:];z=np.stack([o,np.maximum(o,c),np.minimum(o,c),c,np.ones(5)],axis=1)[None]
    a=np.array([0.]);b=np.array([4.])
    q=glyph(z,a,b,1,"minute")
    assert q[0,1]==2/30
    assert not glyph(z,a,b,1,"clock").any()
    assert glyph(z,a,b,1,"sampled_closes")[0,1]==5/30
    np.testing.assert_array_equal(q,glyph(z[:,:2],a,b,1,"minute"))
    np.testing.assert_array_equal(q,original.glyph(z,a,b,1))


def first(x):
    y=x.reshape(-1,8,5)
    hit=y[:,:,0]>0
    j=hit.argmax(1);live=hit.any(1)
    z=y[np.arange(len(y)),j].copy()
    z[live,1]=(j[live]+z[live,1])/8
    return z


def forms(ts,x,end):
    hits={k:np.zeros((len(end),5)) for k in ("full","clock","sampled_closes","coarse")}
    valid=np.zeros(len(end),bool)
    byblock={k:np.zeros((len(end),8),bool) for k in hits}
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(269,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        w=x0.reshape(-1,9,30,5)
        z=np.concatenate([w[:,:-1],w[:,1:]],axis=2).reshape(-1,60,5)
        m1=original.fields(z,1);m5=original.fields(z,5)
        for k,r,st,mode in (("full",m1,1,"minute"),("clock",m1,1,"clock"),
                             ("sampled_closes",m1,1,"sampled_closes"),("coarse",m5,5,"clock")):
            z0=glyph(*r,st,mode)
            byblock[k][s]=z0[:,0].reshape(-1,8)>0
            hits[k][s]=first(z0)
    return hits,valid,byblock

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
    a,v,blocks=forms(mt,mx,end)
    good=oo&v
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    mat=a
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(240*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy()
            if eligible.any() and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,mean_close_minutes=age,per_block={k:int(v[ii[adj]].sum()) for k,v in blocks.items()},
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
