"""D1-964: causal recency weighting breaks the adjacency transport identity."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1063-quadratic-tournament-pre"
W=18
C=24
def cuts(w,power):
    n=len(w);z=np.zeros(n,int);a=z.copy();b=z.copy();c=z.copy();d=z.copy()
    h=np.zeros((n,3),int);g=h.copy();near=h.copy();old=h.copy()
    f=[]
    cyc=lambda x:(x>0).all(1)|(x<0).all(1)
    for j,k in enumerate(w.T,1):
        for o in range(3):
            q=(o+1)%3
            g[:,o]+=(k==q)*h[:,o]-(k==o)*h[:,q]
            if j>1:
                pre=w[:,j-2];e=((pre==o)&(k==q)).astype(int)-((pre==q)&(k==o))
                near[:,o]+=j**power*e;old[:,o]+=(W+1-j)**power*e
        h[np.arange(n),k]+=1
        gc=cyc(g);nc=(near!=0).all(1)&~cyc(near);oc=(old!=0).all(1)&~cyc(old)
        a[(a==0)&gc&nc]=j;b[(b==0)&gc]=j;c[(c==0)&nc]=j;d[(d==0)&gc&oc]=j
        f.append(np.c_[np.sign(g[:,0]),np.abs(g).min(1),np.abs(near).min(1),np.abs(old).min(1)])
    return a,b,c,d,np.stack(f,1)
def check():
    w=np.array([[int(x) for x in s] for s in ["00011200010","00011122200"]])
    a,b,c,d,_=cuts(w,2)
    np.testing.assert_equal(a,[11,0]);np.testing.assert_equal(b,[11,0]);np.testing.assert_equal(cuts(w,1)[0],[0,0])
    np.testing.assert_equal(cuts((w+1)%3,2)[:4],[a,b,c,d])
    for end in range(1,len(w.T)+1):
        s=np.array([a,b,c,d]);np.testing.assert_equal(cuts(w[:,:end],2)[:4],np.where(s<=end,s,0))
def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(C+W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,c,v=[rows[j,k] for k in (0,3,4)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    r=np.log(c[valid]/o[valid])
    lo,hi=np.quantile(r[:,:C],[1/3,2/3],axis=1)
    w=(r[:,C:]>lo[:,None]).astype(int)+(r[:,C:]>hi[:,None]).astype(int)
    w=np.where(v[valid,C:]>0,w,1)
    a,b,c,d,f=cuts(w,2);lin,_,_,_,fl=cuts(w,1);ii=np.arange(len(w))
    m=np.c_[np.ones(len(w)),*[np.mean(w==i,axis=1) for i in range(3)],np.mean(w[:,1:]!=w[:,:-1],axis=1)]
    def co(k,rev=False,g=f,power=2):
        n=np.maximum(k,1);j=n-1
        return np.c_[k/W,w[ii,j]/2,g[ii,j,0],g[ii,j,1]/(W*W),g[ii,j,3 if rev else 2]/(W**(power+1))]*(k>0)[:,None]
    active=a>0
    out={}
    for name,val in dict(front=co(a),linear=co(lin,g=fl,power=1),global_cycle=co(b),local_transitive=co(c),older_weight=co(d,True),matched=co(b*active),duration=co(a)*np.array([1,0,0,0,0]),histogram=co(a)*0).items():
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
