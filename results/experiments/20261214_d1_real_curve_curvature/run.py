from pathlib import Path
import xml.etree.ElementTree as ET
from datetime import datetime,timezone
from decimal import Decimal
import sys,hashlib,json
import numpy as np
B=lambda y,m=1:int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())
D=86400
NS='http://schemas.microsoft.com/ado/2007/08/dataservices'
def sha(p,x):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==x
def data(path,prefix):
    grid={}
    for q in ET.parse(path).getroot().iter():
        if not q.tag.endswith("}properties"):continue
        txt=q.findtext("{"+NS+"}NEW_DATE");assert txt
        day=int(datetime.fromisoformat(txt[:10]+'T00:00:00+00:00').timestamp())
        assert B(2021)<=day<B(2022)
        if day>=B(2021,12):continue
        vals=[q.findtext("{"+NS+"}"+prefix+f"_{m}YEAR") for m in (5,10,30)]
        if any(not x for x in vals):continue
        z=[100*Decimal(x) for x in vals];assert all(x==int(x) for x in z)
        assert day not in grid
        grid[day]=np.array(z,dtype=int)
    return grid
def forward(z):return 2*z[1]-z[0]
assert forward([-1,1,0])==3 and forward([1,-1,0])==-3
def signs(d):
    x,y,z=map(int,d);C=5*y-4*x-z
    g=lambda n:int(n>0)-int(n<0)
    return (g(C),g(y),g(z-x),g(C) if abs(C)>10 else 0,g(y) if abs(C)>10 else 0)
assert signs([3,3,3])==(0,1,0,0,0)
assert signs([0,2,0])[3]==0 and signs([0,3,0])[3]==1
def main(real,ref):
    sha(real,"ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004")
    sha(ref,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")
    h=3600;target_gap=86400;block=7
    q=data(real,"TC");k=sorted(q);ev={}
    for a,b in zip(k,k[1:]):
        if b-a>4*D:continue
        L=b+D+6*3600
        assert L>b and L%3600==0
        ev[L]=signs(q[b]-q[a])
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2021))&(g["t"]<B(2022))
        t,y,prior,p=(g[z][use] for z in ("t","y","prior","additive"))
    assert len(t)==365 and (t%target_gap==0).all()
    orig=t-target_gap
    times=np.array(sorted(ev))
    idx=np.searchsorted(times,orig,side="right")-1
    j=np.maximum(idx,0);elapsed=orig-times[j]
    mask=(idx>=0)&(elapsed<D)
    assert np.all(elapsed[mask]>=0)
    F=np.array([ev[x] for x in times])[j];F[~mask]=0
    M=t>=B(2021,7);A=~M
    y=y.astype(bool);base=p>prior
    def score(y,q):return (q[y].mean()+(~q[~y]).mean())/2
    ym=y[M];bm=base[M];n=len(ym)
    train_cert=len(set(j[A&(F[:,3]!=0)]))
    out=dict(n=n,train_n=int(A.sum()),events=len(ev),eligible_train=int(mask[A].sum()),eligible_monitor=int(mask[M].sum()),cert_train=train_cert,cert_monitor=len(set(j[M&(F[:,3]!=0)])),baseline=score(ym,bm),arms={})
    rng=np.random.default_rng(911);b=block
    i=(rng.integers(0,n,size=(1000,(n+b-1)//b,1))+np.arange(b)).reshape(1000,-1)[:,:n]%n
    w=ym[i];w0=np.sum(~w,axis=1);w1=np.sum(w,axis=1)
    assert (w0>0).all() and (w1>0).all()
    for r,key in enumerate(("curvature","delta_ten","slope_30_5","guarded_curv","same_guard_ten")):
        x=F[:,r]
        if r>=3 and train_cert<20:
            out["arms"][key]=dict(no_fit=True,signal_nonzero=int(np.count_nonzero(x[M])));continue
        coeff=min([0,-.01,.01,-.02,.02],key=lambda a:(-score(y[A],(p+a*x>prior)[A]),abs(a),a))
        q=(p+coeff*x>prior)[M]
        delta=q[i].astype(int)-bm[i].astype(int)
        dd=.5*((delta*w).sum(axis=1)/w1-(delta*~w).sum(axis=1)/w0)
        out["arms"][key]=dict(coeff=coeff,accuracy=score(ym,q),signal_nonzero=int(np.count_nonzero(x[M])),repairs=int(((q==ym)&(bm!=ym)).sum()),new_errors=int(((q!=ym)&(bm==ym)).sum()),interval=[float(z) for z in np.quantile(dd,[.05,.95])])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
