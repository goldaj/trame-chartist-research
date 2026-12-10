"""D1-879 exact square across a UTC day."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.token_grammar.youngsquare_h1_967 import tableaux,check
from research.trame_parallel.valid_midnight_marker import check_midnight

def square(shapes,w,n):
    j=[i for i,z in enumerate(shapes,1) if len(z)>=n and z[n-1]>=n]
    return (j[0]/24,w[j[0]-1]/3,len(j)/24.) if j else (0.,0.,0.)

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:4]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
    o,h,l,c=np.log(np.where(np.isfinite(p)&(p>0),p,1.0)).transpose(2,0,1)
    body=c-o;a=np.abs(body)
    signs=np.sign(body).astype(int)*((a>=.0006).astype(int)+(a>=.0018)+(a>=.0045))
    mats={k:np.zeros((len(end),11)) for k in ("front","simple","square2","reverse")}
    active=np.zeros(len(end),bool)
    for i in np.flatnonzero(ok):
        w=tuple(signs[i]);z=tableaux(w);v=w[::-1];zz=tableaux(v);e=z[-1]
        core=(1.,sum(w)/72.,sum(abs(x) for x in w)/72.,e[0]/24.,len(e)/24.,
              (e[1]/24 if len(e)>1 else 0.),(e[2]/24 if len(e)>2 else 0.),sum(x==0 for x in w)/24.)
        f=square(z,w,3)
        mats["front"][i]=(*core,*f)
        mats["square2"][i]=(*core,*square(z,w,2))
        mats["reverse"][i]=(*core,*square(zz,v,3))
        mats["simple"][i]=(*core,0.,0.,0.)
        active[i]=bool(f[0])
    return mats,ok,active

def local_check():
    check();check_midnight(1577836800)
    a=(6,7,8,3,4,5,0,1,2)
    s=tableaux(a)
    assert s[-1]==(3,3,3)
    assert square(s,a,3)[0]==9/24 and square(s,a,2)[0]==5/24
    assert tableaux(a+(-1,1))[:9]==s

def run(out):
    local_check()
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
    pack=dict(square3_days=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
