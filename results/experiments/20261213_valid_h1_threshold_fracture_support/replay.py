from collections import Counter
import csv,gzip,hashlib,json,sys
from fractions import Fraction
from datetime import datetime,timezone
from decimal import Decimal
from pathlib import Path
import numpy as np
B=int(datetime(2021,1,1,tzinfo=timezone.utc).timestamp())
E=int(datetime(2022,1,1,tzinfo=timezone.utc).timestamp())
H=3600
def verify(f,d):assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==d
def describe(a):
    op,lo,hi,cl,V=a[0][1],min(b[3] for b in a),max(b[2] for b in a),a[-1][4],sum(b[5] for b in a)
    if lo==hi or op==cl or V<=0:return None
    r=Fraction(cl-lo)/Fraction(hi-lo)
    assert 0<=r<=1
    return r,cl>op
def parse(x):
    L=[-1,-1]; U=[5,5]
    for j,p in enumerate(x,1):
        for i,(r,up) in enumerate(p):
            if up:U[i]=min(U[i],r)
            else:L[i]=max(L[i],r)
        if any(a>=b for a,b in zip(L,U)):return -j
        if max(L)>=min(U):return j
    return 0
def box(a):return tuple(tuple((min(3,int(4*r)),up) for r,up in p) for p in a)
def main(feed,ref):
    assert parse((((1,True),(1,False)),))==1 and parse((((1,True),(0,False)),))==0
    verify(feed,"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70")
    verify(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    vals={}; day=None; acc=[];prev=-1
    with gzip.open(feed,'rt') as f:
        for x in csv.DictReader(f):
            t=int(datetime.fromisoformat(x['datetime_utc']).timestamp())
            assert B<=t<E and t%60==0 and t>prev
            prev=t; hour=t//H
            if hour!=day:acc=[];day=hour
            acc.append((t,*(Decimal(x[k]) for k in ("open","high","low","close","volume"))))
            if t%H==3540 and len(acc)==60 and acc[0][0]==t-3540:
                u,v=describe(acc),describe(acc[-5:])
                if u is not None and v is not None:vals[t+60]=(u,v)
    with np.load(ref,allow_pickle=False) as t:
        dom=(t["t"]>=B)&(t["t"]<E)
        h,y,p,b=([x[i] for i in np.flatnonzero(dom)] for x in (t["t"],t["y"],t["prior"],t["cut"]))
    Y=np.asarray(y,dtype=int);w=.5/np.bincount(Y)[Y]
    wrong=(np.asarray(b)>p)!=(Y==1);base=float(w[~wrong].sum())
    h=np.array(h)
    good=np.zeros(len(h),bool); flags=np.zeros((len(h),3),bool)
    for i,t in enumerate(h):
        l=[vals.get(t-j*H) for j in (3,2,1)]
        if any(v is None for v in l):continue
        good[i]=1; c=parse(l)
        flags[i,0]=c>0
        flags[i,1]=c>1 and parse(l[c-1:c])!=1
        flags[i,2]=flags[i,1] and parse(l[c-2:c])<=0
    assert good.sum()==8725 and flags[:,0].sum()==1661
    dt=h.astype('datetime64[s]')
    _,m=np.unique(dt.astype('datetime64[M]'),return_inverse=True)
    band=np.searchsorted([.03,.08],np.abs(np.asarray(b)-p),side='right')
    strata=(m*24+(h//H)%24)*3+band
    rng=np.random.default_rng(17)
    out={}
    for j,key in enumerate(("all","needs_past_vs_instant","needs_past_vs_two")):
        mask=flags[:,j];T=int(mask.sum());k=T//2
        e=np.bincount(Y[mask&wrong],minlength=2).tolist()
        u=np.bincount(Y[mask&~wrong],minlength=2).tolist()
        ww=np.array([.5/sum(Y==0),.5/sum(Y==1)])
        repairs=sorted([i for i in w[mask&wrong]],reverse=True)
        harms=sorted([i for i in w[mask&~wrong]])
        req=next((x for x in range(max(0,k-len(harms)),min(k,len(repairs))+1)
            if base+sum(repairs[:x])-sum(harms[:k-x])>=.60),None)
        P=np.zeros(999,int)
        for group in np.unique(strata[mask]):
            src=np.flatnonzero(good&(strata==group)); n=int(sum(mask&(strata==group)))
            P+=np.array([wrong[rng.choice(src,n,replace=False)].sum() for _ in P])
        out[key]=dict(support=T,err_by_class=e,correct_by_class=u,rate=sum(e)/T,
            control_mean=float(P.mean()/T),control_interval=(np.quantile(P,[.025,.975])/T).tolist(),control_ge=int(sum(P>=sum(e))),
            oracle=base+float(ww@e),budget_flips=k,min_good_at_budget=req,minimum_ppv=None if req is None else req/k)
    print(json.dumps(dict(baseline=base,cases=out),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
