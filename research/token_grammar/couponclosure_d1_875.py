"""D1-875 coupon-cover segmentation."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

def boundaries(word,fixed=0):
    out=[]
    start=0
    mask=0
    for i,x in enumerate(word,1):
        if x>=0:mask|=1<<x
        if (fixed and i-start==fixed) or (not fixed and mask==15):
            out.append((i,i-start,mask.bit_count()))
            start=i;mask=0
    return out,mask,len(word)-start

def describe(word,fixed=0):
    out,mask,age=boundaries(word,fixed)
    info=(len(out)/5.,out[0][0]/20. if out else 0.,out[-1][-1]/4. if out else 0.,
          age/20.,mask.bit_count()/4.)
    return info,bool(out)

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:4]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
    o,h,l,c=np.log(np.where(np.isfinite(p)&(p>0),p,1.0)).transpose(2,0,1)
    body=c-o; amp=h-l; sign=np.sign(body[:,4:]).astype(int)
    prev=np.lib.stride_tricks.sliding_window_view(amp,4,axis=1)[:,:20]
    excited=(amp[:,4:]>np.median(prev,axis=2)).astype(int)
    letter=lambda s,x:np.where(s==0,-1,(s>0).astype(int)*2+x)
    mats={k:np.zeros((len(end),12)) for k in ("front","simple","fixed","rotated")}
    active=np.zeros(len(end),bool)
    for i in np.flatnonzero(ok):
        word=letter(sign[i],excited[i]).tolist()
        fake=letter(sign[i],np.roll(excited[i],3)).tolist()
        basic=(1.,*(word.count(j)/20. for j in range(4)),np.tanh(body[i].sum()/.1),np.tanh(amp[i].sum()/.3))
        info,active[i]=describe(word)
        mats["front"][i]=(*basic,*info)
        mats["fixed"][i]=(*basic,*describe(word,6)[0])
        mats["rotated"][i]=(*basic,*describe(fake)[0])
        mats["simple"][i]=(*basic,0.,0.,0.,0.,0.)
    return mats,ok,active

def check():
    a=(0,1,2,3,0,1,2,3);b=(0,0,1,1,2,2,3,3)
    assert sorted(a)==sorted(b)
    assert [z[0] for z in boundaries(a)[0]]==[4,8]
    assert [z[0] for z in boundaries(b)[0]]==[7]
    assert boundaries(a+(-1,1))[0]==boundaries(a)[0]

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
    pack=dict(complete_coupon=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
