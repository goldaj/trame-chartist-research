"""D1-893: ordered pair parity boundary on UTC daily windows."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.trame_parallel.gram_parity_order import scan
from research.trame_parallel.valid_midnight_marker import check_midnight
PROTOCOL="D1-893-preregistered"
W=24

def parse(x,y):
    px=np.bitwise_xor.accumulate(x,axis=1);py=np.bitwise_xor.accumulate(y,axis=1)
    u=np.bitwise_xor.accumulate(np.c_[np.zeros(len(x),dtype=int),px[:,:-1]]&y,axis=1)
    v=np.bitwise_xor.accumulate(np.c_[np.zeros(len(x),dtype=int),py[:,:-1]]&x,axis=1)
    c=np.bitwise_xor.accumulate(x&y,axis=1)
    assert np.array_equal(u^v,(px&py)^c)
    ok=(px==0)&(py==0)&(np.arange(x.shape[1])[None,:]>=3)
    all_=dict(dual=ok&(u==1)&(v==1),co=ok&(c==1),plain=ok)
    state=np.c_[px[:,-1],py[:,-1],c[:,-1],u[:,-1],v[:,-1]]
    i=np.arange(len(x));out={}
    sx=x.cumsum(1);sy=y.cumsum(1)
    for k,b in all_.items():
        j=b.argmax(1);cnt=j+1;m=b.any(1)
        fields=np.c_[cnt/W,sx[i,j]/cnt,sy[i,j]/cnt,(u[i,j]+v[i,j])/2]
        out[k]=fields*m[:,None]
    return out,state

def check():
    check_midnight(1577836800)
    w=np.array([[0,0,0,1,2,1,2],[0,0,0,1,1,2,2]])
    f,a=parse(w>>1,w&1)
    for i,x in enumerate(w):
        s,t=scan(x)
        assert np.rint(f["dual"][i,0]*W)==s[0]
        np.testing.assert_array_equal(a[i],t)
    assert f["dual"][0,0]>0 and f["dual"][1,0]==0
    q=np.c_[w,[[3],[1]]]
    np.testing.assert_array_equal(parse(q>>1,q&1)[0]["dual"][0],f["dual"][0])

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(W+1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p[:,:,:4])&(p[:,:,:4]>0),p[:,:,:4],1.0)).transpose(2,0,1)
    body=(c-o)[:,2:];vol=np.diff(p[:,:,4],axis=1)
    x=(body>0).astype(int); y=(vol[:,1:]>0).astype(int);old=(vol[:,:-1]>0).astype(int)
    f,st=parse(x,y);q,_=parse(x,old)
    m=np.c_[np.ones(len(end)),np.tanh(body.sum(1)/.05),np.tanh(abs(body).sum(1)/.05),
            x.mean(1),y.mean(1),(x*y).mean(1),st]
    g=f["dual"]
    return dict(front=np.c_[m,g],co=np.c_[m,f["co"]],plain=np.c_[m,f["plain"]],
                simple=np.c_[m,np.zeros_like(g)],lag=np.c_[m,q["dual"]]),ok,g[:,0]>0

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
