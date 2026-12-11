"""D1-1218: hard head-of-line versus stack on an identical typed stream."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
import sklearn

from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1218-six-hour-head-block-causal"
def fit_capacity(x,y,train,ev,quadratic):
    a=x[train]; mu=a.mean(0); sd=np.maximum(.001,a.std(0))
    u=np.clip((a-mu)/sd,-4,4);v=np.clip((x[ev]-mu)/sd,-4,4)
    if quadratic:
        i,j=np.triu_indices(u.shape[1])
        u=np.c_[u,u[:,i]*u[:,j]];v=np.c_[v,v[:,i]*v[:,j]]
    m=u.mean(0);std=np.maximum(.001,u.std(0))
    u=(u-m)/std;v=(v-m)/std
    f=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[train]-y[train].mean())/len(u))
    return v@f
def xor_check():
    a=np.tile(np.array([[1.,1.],[1.,-1.],[-1.,1.],[-1.,-1.]]),(8,1))
    y=np.prod(a,axis=1)>0; trn=np.arange(len(a))<16; ev=np.arange(16,len(a))
    assert np.max(np.abs(fit_capacity(a,y,trn,ev,False)))<1e-10
    assert np.array_equal(fit_capacity(a,y,trn,ev,True)>0,y[ev])
def decode(sym,mode):
    a=[];b=[];c=[];z=typ=dep=0
    for i,k in enumerate(sym,1):
        for d,mode2 in ((a,"fifo"),(b,"lifo"),(c,"any")):
            j=next((j for j,x in enumerate(d) if x==-k),-1) if mode2=="any" else (0 if mode2=="fifo" else len(d)-1)
            if d and j>=0 and d[j]==-k: d.pop(j)
            else: d.append(k)
        dep=max(dep,len(a),len(b))
        if not z and dep>=2:
            if mode=="unordered" and not c: z=i;typ=1
            if mode=="compete" and (not a)!=(not b): z=i;typ=1 if not a else -1
    return z,typ
def matrix(s,mode):
    N,u=s.shape; a=np.zeros((N,u),int);b=a.copy();c=a.copy()
    ia=np.zeros(N,int);ib=ia.copy();ic=ia.copy();D=ia.copy();first=ia.copy();typ=ia.copy()
    row=np.arange(N); positions=np.arange(u)[None]
    for j in range(u):
        k=s[:,j]
        ca=(ia>0)&(a[:,0]==-k); a[ca,:-1]=a[ca,1:]; a[row[~ca],ia[~ca]]=k[~ca]; ia+=np.where(ca,-1,1)
        cb=(ib>0)&(b[row,np.maximum(ib-1,0)]==-k); b[row[~cb],ib[~cb]]=k[~cb]; ib+=np.where(cb,-1,1)
        match=(c==-k[:,None])&(positions<ic[:,None])
        cc=match.any(1); ix=match.argmax(1); c[row[cc],ix[cc]]=c[row[cc],ic[cc]-1];c[row[~cc],ic[~cc]]=k[~cc];ic+=np.where(cc,-1,1)
        D=np.maximum(D,np.maximum(ia,ib))
        cond=((ia==0)!=(ib==0)) if mode=="compete" else ic==0
        use=(first==0)&(D>=2)&cond
        first[use]=j+1
        typ[use]=np.where(ia[use]==0,1,-1) if mode=="compete" else 1
    return np.c_[first>0,first/u,typ]
def features(x,h,K=24):
    r=x.reshape(-1,12,K//4).sum(2);v=h.reshape(-1,12,K//4).sum(2)
    rel=np.c_[np.zeros(len(v),bool),v[:,1:]>v[:,:-1]]
    s=np.where(r>0,1,-1);q=s*(1+rel)
    ctx=np.c_[np.mean(s>0,1),np.mean(r==0,1),r.sum(1)/(np.abs(r).sum(1)+1e-12)]
    a=matrix(q,"compete");v=matrix(q,"unordered")
    fake=matrix(s*(1+(np.arange(12)[None,:]%2)),"compete")
    return dict(front=np.c_[ctx,a],duration=np.c_[ctx,a[:,:2]],unordered=np.c_[ctx,v],alternating=np.c_[ctx,fake],histogram=ctx)
def check():
    from itertools import product
    rows=np.array(list(product((-2,-1,1,2),repeat=6)))
    for mode in ("compete","unordered"):
        z=matrix(rows,mode)
        for i,s in enumerate(rows):
            f,a=decode(s,mode)
            assert np.array_equal(z[i],[f>0,f/6,a])
    assert decode([1,2,-1,-2],"compete")== (4,1)
    assert decode([1,2,-2,-1],"compete")== (4,-1)
    assert decode([1,-1,1,-1],"compete")== (0,0)

def run(out):
    check();xor_check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=ht,hx
    stamp=lambda x:int(np.datetime64(x,"s").astype(int));ts=ht[(ht>=stamp("2012-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    parts={};mask=[]
    for j in range(0,len(ts),512):
        want=(ts[j:j+512]-2*tr.DAY)[:,None]-tr.H1*np.arange(72,-1,-1)
        ix=np.minimum(np.searchsorted(mt,want),len(mt)-1)
        closes=mx[ix,3]; vol=mx[ix[:,1:],4]
        keep=(mt[ix]==want).all(axis=1)&(closes>0).all(axis=1)&np.isfinite(closes).all(axis=1)&(vol>=0).all(axis=1)&np.isfinite(vol).all(axis=1)&(np.where(np.isfinite(vol),vol,0).reshape(-1,3,24).sum(axis=2)>0).all(axis=1)
        x=np.diff(np.log(np.where(keep[:,None],closes,1)),axis=1)
        h=np.where(keep[:,None],vol,0)
        m=features(x,h,K=24)
        for k,z in m.items():parts.setdefault(k,[]).append(z)
        mask.append(keep)
    arms={k:np.concatenate(v) for k,v in parts.items()};ok=np.concatenate(mask)&oo
    emb=stamp("2017-01-01")-20*tr.DAY
    early=(ts<emb)&ok;long=early&(ts>=stamp("2013-01-01"));short=long&(ts>=stamp("2015-01-01"))
    mon=ok[ii];count={}; pp={"base":q.copy()};active=ok&(arms["front"][:,-3]>0)
    for k,z in arms.items():
        for name,train in (("long",long),("short",short)):
            delta=fit_capacity(z,yy,train,ii[mon],False)
            pr=q.copy();pr[mon]=np.clip(q[mon]+.5*delta,0,1)
            pp[f"{k}_{name}"]=pr
    pp["cross"]=pp.pop("front_long")
    count={"front":[int(((arms["front"][:,-3]>0)&mask).sum()) for mask in (early,long,short)]+[int(active[ii].sum())]}
    j=dict(protocol=PROTOCOL,sklearn=sklearn.__version__,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(mon.sum()),closures=int(active[ii].sum()),counts=count,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),matched=summary(t[mon],y[mon],p[mon],{k:v[mon] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(j,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,valid=mon,**pp)
if __name__=="__main__":run(Path(sys.argv[1]))
