"""D1-981: distinguish opposite corners versus one wall at fixed front."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-981-diagonal-corners-pre"
W=16
C=24
def scan(a,m,b):
    n,k=a.shape;st=np.zeros(n,int);cl=np.zeros(n,bool);left=np.zeros(n,int);bounded=np.zeros(n,bool);left_top=np.zeros(n,bool)
    f=np.zeros((n,k,4));p=np.zeros((n,k),bool);seal=p.copy()
    for j in range(k):
        x=m[:,j];outer=2-a[:,j]-b[:,j];done=x&(st>0)&bounded&cl
        p[:,j]=done&((left+outer)>0);seal[:,j]=done&((left+outer)==0)
        typ=np.where(done&(left==1)&(outer==1),np.where(left_top!=(a[:,j]==0),1,-1),0)
        f[:,j]=np.c_[st/W,left/2,outer/2,typ]
        new=(~x)&(st==0)
        if j:bounded[new]=m[new,j-1];left[new]=2-a[new,j-1]-b[new,j-1];left_top[new]=a[new,j-1]==0
        cl[new]=True;cl&=~((~x)&(outer>0))
        st=np.where(x,0,st+1)
    return p,seal,f
def cuts(a,m,b):
    n,k=a.shape;leak,seal,f=scan(a,m,b);p=z=np.zeros_like(leak);g=f.copy()
    p=p.copy()
    for j in range(1,k+1):
        ix=np.arange(j);ix[:j-j%2]^=1
        s,q,h=scan(a[:,:j],m[:,:j],b[:,ix])
        p[:,j-1]=s[:,-1];g[:,j-1]=h[:,-1]
    first=lambda q:np.where(q.any(1),q.argmax(1)+1,0)
    return first(leak),first(p),first(leak|seal),first(seal),f,g
def check():
    a=np.array([[1,0,1,1],[0,1,1,1]],int);m=np.array([[1,1,0,1]]*2,bool);b=np.ones_like(a)
    out=cuts(a,m,b);np.testing.assert_equal(out[0],[4,0]);np.testing.assert_equal(out[3],[0,4])
    at=np.array([[0,1,1],[0,1,0]]);mt=np.array([[1,0,1]]*2,bool);bt=np.array([[1,1,0],[1,1,1]])
    z=cuts(at,mt,bt);np.testing.assert_equal(z[0],[3,3]);np.testing.assert_equal(z[4][:,2,3],[1,-1])
    a=np.c_[a,[0,1]];m=np.c_[m,[True,False]];b=np.c_[b,[0,0]];full=np.stack(cuts(a,m,b)[:4])
    for end in range(1,6):
        np.testing.assert_equal(cuts(a[:,:end],m[:,:end],b[:,:end])[:4],np.where(full<=end,full,0))
def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(C+W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,h,l,c,v=[rows[j,k] for k in range(5)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(np.stack([o,h,l,c,v])).all((0,2))&(h>=l).all(1)
    o,h,l,c,v=[z[valid] for z in (o,h,l,c,v)]
    r=np.where(v>0,np.log(c/o),0.)
    wk=(h-np.maximum(o,c)-np.minimum(o,c)+l)/np.maximum(h-l,1e-12)
    med=lambda z:z[:,C:]>np.median(z[:,:C],axis=1)[:,None]
    top=med(wk).astype(int);mid=med(r);bot=med(v).astype(int)
    a,b,p,s,f,g=cuts(top,mid,bot);ii=np.arange(len(top))
    m=np.c_[np.ones(len(top)),top.mean(1),mid.mean(1),bot.mean(1),np.mean(mid[:,1:]!=mid[:,:-1],axis=1)]
    def co(k,source=f,mode="full"):
        j=np.maximum(k,1)-1;v=source[ii,j].copy()
        if mode=="ablate":v[:,3]=0
        if mode=="duration":v[:,:]=0
        return np.c_[k/W,v]*(k>0)[:,None]
    active=a>0
    out={}
    for name,val in dict(front=co(a),rotated=co(b,g),matched=co(a,g),ablate=co(a,mode="ablate"),duration=co(a,mode="duration"),histogram=co(a)*0).items():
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
    v=mat["front"][ii];types={k:int(((v[:,-5]>0)&(v[:,-1]==s)).sum()) for k,s in (("opposite",1),("same_wall",-1),("other",0))}
    pack=dict(corner_counts=types,protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-5]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
