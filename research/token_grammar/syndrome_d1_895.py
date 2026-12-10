"""D1-895: first matching nonzero Hamming syndrome across price and volume words."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="D1-895-preregistered"
from research.trame_parallel.valid_midnight_marker import check_midnight
W=24

def parse(x,y):
    from numpy.lib.stride_tricks import sliding_window_view as windows
    a,b=windows(x,7,axis=1),windows(y,7,axis=1)
    bits=np.arange(1,8)
    sy=lambda w,k:np.bitwise_xor.reduce(w*k,axis=2)
    u=sy(a,bits); v=sy(b,bits); w=sy(b,bits[[0,2,1,3,4,5,6]])
    ax,bx=a.sum(2),b.sum(2)
    def first(mask,s):
        j=mask.argmax(1); ix=np.arange(len(x))
        z=np.c_[(j+7)/W,ax[ix,j]/7,bx[ix,j]/7,s[ix,j]/7]
        return z*mask.any(1)[:,None]
    return dict(front=first((u==v)&(u!=0),u),
        perm=first((u==w)&(u!=0),u),plain=first((ax==bx)&(ax!=0),u),
        zero=first((u==0)&(v==0),u))

def check():
    check_midnight(1577836800)
    x=np.array([[1,1,0,0,0,0,0],[1,1,0,0,0,0,0]])
    y=np.array([[0,0,0,1,0,0,1],[0,0,0,1,1,0,0]])
    f=parse(x,y)
    assert f["front"][0,0]==7/W and f["front"][1,0]==0
    assert (f["plain"][:,0]==7/W).all()
    q=parse(np.c_[x,[1,0]],np.c_[y,[1,1]])
    np.testing.assert_array_equal(q["front"][0],f["front"][0])
    assert (parse(x,x)["perm"][0,0]==0 and parse(x,x)["front"][0,0]>0)

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(W+1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p[:,:,:4])&(p[:,:,:4]>0),p[:,:,:4],1.0)).transpose(2,0,1)
    body=(c-o)[:,2:];vol=np.diff(p[:,:,4],axis=1)
    x=(body>0).astype(int); y=(vol[:,1:]>0).astype(int);old=(vol[:,:-1]>0).astype(int)
    f=parse(x,y);q=parse(x,old)
    m=np.c_[np.ones(len(end)),np.tanh(body.sum(1)/.05),np.tanh(abs(body).sum(1)/.05),
            x.mean(1),y.mean(1),(x*y).mean(1)]
    f["simple"]=np.zeros_like(f["front"]);f["lag"]=q["front"]
    return {k:np.c_[m,v] for k,v in f.items()},ok,f["front"][:,0]>0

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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
