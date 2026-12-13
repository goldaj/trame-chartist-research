from datetime import datetime,timezone
from collections import Counter
import numpy as np
import csv,io,zipfile,hashlib,sys,json
from pathlib import Path
H=3600
def y0(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def sha(b):return hashlib.sha256(b).hexdigest()
META=[('ETHBTC','bfde2dc009fd0e9b4b305abb10094818c52aa548347160ee8a13bb14c870047f',24,36),
      ('PAXGUSDT','8463f2d9a4968393181722b8efce1f70f4c00d9b100a46f9b9113e6c43255dbb',16,48)]
def read(root,p):
    sym,digest,n,span=p;root=Path(root)
    files=sorted(root.glob(f'{sym}-1h-202[01]-*.zip.CHECKSUM'))
    assert len(files)==n and sha(b''.join(x.read_bytes() for x in files))==digest
    live={};bad={};allset=set()
    for f in files:
        p=root/f.stem;assert sha(p.read_bytes())==f.read_text().split()[0]
        with zipfile.ZipFile(p) as z,z.open(z.namelist()[0]) as b:
            for r in csv.reader(io.TextIOWrapper(b)):
                ms,end=int(r[0]),int(r[6]);assert y0(2020)*1000<=ms<y0(2022)*1000
                t=ms//1000+H;assert t not in allset;allset.add(t)
                V,B=float(r[5]),float(r[9]);q=[]
                if ms%(H*1000)!=0 or end-ms!=H*1000-1:q.append('clock')
                if not V>0:q.append('empty_volume')
                if not 0<=B<=V:q.append('taker_outside')
                if q:bad[t]='+'.join(q)
                else:live[t]=(B,V)
    return live
def sig(x):return 1/(1+np.exp(-x))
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
def score(U):
    b=sum(x for x,_ in U);v=sum(y for _,y in U)
    return 2*b/v-1
assert np.isclose(score([(1,2),(4,5)]),3/7)
def main(e,p,base):
    E,P=[read(path,m) for path,m in zip((e,p),META)]
    assert sha(Path(base).read_bytes())=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(base,allow_pickle=False) as f:t,y,prior,pred=(f[k] for k in ('t','y','prior','additive'))
    assert np.array_equal(t,np.arange(y0(2017),y0(2022),24*H))
    rows=[]
    for i,q in enumerate(t):
        if not y0(2020)<=q<y0(2022):continue
        origin=q-24*H;d=list(range(origin-48*H,origin,H))
        assert len(d)==48 and d[-1]==origin-H
        if not all(x in E and x in P for x in d):continue
        a=score([E[x] for x in d[24:]]);b=score([P[x] for x in d[24:]]);c=score([P[x] for x in d[:24]])
        m=a*b<0
        rows.append((i,[((a-b)/2)*m,(a-b)/2,np.sign(a-b)*m,((a-c)/2)*m,a,b]))
    k=np.array([i for i,_ in rows]);X=np.array([x for _,x in rows])
    t,y,prior,pred=t[k],y[k].astype(bool),prior[k],pred[k]
    z=np.clip(np.log(pred/(1-pred))-np.log(prior/(1-prior)),-20,20)
    train=t<y0(2021);a=(pred>prior)==y
    labels=['opposite','plain_diff','sign','stale_gold','additive']
    out=dict(training=int(train.sum()),test=int((~train).sum()),arms={});save={}
    jl=int(datetime(2021,7,1,tzinfo=timezone.utc).timestamp())
    for name,I in zip(labels,[[0],[1],[2],[3],[4,5]]):
        U=X[:,I];sd=U[train].std(axis=0);assert np.all(sd>0)
        U=U/sd;b=np.zeros(len(I));W=U[train];ztr=z[train];ytr=y[train]
        for _ in range(24):
            q=sig(ztr+W@b)
            b-=np.linalg.solve((W.T*(q*(1-q)))@W+20*np.eye(len(b)),W.T@(q-ytr)+20*b)
        d=U@b;q=sig(z+d);g=np.where(d!=0,z+d>0,pred>prior)==y
        save[name]=(g,q);out['arms'][name]=dict(beta=b.tolist(),active_train=int(np.count_nonzero(d[train])),evaluation={})
        for l,j in [('2021a',~train&(t<jl)),('2021b',t>=jl),('pooled',~train)]:
            out['arms'][name]['evaluation'][l]=dict(active=int((d[j]!=0).sum()),**measure(t[j],y[j],a[j],g[j],sig(z[j]),q[j]))
    k=~train;g,q=save['opposite']
    out['direct']={n:measure(t[k],y[k],b[k],g[k],p[k],q[k]) for n,(b,p) in save.items() if n!='opposite'}
    print(json.dumps(out,indent=2))
if __name__=='__main__':main(*sys.argv[1:])
