"""D1-890: transfer band-limited price/volume alignment to UTC days."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.trame_parallel.valid_edit_band_market import band,check as check_band
from research.trame_parallel.valid_midnight_marker import check_midnight
PROTOCOL="D1-890-preregistered"
W=24
def dist(a,b):
    n,w=a.shape
    last=np.repeat(np.arange(w+1,dtype=np.int8)[:,None],n,axis=1)
    diag=np.zeros((n,w),dtype=np.int8)
    for i in range(1,w+1):
        next_=np.empty_like(last);next_[0]=i
        for j in range(1,w+1):
            next_[j]=np.minimum(np.minimum(last[j]+1,next_[j-1]+1),
                                 last[j-1]+(a[:,i-1]!=b[:,j-1]))
        diag[:,i-1]=next_[i]
        last=next_
    return diag

def packed(a,b,radius=0):
    direct=np.cumsum(a!=b,axis=1)
    e=band(a,b,radius) if radius else dist(a,b);gap=direct-e
    assert (gap>=0).all()
    n,w=a.shape;minpos=np.arange(w)[None,:]>=3
    starts={"main":(gap>0)&minpos,"hamm":(direct>=3)&minpos,
            "ties":(gap==0)&(direct>=3)&minpos}
    def fields(hit):
        j=hit.argmax(1);m=hit.any(1);i=np.arange(n)
        f=np.c_[(j+1)/W,gap[i,j]/W,direct[i,j]/W,e[i,j]/W]
        return f*m[:,None]
    return {k:fields(v) for k,v in starts.items()},np.c_[direct[:,-1]/W,e[:,-1]/W]

def check():
    check_midnight(1577836800)
    check_band()
    a=np.array([[-1,-1,1,-1,1,-1]]);b=np.array([[1,-1,-1,1,-1,1]])
    x,_=packed(a,b)
    assert x["main"][0,0]>0
    j=round(W*x["main"][0,0])
    np.testing.assert_array_equal(x["main"],packed(a[:,:j],b[:,:j])[0]["main"])
    assert not packed(a,a)[0]["main"].any()
    assert not packed(a[:,:j-1],b[:,:j-1])[0]["main"].any()

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(W+1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p[:,:,:4])&(p[:,:,:4]>0),p[:,:,:4],1.0)).transpose(2,0,1)
    body=(c-o)[:,2:];vol=np.diff(p[:,:,4],axis=1)
    a=np.sign(np.round(body,12)).astype(int)
    b=np.sign(np.where(np.isfinite(vol[:,1:]),vol[:,1:],0)).astype(int)
    q=np.sign(np.where(np.isfinite(vol[:,:-1]),vol[:,:-1],0)).astype(int)
    f,last=packed(a,b);lag,_=packed(a,q,2);one,_=packed(a,b,1);two,_=packed(a,b,2);g=two["main"]
    m=np.c_[np.ones(len(end)),np.tanh(body.sum(1)/.05),np.tanh(abs(body).sum(1)/.05),
            a.mean(1),b.mean(1),last]
    return dict(front=np.c_[m,g],simple=np.c_[m,np.zeros_like(g)],free=np.c_[m,f["main"]],
            one=np.c_[m,one["main"]],lag=np.c_[m,lag["main"]]),ok,g[:,0]>0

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
