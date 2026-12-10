"""D1-876 matched minute and hourly coupon letters."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.token_grammar.couponclosure_d1_875 import describe,check
from research.trame_parallel.valid_midnight_marker import check_midnight

def make(t,rows,end,mt,mr):
    grid=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:4]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
    o,h,l,c=np.log(np.where(np.isfinite(p)&(p>0),p,1.0)).transpose(2,0,1)
    body=c-o;amp=h-l
    mbody=np.log(mr[:,3])-np.log(mr[:,0])
    count=np.r_[0,np.cumsum(np.sign(mbody).astype(np.int32),dtype=np.int32)]
    pref=np.r_[0.,np.cumsum(np.abs(mbody))]
    mi=np.minimum(np.searchsorted(mt,grid),len(mt)-1);j=np.maximum(mi-59,0)
    # Strictly increasing minute lattice implies no gaps when both endpoints align.
    ok&=((mt[mi]==grid)&(mt[j]==grid-3540)&(mi-j==59)).all(1)
    msign=np.sign(count[mi+1]-count[j])
    mamp=pref[mi+1]-pref[j]
    def bins(x):
        old=np.lib.stride_tricks.sliding_window_view(x,4,axis=1)[:,:20]
        return (x[:,4:]>np.median(old,axis=2)).astype(int)
    hh,mm=bins(amp),bins(mamp)
    label=lambda s,x:np.where(s==0,-1,(s>0).astype(int)*2+x)
    mats={k:np.zeros((len(end),12)) for k in ("front","hour","minutesign","minuteamp","simple")}
    active=np.zeros(len(end),bool)
    masks={k:label(s,x) for k,s,x in (("hour",np.sign(body[:,4:]),hh),("minutesign",msign[:,4:],hh),
        ("minuteamp",np.sign(body[:,4:]),mm),("front",msign[:,4:],mm))}
    for i in np.flatnonzero(ok):
        for k,r in masks.items():
            w=r[i].tolist()
            basic=(1.,*(w.count(j)/20. for j in range(4)),np.tanh(body[i].sum()/.1),np.tanh(amp[i].sum()/.3))
            f,hit=describe(w)
            mats[k][i]=(*basic,*f)
            if k=="front":
                mats["simple"][i]=(*basic,0.,0.,0.,0.,0.)
                active[i]=hit
    return mats,ok,active

def run(out):
    check();check_midnight(1577836800)
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    ht,hx=read("H1",f,tr.H1)
    mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-2*tr.DAY,mt,mx);ok=oo&complete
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
    pack=dict(minute_pins=pins,complete_coupon=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
