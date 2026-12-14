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
def make(nom,real):
    ds=sorted(set(nom)&set(real))
    t=[];X=[]
    for d0,d1 in zip(ds,ds[1:]):
        z=int((d1+timedelta(days=1,hours=6)).timestamp())
        dn=np.subtract(nom[d1],nom[d0])
        dr=np.subtract(real[d1],real[d0])
        if (d1-d0).days>4:continue
        X.append([*dn,*dr]);t.append(z)
    return np.array(t),np.array(X)
def features(q,t,X):
    j=np.searchsorted(t,q,side='right')-1
    k=np.maximum(j,0);avail=(j>=0)&(q-t[k]<86400)
    assert (q[avail]-t[k[avail]]>=0).all()
    V=np.where(avail[:,None],X[k],0)
    n5,n10,r5,r10=V.T
    gap=n10-r10
    on=avail&(np.abs(n10)<=1)&(np.abs(r10)>=2)
    assert np.all(gap[on]*r10[on]<0)
    return np.array([np.where(on,np.sign(r10),0),np.sign(r10),np.where(on,np.sign(r5),0),np.sign(n10)]).T,avail,on
def main(ref,dn,dr):
    t,y,prior,p=load(ref,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383","additive")
    use=t>=B(2020)
    t,y,prior,p=[a[use] for a in (t,y,prior,p)]
    nom,real=load_rates(dn,False),load_rates(dr,True)
    R,V=make(nom,real);orig=t-86400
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
    out=dict(n=n,source_nominal=len(nom),source_real=len(real),eligible=int(eligible[M].sum()),gate=int(gate[M].sum()),gate_editions=len(np.unique(np.searchsorted(R,orig[M][gate[M]],side="right")-1)),baseline=score(ym,bm),arms={})
    for j,name in enumerate(("flat_nominal_reveals_real","all_real10","real5_on_gate","nominal10")):
        e=F[:,j]
        nz=e[A][e[A]!=0];anchor=int(nz[0]) if len(nz) else 1
        coeff=min([0,-.01,.01,-.02,.02],key=lambda a:(-score(y[A],(p+a*e>prior)[A]),abs(a),a*anchor))
        q=(p+coeff*e>prior)[M]
        delta=q[i].astype(int)-bm[i].astype(int)
        dd=.5*((delta*w).sum(axis=1)/w1-(delta*~w).sum(axis=1)/w0)
        out["arms"][name]=dict(coeff=coeff,accuracy=score(ym,q),signal_nonzero=int(np.count_nonzero(e[M])),repairs=int(((q==ym)&(bm!=ym)).sum()),new_errors=int(((q!=ym)&(bm==ym)).sum()),interval=[float(z) for z in np.quantile(dd,[.05,.95])])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
