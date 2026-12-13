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
    out=Counter(); a=Counter(); z=Counter(); errors=Counter()
    for i,t in enumerate(h):
        l=[vals.get(t-j*H) for j in (3,2,1)]
        if any(v is None for v in l):continue
        L=box(l);q,c=parse(L),parse(l)
        out["common"]+=1;a[q]+=1;z[c]+=1
        out["verdict_or_step_changes"]+=int(q!=c)
        out["box_only_fracture"]+=int(q>0 and c<=0)
        out["continuous_only_fracture"]+=int(c>0 and q<=0)
        for tag,d,s in (("boxed",q,L),("exact",c,l)):
            if d<=0:continue
            errors[tag]+=int(wrong[i]);out[tag+"_gain_upper"]+=float(w[i]*wrong[i])
            if d>1:
                out[tag+"_late"]+=1
                out[tag+"_late_instant_absent"]+=int(parse(s[d-1:d])!=1)
                out[tag+"_late_two_absent"]+=int(parse(s[d-2:d])<=0)
    print(json.dumps(dict(n=len(h),baseline=base,box_case=a,exact_case=z,counts=out,errors=errors,oracle={k:base+out[k+"_gain_upper"] for k in ("boxed","exact")}),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
