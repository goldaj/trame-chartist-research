"""D1-993: unique donor of a single final mixed triplet at fixed boundary."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-993-complementary-last-word-pre"
W=8
C=24
POP=np.array([v.bit_count() for v in range(256)],dtype=np.int16)
def masks(w,contig=False):
    n,k=w.shape;s=np.zeros(n,int);b=s.copy();c=s.copy()
    B=np.zeros((n,k),int);C=B.copy()
    for i in range(k):
        z=w[:,i].astype(np.int64)
        if contig:
            if i>=2:c|=1<<(4*w[:,i-2].astype(int)+2*w[:,i-1]+z)
            if i>=1:b|=1<<(2*w[:,i-1]+z)
        else:
            for j in range(4):c|=np.where((b>>j)&1,1<<(2*j+z),0)
            for j in range(2):b|=np.where((s>>j)&1,1<<(2*j+z),0)
        s|=1<<z
        B[:,i]=b;C[:,i]=c
    return B,C

def cuts(x,y,mode="full"):
    a,b=masks(x,mode=="contig");c,d=masks(y,mode=="contig")
    cond=(a==15)&(c==15)&(b!=255)&(d!=255)
    cond&=(POP[b]+POP[d]>=8) if mode=="counts" else ((b|d)==255)
    f=np.where(cond.any(1),cond.argmax(1)+1,0);j=np.maximum(f,1)-1
    u=b[np.arange(len(x)),j];v=d[np.arange(len(x)),j]
    prev=b[np.arange(len(x)),np.maximum(j-1,0)]|d[np.arange(len(x)),np.maximum(j-1,0)]
    new=255^prev
    mixed=(f>0)&(POP[new]==1)&((new&129)==0)
    donor=np.where(mixed,((u&new)>0).astype(int)-((v&new)>0).astype(int),0)
    return f,np.where(f>0,(POP[u&129]-POP[v&129])/2,0),donor

def check():
    words=((np.arange(256)[:,None]>>np.arange(8))&1).astype(np.int8)
    x=np.repeat(words,256,axis=0);y=np.tile(words,(256,1))
    k,_,don=cuts(x,y)
    assert (don!=0).sum()==3720
    np.testing.assert_equal(np.bincount(k),[42976,0,0,0,0,5376,8320,5792,3072])
    assert (cuts(x,y,"contig")[0]>0).sum()==3226

def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(C+W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,c,v=[rows[j,k] for k in (0,3,4)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    r=np.where(v[valid]>0,np.log(c[valid]/o[valid]),0.)
    med=np.median(r[:,:C],axis=1)[:,None]
    x=(v[valid,C:]>np.median(v[valid,:C],axis=1)[:,None]).astype(int)
    y=(r[:,C:]>med).astype(int)
    ylag=(r[:,C-1:-1]>med).astype(int)
    a,s,don=cuts(x,y);b,twin,alt=cuts(x,ylag); c,cs,_=cuts(x,y,"counts"); d,ds,_=cuts(x,y,"contig")
    m=np.c_[np.ones(len(x)),x.mean(1),y.mean(1),np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    out={}
    def token(k,sig,extra=None):
        zero=np.zeros(len(k))
        return np.c_[k/W,sig,zero if extra is None else extra,zero,zero]
    for name,val in dict(front=token(a,s,don),old=token(a,s),present=token(a,s,np.abs(don)),lag=token(b,twin,alt),matched=token(a,s,np.where((b>0)&(b<=a),alt,0)),duration=token(a,0*s),histogram=token(0*a,0*s),counts_only=token(c,0*cs),contig=token(d,ds)).items():
        z=np.zeros((len(end),m.shape[1]+5));z[valid]=np.c_[m,val];out[name]=z
    good_donor=np.zeros(len(end),bool);good_donor[valid]=don!=0
    return out,valid,out["front"][:,-5]>0,good_donor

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
    mat,complete,active,good_donor=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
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
    pack=dict(protocol=PROTOCOL,donor_monitor=int(good_donor[ii].sum()),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-5]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
