from itertools import accumulate
import sys,json,hashlib
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def load(ref,sha,key):
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()==sha
    with np.load(ref,allow_pickle=False) as g:
        t,y,prior,p=(g[z] for z in ("t","y","prior",key))
    assert np.all(np.diff(t)>0) and t[-1]<B(2022)
    return t,y.astype(bool),prior,p
from decimal import Decimal
from xml.etree import ElementTree as ET
from datetime import timedelta
DS="{http://schemas.microsoft.com/ado/2007/08/dataservices}"
MP="{http://schemas.microsoft.com/ado/2007/08/dataservices/metadata}"
PINS={
    (2020,True):"116ac7bd9d93fceaa6dd2a671d069a4c8d67e7f08e75966cebea12c4da253268",
    (2021,True):"ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004",
    (2020,False):"59444366e710574c87cce249192d24dcb688915df77533757d0786e6f3cc9736",
    (2021,False):"879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef"}
def load_rates(folder,real):
    out={}
    for year in (2020,2021):
        p=Path(folder)/(f"{year}.xml" if real else f"yield-{year}.xml")
        d=p.read_bytes()
        assert hashlib.sha256(d).hexdigest()==PINS[year,real]
        for e in ET.fromstring(d).iter(MP+"properties"):
            dt=datetime.fromisoformat(e.findtext(DS+"NEW_DATE")).replace(tzinfo=timezone.utc)
            assert dt.year==year and dt not in out
            fields=[e.findtext(DS+prefix+str(k)+"YEAR") for k in (5,10) for prefix in [("TC_" if real else "BC_")]]
            if all(fields): 
                ll=[100*Decimal(f) for f in fields]
                assert all(x==int(x) for x in ll)
                out[dt]=tuple(map(int,ll))
    return out
def echo(w):
    p=None;c=0
    for i,(a,b) in enumerate(w,1):
        q=(a,b)
        if p:
            k,j,s=p
            if -s in q:p=None;c+=1
            elif q[1-j]==s:return i,j,s,i-k,c
            elif i-k==2:p=None
        elif (a==0)!=(b==0):
            j=0 if a else 1;p=i,j,q[j]
    return 0,-1,0,0,c
def make(E):
    days=sorted(d for d in E if d<datetime(2021,12,6,tzinfo=timezone.utc));rows=[];ts=[];history=[]
    for a,b in zip(days,days[1:]):
        if (b-a).days>4:history=[];continue
        u,v=(int(z>=2)-int(z<=-2) for z in np.subtract(E[b],E[a]))
        history.append((u,v))
        d,j,s,lag,k=echo(history)
        if d:
            assert d==len(history)
            history=[]
        rows.append((s,v if d else 0,v,u if u==v else 0))
        ts.append(int((b+timedelta(days=1,hours=6)).timestamp()))
    return np.array(ts),np.array(rows)
def features(q,t,V):
    j=np.searchsorted(t,q,side="right")-1
    k=np.maximum(j,0);avail=(j>=0)&(q-t[k]<86400)
    assert (q[avail]-t[k[avail]]>=0).all()
    z=np.where(avail[:,None],V[k],0)
    return z,avail,z[:,0]!=0
def main(ref,dr):
    t,y,prior,p=load(ref,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383","additive")
    use=t>=B(2020)
    t,y,prior,p=[a[use] for a in (t,y,prior,p)]
    real=load_rates(dr,True)
    R,V=make(real);orig=t-86400
    assert (t%86400==0).all()
    F,eligible,gate=features(orig,R,V)
    for k in (90,450,len(t)-1):
        keep=R<=orig[k]
        for a,b in zip(features(orig[:k+1],R[keep],V[keep]),(F,eligible,gate)):
            assert np.array_equal(a,b[:k+1])
    M=t>=B(2021);A=~M;base=p>prior
    def score(y,q):return (q[y].mean()+(~q[~y]).mean())/2
    ym=y[M];bm=base[M];n=len(ym)
    rng=np.random.default_rng(911);b=7
    i=(rng.integers(0,n,size=(1000,(n+b-1)//b,1))+np.arange(b)).reshape(1000,-1)[:,:n]%n
    w=ym[i];w0=np.sum(~w,axis=1);w1=np.sum(w,axis=1)
    out=dict(n=n,source_real=len(real),eligible=int(eligible[M].sum()),gate=int(gate[M].sum()),gate_editions=len(np.unique(np.searchsorted(R,orig[M][gate[M]],side="right")-1)),baseline=score(ym,bm),arms={})
    for j,name in enumerate(("echo_confirmed","real10_same_echo_gate","real10_all","simultaneous_agreement")):
        e=F[:,j]
        nz=e[A][e[A]!=0];anchor=int(nz[0]) if len(nz) else 1
        coeff=min([0,-.01,.01,-.02,.02],key=lambda a:(-score(y[A],(p+a*e>prior)[A]),abs(a),a*anchor))
        q=(p+coeff*e>prior)[M]
        delta=q[i].astype(int)-bm[i].astype(int)
        dd=.5*((delta*w).sum(axis=1)/w1-(delta*~w).sum(axis=1)/w0)
        out["arms"][name]=dict(coeff=coeff,accuracy=score(ym,q),signal_nonzero=int(np.count_nonzero(e[M])),repairs=int(((q==ym)&(bm!=ym)).sum()),new_errors=int(((q!=ym)&(bm==ym)).sum()),interval=[float(z) for z in np.quantile(dd,[.05,.95])])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
