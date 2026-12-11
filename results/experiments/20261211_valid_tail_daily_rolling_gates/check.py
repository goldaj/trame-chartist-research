"""D1-1123: simple gates as controls for tail incompatibility."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1121-fee-queue-tail-incomparability-pre"
W=4
G=6
C=24
A=np.array([-2,-1,1,2])
def tails(w):
    return np.stack([(w>=i).sum(axis=2) for i in [1,2,3]],axis=2)
def cuts(x,mode="main"):
    k,span1,span2,age,prev,sg=[np.zeros(len(x),int) for _ in range(6)]
    for i in range(1,W):
        d=x[:,i]-x[:,0];lo=d.min(1);hi=d.max(1);mixed=(lo<0)&(hi>0)
        if mode=="mean":a=np.sign(d.sum(1))*sg<0
        elif mode=="middle":a=np.sign(d[:,1])*sg<0
        else:a=mixed
        hit=(k==0)&(i>=2)&a&((prev>0) if mode!="no_guard" else True)
        k[hit]=i+1;span1[hit]=hi[hit];span2[hit]=-lo[hit];age[hit]=np.where(prev[hit]>0,i+1-prev[hit],0)
        known=(lo>=0)&(hi>0)|(lo<0)&(hi<=0)
        prev[known]=i+1;sg[known]=np.where(hi[known]>0,1,-1)
    return k,span1,span2,age
def check():
    H=[]
    for i in range(4):
        for j in range(4):
            if i==j:continue
            u=np.ones(4,int);u[i]=2;u[j]=0;H.append(u)
    H+=list(4*np.eye(4,dtype=int))
    F=np.array(H)
    idx=(np.arange(16**4)[:,None]>>np.arange(0,16,4))&15
    x=np.stack([F[:,i:].sum(1) for i in [1,2,3]],axis=1)[idx]
    for mode,expect in (("main",[46660,0,0,9152,9724]),("middle",[46128,0,0,9856,9552]),("mean",[45974,0,0,10240,9322]),("no_guard",[40064,0,0,15360,10112])):
        np.testing.assert_equal(np.bincount(cuts(x,mode)[0],minlength=5),expect)
def letters(z):
    m=np.median(np.abs(z[:,:C]),axis=1)[:,None]
    p=z[:,-W*G:];strong=np.abs(p)>m
    return np.where(p>0,2+strong,1-strong).astype(int)
def disjoint(origins,unit):
    if len(origins)==0:return 0
    n=0;last=origins[0]-W*G*unit
    for x in origins:
        if x-last>=W*G*unit:n+=1;last=x
    return n
def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(C+W*G,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,h,l,c,v=[rows[j,k] for k in range(5)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(l>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(h).all(1)&np.isfinite(l).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    o,h,l,c,v=[z[valid] for z in (o,h,l,c,v)]
    log=np.log(c)
    span=h-l;u=(h-np.maximum(o,c))-(np.minimum(o,c)-l)
    diff=np.diff(log,axis=1)
    wk=np.divide(u,span,out=np.zeros_like(u),where=span>0)
    a=letters(diff);b=letters(wk[:,1:]);d=letters(wk[:,:-1])
    v=letters(np.diff(np.log1p(v),axis=1))
    agg=lambda z:tails(z.reshape((-1,W,G)))
    x=agg(a);k,m,g,r=cuts(x)
    kl,ml,gl,il=cuts(agg(d))
    kw,mw,gw,iw=cuts(agg(v))
    kr,mr,gr,ir=cuts(x[:,::-1])
    context=np.c_[np.ones(len(a)),*[np.mean(z==j,1) for z in (a,b) for j in range(4)]]
    out={};zero=np.zeros(len(k),int)
    def token(t,p,m,r):return np.c_[t/W,p/G,m/G,r/W]
    for name,val in dict(front=token(k,m,g,r),masked=token(k,m,zero,r),best_only=token(k,m,zero,zero),middle=token(*cuts(x,"middle")),mean=token(*cuts(x,"mean")),lag=token(kl,ml,gl,il),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),wick=token(kw,mw,gw,iw),reversed=token(kr,mr,gr,ir),joint=token(*cuts(x,"no_guard"))).items():
        z=np.zeros((len(end),context.shape[1]+4));z[valid]=np.c_[context,val];out[name]=z
    return out,valid,out["front"][:,-4]>0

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
        mon=has[ii]; arm_active=has&(z[:,-4]>0); counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()),active_train=int((long&arm_active).sum()),active_short=int((short&arm_active).sum()),active_early=int((early&arm_active).sum()))
        for label,train in (("long",long),("short",short),("early",early)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any() and (name=='histogram' or (train&arm_active).sum()>=40):pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    local=ok&active
    mm=local[ii]
    for name in ("front","masked","best_only","duration","histogram"):
        w=mat[name];pkey="route_"+name;pp[pkey]=q.copy()
        if (long&local).sum()>=40 and mm.any():
            pp[pkey][mm]=np.clip(q[mm]+.5*fit(w,yy,long&local,ii[mm]),0,1)
    idx=np.minimum(np.searchsorted(ht,(ts-2*tr.DAY)[:,None]-tr.DAY*np.arange(24,-1,-1)),len(ht)-1)
    eligible=ok&(ht[idx]==(ts-2*tr.DAY)[:,None]-tr.DAY*np.arange(24,-1,-1)).all(1)&(hx[idx,3]>0).all(1)
    qreturn=np.diff(np.log(np.maximum(hx[idx,3],1e-40)),axis=1)
    feats={"vol":np.std(qreturn,axis=1),"iqr":np.quantile(qreturn,.75,axis=1)-np.quantile(qreturn,.25,axis=1)}
    trn=long&eligible;rate=(trn&active).sum()/trn.sum()
    gates={};f=mat["histogram"]
    for typ,feat in feats.items():
        for direction in ("high","low"):
            ceil=np.quantile(feat[trn],1-rate if direction=="high" else rate)
            z=eligible&((feat>ceil) if direction=="high" else (feat<ceil))
            key=typ+"_"+direction
            train=z&trn;mon=z[ii];pp[key]=q.copy()
            if train.sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(f,yy,train,ii[mon]),0,1)
            gates[key]=dict(train=int(train.sum()),monitor=int(mon.sum()),threshold=float(ceil))
    lookback=365*tr.DAY
    starts=np.searchsorted(ts,ts-lookback)
    roll={}
    for typ,feat in feats.items():
        low=np.full(len(ts),np.nan);high=low.copy()
        for i in np.flatnonzero(eligible):
            sel=eligible[starts[i]:i]
            if sel.sum()<270:continue
            low[i],high[i]=np.quantile(feat[starts[i]:i][sel],[rate,1-rate])
        for direction in ("low","high"):
            m=eligible & ((feat<low) if direction=="low" else (feat>high))
            arm="rolling_"+typ+"_"+direction
            train=long&m;mon=m[ii];pp[arm]=q.copy()
            if train.sum()>=40 and mon.any():pp[arm][mon]=np.clip(q[mon]+.5*fit(mat["histogram"],yy,train,ii[mon]),0,1)
            roll[arm]=dict(train=int(train.sum()),monitor=int(mon.sum()))
    pp["cross"]=pp["route_histogram"]
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-4]*W).astype(int)).tolist(),disjoint_monitor=disjoint(t[(ok&active)[ii]],tr.DAY),disjoint_train=disjoint(ts[long&active],tr.DAY),coverage=int(ok[ii].sum()),active_joint=np.bincount(np.rint(mat["front"][ii][(ok&active)[ii],-2]*G).astype(int),minlength=16).tolist(),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    pack["rolling_gates"]=roll;pack["gate_counts"]=gates;pack["gate_rate_train"]=float(rate)
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))











