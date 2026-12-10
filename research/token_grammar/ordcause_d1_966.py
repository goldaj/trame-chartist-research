"""D1-966: causal alphabetic compression penalty boundary."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1065-ordered-code-cause-pre"
W=18
C=24
DEP=np.array([[1,2,3,3],[1,3,3,2],[2,2,2,2],[2,3,3,1],[3,3,2,1]])
def cuts(w):
    n=len(w);z=np.zeros(n,int);a=z.copy();b=z.copy();c=z.copy();comp=z.copy()
    h=np.zeros((n,4),int);ever=np.zeros(n,bool);f=[]
    for j,k in enumerate(w.T,1):
        h[np.arange(n),k]+=1
        ranked=np.sort(h,axis=1)
        free=np.minimum(2*j,3*j-2*ranked[:,3]-ranked[:,2])
        ordered=(h@DEP.T).min(1)
        penalty=ordered-free
        assert (penalty>=0).all()
        allseen=(h>0).all(1);hit=(penalty>0)&allseen
        a[(a==0)&ever&hit&(2*ranked[:,3]<=j)]=j
        b[(b==0)&ever&hit]=j
        c[(c==0)&hit]=j
        comp[(comp==0)&allseen]=j
        ever|=allseen&(penalty==0)
        unique=((h==ranked[:,3,None]).sum(1)==1)
        edge=unique&((h[:,0]==ranked[:,3])|(h[:,3]==ranked[:,3]))
        inner=unique&~edge
        f.append(np.c_[free,penalty,ranked[:,3],edge,inner])
    return a,b,c,comp,np.stack(f,1)
def check():
    w=np.array([[int(k) for k in s] for s in ["000231","011231"]])
    a,b,c,d,z=cuts(w)
    np.testing.assert_equal(a,[0,6]);np.testing.assert_equal(z[:,-1,0],[11,11])
    np.testing.assert_equal(z[:,-1,1],[0,1])
    np.testing.assert_equal(cuts(3-w)[:4],[a,b,c,d])
    for end in range(1,len(w.T)+1):
        q=np.array([a,b,c,d]);np.testing.assert_equal(cuts(w[:,:end])[:4],np.where(q<=end,q,0))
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
    bounds=np.quantile(r[:,:C],[.25,.5,.75],axis=1)
    w=sum((r[:,C:]>thr[:,None]).astype(int) for thr in bounds)
    a,b,c,d,f=cuts(w);p,_,_,_,fp=cuts(np.array([0,2,1,3])[w]);ii=np.arange(len(w))
    m=np.c_[np.ones(len(w)),*[np.mean(w==i,axis=1) for i in range(4)],np.mean(w[:,1:]!=w[:,:-1],axis=1)]
    def co(k,g=f):
        n=np.maximum(k,1);j=n-1
        return np.c_[k/W,w[ii,j]/3,g[ii,j,0]/(3*n),g[ii,j,1]/n,g[ii,j,2]/n]*(k>0)[:,None]
    active=a>0
    out={}
    oldval=co(a)
    k=np.maximum(a,1)-1
    edge=(f[ii,k,3]>0)&active;inner=(f[ii,k,4]>0)&active
    dur=oldval*np.array([1,0,0,0,0])
    geom=dur.copy();geom[:,1]=edge;geom[:,2]=inner
    for name,val in dict(front=geom,edge_only=geom*np.array([1,1,0,0,0]),inner_only=geom*np.array([1,0,1,0,0]),edge_sparse=geom*edge[:,None],inner_sparse=geom*inner[:,None],original=oldval,duration=dur,histogram=dur*0).items():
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
