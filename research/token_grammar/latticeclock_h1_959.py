"""H1-959 aligned close timestamps for the multi-clock lattice rule."""
import json,sys
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.token_grammar.lattice_h1_956 import make,pack

def fine(t,rows,end,scale):
    result=[];ok=[]
    for i in range(0,len(end),2048):
        z=end[i:i+2048]
        grid=z[:,None]-60*np.arange(8*scale-1,-1,-1)
        ix=np.minimum(np.searchsorted(t,grid),len(t)-1)
        bars=rows[ix].reshape(len(z),8,scale,5)
        v=bars[:,:,:,4].sum(2)
        p=np.stack([bars[:,:,0,0],bars[:,:,:,1].max(2),bars[:,:,:,2].min(2),bars[:,:,-1,3]],2)
        good=(t[ix]==grid).all(1)&np.isfinite(bars).all((1,2,3))&(p>0).all((1,2))&(v>=0).all(1)
        o,h,l,c=np.log(np.where(np.isfinite(p)&(p>0),p,1.0)).transpose(2,0,1)
        q=np.stack([c-o,(h-np.maximum(o,c))-(np.minimum(o,c)-l)],2)
        q=np.where(v[:,:,None]>0,q,0.)
        scale0=(scale/60)**.5
        a=np.sign(q).astype(int)*((abs(q)>=.0008*scale0).astype(int)+(abs(q)>=.0025*scale0))
        result.append(pack(a)[0]["lattice"]);ok.append(good)
    return np.concatenate(result),np.concatenate(ok)

def check():
    t=np.arange(100)*60
    bars=np.ones((len(t),5))
    a,v=fine(t,bars,np.array([5940]),5)
    assert v[0] and a[0,0]==0
    z,v=fine(t[:-1],bars[:-1],np.array([5940]),5)
    assert not v[0]
    bars[0,:]=9
    b,v=fine(t,bars,np.array([5940]),5)
    np.testing.assert_array_equal(a,b)

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    h,hh,_=make(ht,hx,ts-3*tr.H1); hour=h["lattice"]
    m1,a=fine(mt,mx,ts-3*tr.H1,1);m5,b=fine(mt,mx,ts-3*tr.H1,5)
    ok=oo&hh&a&b
    has=np.column_stack([hour[:,0]>0,m5[:,0]>0,m1[:,0]>0])
    align=has.sum(1)>=2
    gate=has[:,0]&align
    for v in (hour,m5,m1):v[v[:,0]==0]=0
    joined=np.c_[gate,hour,m5,m1,has]
    gateonly=joined.copy();gateonly[:,5:]=0
    mat={"fusion":joined,"gateonly":gateonly,"hour":hour,"m5":m5,"m1":m1}
    emb=stamp("2017-01-01")-20*tr.H1;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=int(mon.sum())
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("fusion_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(minute_pins=pins,train_joint=int(np.count_nonzero(gate&long)),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
