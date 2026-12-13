from datetime import datetime,timedelta,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import numpy as np
import hashlib,sys,json
H=3600
def y0(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def check(f,h):assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
def sig(x):return 1/(1+np.exp(-x))
import csv,zipfile,io
def features(s):
    v=np.asarray([u[2] for u in s[3:]])
    r=np.sign(s[-1][1]-s[3][0]); side=np.sign(v)
    arm=side[0] if np.all(side==side[0]) and side[0]==-r and r else 0
    return [arm*abs(v).mean(),arm,r,v.mean(),(sum(u[2] for u in s[:3])/3) if arm else 0.]
assert features([(1,1,-.2)]*3+[(2,1,.3)]*3)==[.3,1.,-1.,.3,-.20000000000000004]
assert features([(1,1,0.)]*3+[(2,1,-.3)]*3)[:2]==[0,0]
def measure(t,y,a,b,p,q):
    E=np.column_stack(((~a&b)&~y,(a&~b)&~y,(~a&b)&y,(a&~b)&y))
    # a and b are correctness indicators rather than direction.
    r=E.sum(axis=0);n=np.array([(~y).sum(),y.sum()])
    effect=lambda r,n:50*((r[...,0]-r[...,1])/n[...,0]+(r[...,2]-r[...,3])/n[...,1])
    _,g=np.unique(t.astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    sums=np.stack([np.bincount(g,weights=x,minlength=g.max()+1) for x in [*E.T,~y,y]],axis=1)
    rng=np.random.default_rng(17);z=sums[rng.integers(0,len(sums),size=(999,len(sums)))].sum(axis=1)
    CI=np.quantile(effect(z[:,:4],z[:,4:]),[.025,.975])
    ba=lambda a:50*(a[y].mean()+a[~y].mean())
    return dict(n=len(t),cut=ba(a),arm=ba(b),delta=float(effect(r,n)),CI95=CI.tolist(),repair_harm_by_negative_positive_class=r.tolist(),relative_brier_delta=float(np.mean((q-y)**2-(p-y)**2)))
def main(directory,base):
    root=Path(directory);files=sorted(root.glob('ETHBTC-1h-202[01]-*.zip.CHECKSUM'))
    assert len(files)==24 and hashlib.sha256(b''.join(x.read_bytes() for x in files)).hexdigest()=='bfde2dc009fd0e9b4b305abb10094818c52aa548347160ee8a13bb14c870047f'
    check(base,'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')
    A={};dropped=0
    for f in files:
        p=root/f.stem;check(p,f.read_text().split()[0])
        with zipfile.ZipFile(p) as z, z.open(z.namelist()[0]) as b:
            for r in csv.reader(io.TextIOWrapper(b)):
                ms=int(r[0]); end=int(r[6]); V,B=(float(r[k]) for k in (5,9))
                if end-ms!=H*1000-1 or ms%(H*1000)!=0 or V<=0 or not 0<=B<=V:
                    dropped+=1;continue
                t=(end+1)//1000; assert y0(2020)<t<=y0(2022) and t not in A
                o,c,V,B=(float(r[k]) for k in (1,4,5,9));assert V>0 and 0<=B<=V
                A[t]=(o,c,V,B)
    with np.load(base,allow_pickle=False) as f:t,y,prior,p=(f[k] for k in ('t','y','prior','additive'))
    assert np.array_equal(t,np.arange(y0(2017),y0(2022),24*H))
    rows=[]
    for i,q in enumerate(t):
        if not y0(2020)<=q<y0(2022):continue
        origin=q-24*H;dates=list(range(origin-36*H,origin,H))
        assert len(dates)==36 and dates[-1]==origin-H
        if not all(d in A for d in dates):continue
        V=[A[d] for d in dates]; s=[]
        for j in range(0,36,6):
            w=V[j:j+6]
            s.append((w[0][0],w[-1][1],2*sum(v[3] for v in w)/sum(v[2] for v in w)-1))
        rows.append((i,features(s)))
    X=np.asarray([x for _,x in rows]); k=np.array([i for i,_ in rows])
    t,y,prior,p=t[k],y[k].astype(bool),prior[k],p[k]
    z=np.clip(np.log(p/(1-p))-np.log(prior/(1-prior)),-20,20)
    train=t<y0(2021);a=(p>prior)==y
    jl=int(datetime(2021,7,1,tzinfo=timezone.utc).timestamp())
    out=dict(excluded_source_rows=dropped,training=int(train.sum()),test=int((~train).sum()),arms={});saved={}
    for name,x in zip(('absorption','mask_only','price','all_flow','lag_mask'),X.T):
        b=0.;u=x[train]
        for _ in range(24):
            pr=sig(z[train]+b*u)
            b-=(u@(pr-y[train])+2*b)/((u*u)@(pr*(1-pr))+2)
        q=sig(z+b*x);g=np.where(x!=0,z+b*x>0,p>prior)==y
        saved[name]=(g,q);out['arms'][name]=dict(beta=float(b),active_train=int(np.count_nonzero(u)),evaluation={})
        for l,j in [('2021a',~train&(t<jl)),('2021b',t>=jl),('pooled',~train)]:
            out['arms'][name]['evaluation'][l]=dict(active=int((x[j]!=0).sum()),**measure(t[j],y[j],a[j],g[j],sig(z[j]),q[j]))
    k=~train;g,q=saved['absorption']
    out['direct']={n:measure(t[k],y[k],b[k],g[k],p[k],q[k]) for n,(b,p) in saved.items() if n!='absorption'}
    print(json.dumps(out,indent=2))
if __name__=='__main__':main(*sys.argv[1:])
