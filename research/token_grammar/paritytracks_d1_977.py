"""D1-977: one versus two parity tracks at a fixed contract frontier."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-977-parity-tracks-pre"
W=18
C=24
EDGE=np.array([[-1,0,1],[0,-1,2],[1,2,-1]])
def cuts(w,v):
    n=len(w);z=np.zeros(n,int);a=z.copy();b=z.copy();c=z.copy();d=z.copy()
    p=np.full((n,3),-1,int);q=p.copy();live=np.ones(n,bool);sh=live.copy()
    f=np.zeros((n,w.shape[1],5));g=f.copy()
    rows=np.arange(n); seen=np.zeros((n,2,3),bool)
    for t in range(2,w.shape[1]):
        k=EDGE[w[:,t-2],w[:,t]]
        def push(m,live,s):
            j=np.maximum(k,0);prev=m[rows,j];bad=(k>=0)&(prev>=0)&(prev!=s)
            live&=~bad
            write=(k>=0)&(prev<0);m[rows[write],j[write]]=s[write]
            full=(m>=0).all(1);return live&full&(m.sum(1)%2==1),full,bad
        strict,full,bad=push(p,live,v[:,t-1]);rot,xf,xb=push(q,sh,v[:,t-2])
        for x,m in [(a,strict),(b,rot),(c,full),(d,bad)]:
            x[(x==0)&m]=t+1
        has=k>=0;seen[rows[has],t%2,k[has]]=True
        single=seen.all(2).any(1)
        f[:,t]=np.c_[p,(k+1)/3,single];g[:,t]=np.c_[q,(k+1)/3,single]
    return a,b,c,d,f,g
def check():
    w=np.array([[int(k) for k in "0011220"]]*3)
    v=np.array([[0,0,0,0,0,1,0],[0]*7,[0,1,0,0,0,0,0]])
    a,b,c,d,f,g=cuts(w,v)
    np.testing.assert_equal(a,[7,0,0]);np.testing.assert_equal(d,[0,0,4]);assert f[0,6,4]==1
    av,bv,cv,dv,fv,gv=cuts(np.array([[0,0,1,2,2]]),np.array([[0,0,1,0,0]]))
    assert av[0]==5 and fv[0,4,4]==0
    # Reverse the ordinal naming of labels, not the order of the word.
    np.testing.assert_equal(cuts(2-w,v)[:4],[a,b,c,d])
    qq=np.stack([a,b,c,d])
    for end in range(1,8):
        np.testing.assert_equal(cuts(w[:,:end],v[:,:end])[:4],np.where(qq<=end,qq,0))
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
    lo,hi=np.quantile(r[:,:C],[1/3,2/3],axis=1)
    w=(r[:,C:]>lo[:,None]).astype(int)+(r[:,C:]>hi[:,None]).astype(int)
    high=v[valid,C:]>np.median(v[valid,:C],axis=1)[:,None]
    a,b,c,d,f,g=cuts(w,high);ii=np.arange(len(w))
    m=np.c_[np.ones(len(w)),*[np.mean(w==i,axis=1) for i in range(3)],np.mean(w[:,1:]!=w[:,:-1],axis=1)]
    def co(k,kind):
        j=np.maximum(k,1)-1; z=f[ii,j,:4].copy()
        if kind=="front":z[:,3]=f[ii,j,4]
        if kind=="parity_only":z[:,3]=0
        if kind=="duration":z[:,:]=0
        return np.c_[k/W,z]*(k>0)[:,None]
    active=a>0
    out={}
    for name,val in dict(front=co(a,"front"),prior_token=co(a,"prior"),parity_only=co(a,"parity_only"),duration=co(a,"duration"),histogram=co(a,"duration")*0).items():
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
    v=mat["front"][ii]; lattice={k:dict(joint=int(((v[:,-5]*W==k)&(v[:,-1]==0)).sum()),single=int(((v[:,-5]*W==k)&(v[:,-1]==1)).sum())) for k in range(5,W+1)}
    pack=dict(track_counts_by_length=lattice,protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-5]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
