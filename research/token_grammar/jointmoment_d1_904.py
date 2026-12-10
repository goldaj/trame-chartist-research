"""D1-904: strict opposition jointly across neutral sign assignments."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="D1-904-preregistered"
from research.trame_parallel.valid_midnight_marker import check_midnight
W=10

from research.token_grammar.circlepivot_h1_987 import discretize
from research.trame_parallel.valid_jointmoment_market import compare

def jointly(p,a,m,total):
    z=(p==0);n=z.sum(1)
    w=np.sort(np.where(z,a,999),axis=1);v=np.sort(np.where(z,-a,999),axis=1)
    offset=m-z@a
    lo=offset.copy(); hi=offset.copy()
    ok=np.ones(len(p),dtype=bool)
    for k in range(p.shape[1]+1):
        vtot=total+2*k-n
        ok&=(k>n)|((vtot!=0)&np.where(vtot>0,hi<0,lo>0))
        if k<p.shape[1]:
            lo+=2*w[:,k];hi-=2*v[:,k]
    return ok

def encode(x):
    out=np.zeros((len(x),6,4))
    for n in range(4,x.shape[1]+1):
        p=x[:,:n];a=2*np.arange(n)-n+1
        m=p@a;total=p.sum(1);null=(p==0).sum(1);radius=(p==0)@abs(a)
        conflict=m*total<0;strict=abs(m)>radius;balanced=abs(total)>null
        both=conflict&strict&balanced;joint=jointly(p,a,m,total)
        assert not (both&~joint).any()
        masks=(joint,both,joint&~both,joint&conflict,conflict&strict)
        values=np.c_[np.full(len(x),n/W),m/(W*W),total/W,radius/(W*W)]
        for j,k in enumerate(masks):
            fit=k&(out[:,j,0]==0);out[fit,j]=values[fit]
    out[:,5,0]=out[:,0,0]
    return out

def check():
    check_midnight(1577836800)
    w=("12002","0011220012","2222201110")
    x=np.array([[int(v)-1 for v in s.ljust(10,'1')] for s in w])
    z=encode(x)
    for i,x0 in enumerate(x):
        s=''.join(str(k+1) for k in x0)
        np.testing.assert_array_equal(np.rint(z[i,:4,0]*W),compare(s))
        for j,n in enumerate(np.rint(z[i,:4,0]*W).astype(int)):
            if n:np.testing.assert_array_equal(encode(x[i:i+1,:n])[0,j,:],z[i,j])

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(W-1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    body=np.log(np.where(np.isfinite(p[:,:,3])&(p[:,:,3]>0),p[:,:,3],1.))-np.log(np.where(np.isfinite(p[:,:,0])&(p[:,:,0]>0),p[:,:,0],1.))
    x=discretize(body,.0015)
    z=encode(x)
    m=np.c_[np.ones(len(end)),np.tanh(body.sum(1)/.05),np.tanh(abs(body).sum(1)/.05),
            (x==-1).mean(1),(x==1).mean(1),(x[:,:5]==0).mean(1),(x[:,5:]==0).mean(1)]
    f={k:np.c_[m,z[:,i]] for i,k in enumerate(("front","both","extra","literal","marginal","duration"))}
    return dict(**f,simple=np.c_[m,np.zeros_like(z[:,0])]),ok,z[:,0,0]>0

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
