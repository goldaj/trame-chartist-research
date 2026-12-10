"""D1-873 connected-component merge boundaries."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

def boundaries(intervals):
    spans=[]; events=[]
    for i,(l,r) in enumerate(intervals,1):
        if l==r:continue
        hit=[];other=[]
        for a,b in spans:
            if b<l or r<a:other.append((a,b))
            else:hit.append((a,b))
        if len(hit)>1:events.append((i,len(hit)))
        if hit:
            l=min(l,min(a for a,b in hit));r=max(r,max(b for a,b in hit))
        spans=other+[(l,r)]
    return sorted(spans),events

def describe(events):
    if not events:return (0.,0.,0.)
    return (len(events)/12,events[0][0]/24,max(x[1] for x in events)/24)

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:4]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
    o,h,l,c=np.log(np.where(np.isfinite(p)&(p>0),p,1.0)).transpose(2,0,1)
    body=c-o
    level=np.minimum(o,c)
    dx=np.abs(body)
    mats={k:np.zeros((len(end),10)) for k in ("front","simple","reverse")}
    active=np.zeros(len(end),bool)
    for i in np.flatnonzero(ok):
        intervals=list(zip(level[i]+.2*dx[i],level[i]+.8*dx[i],strict=True))
        spans,z=boundaries(intervals); rev,zz=boundaries(intervals[::-1]);assert spans==rev
        cov=sum(b-a for a,b in spans)
        width=(spans[-1][1]-spans[0][0]) if spans else 0
        basic=(1.,len(spans)/24,cov/max(width,1e-12),np.tanh(width/.1),
               np.tanh(body[i].sum()/.1),np.tanh(dx[i].sum()/.1),(body[i]>0).mean())
        mats["front"][i]=(*basic,*describe(z))
        mats["reverse"][i]=(*basic,*describe(zz))
        mats["simple"][i]=(*basic,0.,0.,0.)
        active[i]=bool(z)
    return mats,ok,active

def check():
    a=[(0,1),(3,4),(1,3)]
    p,x=boundaries(a)
    q,y=boundaries([a[0],a[2],a[1]])
    assert p==q and x==[(3,2)] and not y
    assert [z for z in boundaries(a+[(4,9)])[1] if z[0]<=len(a)]==x

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=int(mon.sum())
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(bridged=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
