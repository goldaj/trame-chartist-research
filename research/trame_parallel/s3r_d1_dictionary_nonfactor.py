"""D1-991: dictionary collision with all words nonfactorable."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-991-dictionary-nonfactor-pre"
W=11
C=24
def ambiguous(words):
    u={x[len(y):] for x in words for y in words if x!=y and x.startswith(y)}
    seen=set()
    while u:
        if any(s in words for s in u):return True
        nxt=set()
        for s in u:
            for x in words:
                if x.startswith(s):nxt.add(x[len(s):])
                if s.startswith(x):nxt.add(s[len(x):])
        seen.update(u);u=nxt-seen
    return False

def factor(word,a,b):
    v=[True]+[False]*len(word)
    for i in range(len(word)):
        if v[i]:
            for x in (a,b):
                if word.startswith(x,i):v[i+len(x)]=True
    return v[-1]

def lut():
    vals=np.zeros((2048,6),int)
    for i in range(len(vals)):
        w=f"{i:011b}";a=w[:2];b=w[2:5]
        if ambiguous((a,b)):continue
        for k in range(8,12):
            c=w[5:k]
            if len({a,b,c})!=3:continue
            if vals[i,2]==0 and any(c.startswith(z) or z.startswith(c) for z in (a,b)):
                vals[i,2]=k
            amb=ambiguous((a,b,c))
            if vals[i,4]==0 and amb and not ambiguous((a,c)) and not ambiguous((b,c)) and not factor(c,a,b) and not factor(b,a,c):
                vals[i,4]=k;vals[i,5]=c.count("1")
            if vals[i,0]==0 and amb:
                vals[i,0]=k
                vals[i,1]=1 if not ambiguous((a,c)) and not ambiguous((b,c)) else -1
                vals[i,3]=int(any(c.startswith(z) for z in (a,b)))
    return vals

TABLE=lut()

def cuts(x,y):
    w=np.concatenate([y[:,:2],x[:,2:5],x[:,5:]^y[:,5:]],axis=1)
    return TABLE[w@(1<<np.arange(10,-1,-1))].T

def check():
    np.testing.assert_equal(np.bincount(TABLE[:,0]),[1608,0,0,0,0,0,0,0,240,112,76,12])
    assert (TABLE[:,1]==1).sum()==244
    assert (TABLE[:,4]>0).sum()==174
    assert ((TABLE[:,4]>0)&(TABLE[:,4]>TABLE[:,0])).sum()==6
    assert ((TABLE[:,2]>0)&(TABLE[:,0]==0)).sum()==304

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
    old,kind,k,_,a,count=cuts(x,y)
    _,_,_,_,b,tcount=cuts(x,ylag)
    s=np.where(a>0,count/np.maximum(a-5,1),0)
    twin=np.where(b>0,tcount/np.maximum(b-5,1),0)
    m=np.c_[np.ones(len(x)),x.mean(1),y.mean(1),np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    out={}
    def token(k,sig):
        zero=np.zeros(len(k))
        return np.c_[k/W,sig,zero,zero,zero]
    for name,val in dict(front=token(a,s),lag=token(b,twin),matched=token(a,np.where((b>0)&(b<=a),twin,0)),duration=token(a,0*s),histogram=token(0*a,0*s),prefix=token(k,0*s),loose=token(old,kind)).items():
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
