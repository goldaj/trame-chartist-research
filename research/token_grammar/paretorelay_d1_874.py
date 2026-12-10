"""D1-874 joint dominance relay boundaries."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

def boundaries(e,v,s):
    coords=np.stack((e,v),axis=1)
    ge=(coords[:,None]>=coords[None,:]).all(2)
    gt=(coords[:,None]>coords[None,:]).any(2)
    dom=ge&gt
    both=[];anysign=[]
    for i in range(6,len(e)):
        ix=np.arange(i-6,i)
        front=ix[~dom[np.ix_(ix,ix)].any(0)]
        hits=s[front[dom[i,front]]]
        if len(hits)>=2:anysign.append(i)
        if (hits<0).any() and (hits>0).any():both.append(i)
    return both,anysign

def describe(events,s):
    return (len(events)/18, (events[0]+1)/24 if events else 0.,float(s[events].sum())/18)

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p[:,:,:4])&(p[:,:,:4]>0),p[:,:,:4],1.0)).transpose(2,0,1)
    body=c-o; amp=h-l; sign=np.sign(body)
    e=np.divide(abs(body),amp,out=np.zeros_like(body),where=amp>0)
    vol=p[:,:,4]
    v=np.divide(vol,vol.sum(1,keepdims=True),out=np.zeros_like(vol),where=vol.sum(1,keepdims=True)>0)
    mats={k:np.zeros((len(end),9)) for k in ("front","simple","nosign","rotated")}
    active=np.zeros(len(end),bool)
    for i in np.flatnonzero(ok):
        z,plain=boundaries(e[i],v[i],sign[i])
        fake,_=boundaries(e[i],np.roll(v[i],5),sign[i])
        basic=(1.,e[i].mean(),np.square(v[i]).sum(),np.tanh(body[i].sum()/.1),
               np.tanh(np.abs(body[i]).sum()/.1),(sign[i]*v[i]).sum())
        mats["front"][i]=(*basic,*describe(z,sign[i]))
        mats["nosign"][i]=(*basic,*describe(plain,sign[i]))
        mats["rotated"][i]=(*basic,*describe(fake,sign[i]))
        mats["simple"][i]=(*basic,0.,0.,0.)
        active[i]=bool(z)
    return mats,ok,active

def check():
    e=np.array([.8,.4,.15,.15,.15,.15,.9])
    v=np.array([.4,.8,.15,.15,.15,.15,.9])
    s=np.array([1,-1,1,1,1,1,1])
    assert boundaries(e,v,s)==([6],[6])
    no=s.copy();no[1]=1;no[2]=-1
    assert boundaries(e,v,no)==([],[6])
    assert boundaries(e,3*v,s)==([6],[6])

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
    pack=dict(closed_relay=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
