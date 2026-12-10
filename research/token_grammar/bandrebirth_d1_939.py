"""D1-939: strict relocation of a rolling price-band intersection."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-939-freeze"
from research.trame_parallel.valid_midnight_marker import check_midnight
W=24
def boundaries(lo,hi):
    n=len(lo);seen=np.zeros(n,bool);hole=seen.copy()
    l=np.zeros(n);h=l.copy();s=l.copy();u=l.copy()
    f=np.zeros(n,int);r=f.copy();side=l.copy();old_side=l.copy()
    for j in range(2,lo.shape[1]):
        left=lo[:,j-2:j+1].max(1);right=hi[:,j-2:j+1].min(1)
        good=left<=right
        q=good&hole
        st=np.where(left>h,1,np.where(right<l,-1,0))
        take=(f==0)&q&(st!=0)
        f[take]=j+1;side[take]=st[take];s[take]=(left[take]+right[take]-l[take]-h[take])/2
        take=(r==0)&q
        r[take]=j+1;old_side[take]=st[take];u[take]=(left[take]+right[take]-l[take]-h[take])/2
        hole=(hole|seen)&~good
        l[good]=left[good];h[good]=right[good];seen|=good
    return (f,side,s),(r,old_side,u)

def check():
    check_midnight(1577836800)
    lo=np.array([[0,0,0,0,0],[0,1,0,0,0],[0,0,0,1,0]])
    hi=np.array([[1,2,1,0,0],[1,1,1,0,0],[0,0,0,1,0]])
    a,b=boundaries(lo,hi)
    assert a[0].tolist()==[0,5,0] and a[1].tolist()==[0,-1,0]
    for cut in range(1,6):
        x,y=boundaries(lo[:,:cut],hi[:,:cut])
        for z,ref in ((x,a),(y,b)):
            for a1,b1 in zip(z,ref):np.testing.assert_equal(a1,np.where(ref[0]<=cut,b1,0))
    nn,mm=boundaries(lo+20,hi+20)
    np.testing.assert_equal(nn,a);np.testing.assert_equal(mm,b)

def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,h,l,c=[rows[j,k] for k in range(4)]
    ok=(t[j]==grid).all(axis=1)&(l>0).all(axis=1)&(o>0).all(axis=1)&(c>0).all(axis=1)&np.isfinite(o).all(axis=1)&np.isfinite(c).all(axis=1)
    ok&=np.isfinite(l).all(axis=1)&np.isfinite(h).all(axis=1)&(h>=l).all(axis=1)
    ol,hh,ll,cl=map(np.log,(o[ok],h[ok],l[ok],c[ok]))
    f,r=boundaries(ll,hh)
    body,_=boundaries(np.minimum(ol,cl),np.maximum(ol,cl))
    width=hh-ll;cent=(hh+ll)/2
    m=np.c_[np.ones(len(cl)),np.sign(np.diff(cl,axis=1)).mean(1),np.tanh(100*width.mean(1)),
            np.tanh(100*(cent[:,-1]-cent[:,0])),np.sign(np.diff(cent,axis=1)).mean(1)]
    def co(arm,allow):
        k,sign,gap=arm
        return np.c_[k/W,sign,np.tanh(100*gap)]*(allow&(k>0))[:,None]
    every=np.ones(len(cl),bool);x=co(f,every)
    arms=dict(front=x,soft=co(r,every),matched=co(r,f[0]>0),body=co(body,every),duration=x*np.array([1,0,0]),simple=np.zeros_like(x))
    out={}
    for name,val in arms.items():
        z=np.zeros((len(end),m.shape[1]+3));z[ok]=np.c_[m,val];out[name]=z
    return out,ok,out["front"][:,-3]>0

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2012-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;early=(ts<emb)&ok;long=early&(ts>=stamp("2013-01-01"));short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()))
        for label,train in (("long",long),("short",short),("early",early)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-3]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
