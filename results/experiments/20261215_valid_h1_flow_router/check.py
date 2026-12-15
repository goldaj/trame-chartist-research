from pathlib import Path
from hashlib import sha256
from decimal import Decimal
import csv, io, zipfile, json,sys
import numpy as np
H=3600
END=1640995200
def read(p,pin):
    p=Path(p); assert sha256(p.read_bytes()).hexdigest()==pin
    with np.load(p) as f:return dict(f)
a=read(sys.argv[2],"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
b=read(sys.argv[3],"a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01")
for k in ('t','y','prior','cut'):np.testing.assert_equal(a[k],b[k])
t=a['t'];o=t-H;y=a['y'];p=a['prior'];base=a['cut']
assert len(t)==43800 and np.all(t%H==0) and np.all(np.diff(t)>0) and t.max()<END
keys=['min15','min5','only_h1']
P=np.stack([b[k] for k in keys]);u=base>p;v=P>p
dis=v!=u
src={};hashes={};reject=0
for yr in (2020,2021):
    for m in range(1,13):
        ym=f'{yr}-{m:02}'
        f=Path(sys.argv[1])/f'BTCUSDT-1h-{ym}.zip'
        raw=f.read_bytes(); pin,name=Path(str(f)+'.CHECKSUM').read_text().split()
        assert name.lstrip('*')==f.name and sha256(raw).hexdigest()==pin
        hashes[ym]=pin
        A=int(np.datetime64(ym,'s').astype(int))
        B=int((np.datetime64(ym,'M')+1).astype('datetime64[s]').astype(int))
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            assert z.namelist()==[f.stem+'.csv']
            for row in csv.reader(io.StringIO(z.read(z.namelist()[0]).decode())):
                if row[0].lower() in ('open_time','opentime'):continue
                q,c=int(row[0]),int(row[6])
                if not A*1000<=q<B*1000 or q%(H*1000) or c!=q+H*1000-1:
                    reject+=1;continue
                s=(c+1)//1000
                if s>=END:continue
                assert s not in src
                op,cl,vol,buy=map(Decimal,[row[1],row[4],row[7],row[10]])
                assert op.is_finite() and cl.is_finite() and op>0 and cl>0 and 0<=buy<=vol and vol.is_finite()
                d=2*buy-vol
                src[s]=(int(d>0)-int(d<0),int(cl>op)-int(cl<op))
def features(orig,book):
    if orig-H not in book or orig-2*H not in book:return (False,0,0,0)
    return True,book[orig-H][0],book[orig-2*H][0],book[orig-H][1]
toy={H:(1,1),2*H:(-1,1)}
assert features(3*H,toy)==features(3*H,{**toy,3*H:(1,-1),4*H:(-1,-1)})
R=np.asarray([features(k,src) for k in o])
m=R[:,0].astype(bool)&dis.any(0)
k=u.astype(int)*8+np.array([1,2,4])@dis
codes=[k, k*3+R[:,1]+1, k*3+R[:,2]+1, k*3+R[:,3]+1]
train=(o>=1577836800)&(t<1609459200)
test=o>=1609459200
assert np.all(np.isfinite(P)) and np.all(np.isfinite(base))
def gates(Y):
    wt=np.where(Y[train],.5/sum(Y[train]),.5/sum(~Y[train]))
    g=np.where((u==Y)[train],-1,1)*wt
    out=[]
    for c in codes:
        f=np.zeros(len(y),bool); n=0
        for j in np.unique(c[train&m]):
            z=(c==j)&m
            if (z&train).sum()>=48 and g[z[train]].sum()>0:
                f|=z;n+=1
        out.append((f,n))
    return out
A=gates(y)
for (f,n),(f1,n1) in zip(A,gates(np.where(test,~y,y))):
    np.testing.assert_equal(f,f1); assert n==n1
Y=y[test];U=u[test];hit=U==Y;w=np.where(Y,.5/sum(Y),.5/sum(~Y))
g=np.unique((o[test]+3*86400)//604800,return_inverse=True)[1]
ix=np.random.default_rng(20261215).integers(g.max()+1,size=(4096,g.max()+1))
den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)[ix].sum(1)
r=dict(n=int(test.sum()), rejected=reject, n_train=int(train.sum()), train_eligible=int((m&train).sum()),
       test_eligible=int((m&test).sum()),cut=float(w@hit),cut_brier=float(np.square(base[test]-Y).mean()),
       oracle=float(w@(hit|m[test])), source=hashes)
ixp=dis.argmax(0)
for nm,(f,n) in zip(['mask','flow','lag','price'],A):
    z=f[test];d=z*np.where(hit,-1,1)
    q=np.where(f,P[ixp,np.arange(len(o))],base)[test]
    np.testing.assert_equal(q>p[test],U^z)
    num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)[ix].sum(1)
    r[nm]=dict(score=float(w@(hit^z)),cells=n,fix=int((z&~hit).sum()),harm=int((z&hit).sum()),
                brier=float(np.square(q-Y).mean()),pp95=(100*np.quantile((num/den).mean(1),[.025,.975])).tolist())
print(json.dumps(r,indent=2))
