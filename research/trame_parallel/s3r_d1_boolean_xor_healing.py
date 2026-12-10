"""D1-995: first recovery after a disagreement of OR and XOR rank."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-995-boolean-xor-healing-pre"
W=8
C=24
def tables():
    tables=np.zeros((128,3),np.int8)
    for S in range(128):
        want={i+1 for i in range(7) if S&(1<<i)}
        sp={0}
        for v in want:sp|={t^v for t in sp}
        tables[S,1]=len(sp).bit_length()-1
        tables[S,2]=len(want)
        if not want:continue
        tables[S,0]=3
        for a in range(1,8):
            if want<={a}:tables[S,0]=1;break
            if any(want<={a,b,a|b} for b in range(1,8) if b!=a):tables[S,0]=2
    return tables
TAB=tables()
def cuts(bits):
    S=np.bitwise_or.accumulate(np.where(bits>0,1<<np.maximum(bits-1,0),0),axis=1)
    b,x,n=TAB[S].transpose(2,0,1)
    def first(w):
        return np.where(w.any(1),w.argmax(1)+1,0)
    k=first(b!=x); m=first(n>=3); q=first(b>=3); r=first(x>=3)
    sign=np.sign((b-x)[np.arange(len(bits)),np.maximum(k,1)-1])*(k>0)
    fourth=first(n>=4)
    heal=np.where((k>0)&(fourth>0),fourth,0)
    return heal,sign*(heal>0),fourth,k,sign
def check():
    for s in range(128):
        want={i+1 for i in range(7) if s&(1<<i)}
        val=3
        for z in range(128):
            if z.bit_count()>=val:continue
            span={0}
            for h in range(7):
                if z&(1<<h):span|={v|(h+1) for v in span}
            if want<=span:val=z.bit_count()
        assert TAB[s,0]==val
    a=(np.arange(32768)[:,None]>>np.arange(0,15,3))&7
    _,_,_,k,sign=cuts(a)
    np.testing.assert_equal(np.bincount(k),[29480,0,0,1536,1152,600])
    assert (sign==1).sum()==822 and (sign==-1).sum()==2466
    m=(np.arange(262144)[:,None]>>np.arange(0,18,3))&7
    rec,_,f,_,_=cuts(m)
    assert (rec>0).sum()==20064 and (f>0).sum()==175560

def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(C+W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,c,v,hi,lo=[rows[j,k] for k in (0,3,4,1,2)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    valid&=np.isfinite(hi).all(1)&np.isfinite(lo).all(1)&(hi>=lo).all(1)
    r=np.where(v[valid]>0,np.log(c[valid]/o[valid]),0.)
    med=np.median(r[:,:C],axis=1)[:,None]
    x=(v[valid,C:]>np.median(v[valid,:C],axis=1)[:,None]).astype(int)
    y=(r[:,C:]>med).astype(int)
    ylag=(r[:,C-1:-1]>med).astype(int)
    hi,lo,o,c=[v[valid] for v in (hi,lo,o,c)]
    w=np.divide(hi-np.maximum(o,c)-np.minimum(o,c)+lo,hi-lo,out=np.zeros_like(hi),where=hi>lo)
    w=(w[:,C:]>np.median(w[:,:C],axis=1)[:,None]).astype(int)
    a,s,quad,begin,orient=cuts(4*x+2*y+w)
    b,twin,*_=cuts(4*x+2*ylag+w)
    m=np.c_[np.ones(len(x)),x.mean(1),y.mean(1),np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    out={}
    def token(k,sig,gap=None):
        zero=np.zeros(len(k))
        return np.c_[k/W,sig,zero if gap is None else gap,zero,zero]
    for name,val in dict(front=token(a,s,np.where(a>0,(a-begin)/W,0)),lag=token(b,twin),matched=token(a,np.where((b>0)&(b<=a),twin,0)),duration=token(a,0*s),histogram=token(0*a,0*s),fourth=token(quad,0*s),original=token(begin,orient)).items():
        z=np.zeros((len(end),m.shape[1]+5));z[valid]=np.c_[m,val];out[name]=z
    return out,valid,out["front"][:,-5]>0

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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-5]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
