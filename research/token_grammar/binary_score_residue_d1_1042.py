"""D1-1042: XOR residues at fixed three-voice boundaries."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1042-binary-score-residue-pre"
W=15
C=24
POW=2**np.arange(W-1,-1,-1)
def rank(v):
    b={};r=0
    for z in v:
        while z:
            p=z.bit_length()-1
            if p in b:z^=b[p]
            else:b[p]=z;r+=1;break
    return r
def describe(w):
    n=len(w)//3
    a=[int(w[i*n:(i+1)*n],2) for i in range(3)]
    b=[int(w[i::3],2) for i in range(3)]
    def min_dist(x):return min((x[i]^x[j]).bit_count() for i,j in [(0,1),(0,2),(1,2)])
    def span(x):return max(i.bit_count() for i in x)-min(i.bit_count() for i in x)
    return rank(a)-rank(b),all(a) and all(b) and len(set(a))==len(set(b))==3,min_dist(a)-min_dist(b),span(a)-span(b),max((a[0]^a[1]^a[2]).bit_count(),(b[0]^b[1]^b[2]).bit_count())
def scan(w):
    any_rank=0
    for n in (12,15):
        if len(w)<n:break
        d,valid,g,p,z=describe(w[:n])
        if d and not any_rank:any_rank=n
        if d and valid:return n,d,g,p,any_rank,z
    return 0,0,0,0,any_rank,0
TABLE=np.array([scan(format(i,'015b')) for i in range(2**W)])
def cuts(w):return TABLE[w@POW].T
def check():
    assert np.sum(TABLE[:,0]==12)==2000 and np.sum(TABLE[:,0]==15)==998
    assert dict(zip(*np.unique(TABLE[TABLE[:,0]>0,-1],return_counts=True)))=={2:2387,4:611}
    assert scan('000010111001111')[-1]==4 and scan('000010111101110')[-1]==2
    assert all(describe(format(i,'09b'))[0]==0 for i in range(512))
    assert scan('000101000011')[0]==12 and scan('000100111000')[0]==0
def disjoint(origins,unit):
    if len(origins)==0:return 0
    n=0;last=origins[0]-W*unit
    for x in origins:
        if x-last>=W*unit:n+=1;last=x
    return n
def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(C+W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,h,l,c,v=[rows[j,k] for k in range(5)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(l>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(h).all(1)&np.isfinite(l).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    o,h,l,c,v=[z[valid] for z in (o,h,l,c,v)]
    a=(c[:,C:]>o[:,C:]).astype(int)
    wick=(np.log(h/np.maximum(o,c))>np.log(np.minimum(o,c)/l)).astype(int)
    b=wick[:,C:];x=(c[:,C-1:-1]>o[:,C-1:-1]).astype(int)
    k,d,g,p,s,z=cuts(a);l,ld,lg,lp,_,lz=cuts(x);wk,wd,wg,wp,_,wz=cuts(b);ik,idd,ig,ip,_,iz=cuts(1-a)
    context=np.c_[np.ones(len(a)),a.mean(1),b.mean(1),np.mean(a!=b,axis=1),np.mean(a[:,1:]!=a[:,:-1],axis=1),np.mean(b[:,1:]!=b[:,:-1],axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,d,g,p):return np.c_[t/W,d,g/W,p/W]
    for name,val in dict(front=token(k,d,z,zero),previous=token(k,d,g,p),inverse=token(ik,idd,iz,zero),masked=token(k,d,zero,zero),unfiltered=token(s,zero,zero,zero),lag=token(l,ld,lz,zero),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),wick=token(wk,wd,wz,zero)).items():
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
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-4]*W).astype(int)).tolist(),disjoint_monitor=disjoint(t[(ok&active)[ii]],tr.DAY),disjoint_train=disjoint(ts[long&active],tr.DAY),residue_four=int(np.isclose(mat['front'][ii,-2],4/W).sum()),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))













