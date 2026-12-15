from datetime import datetime, timedelta, timezone
from pathlib import Path
from io import TextIOWrapper
from hashlib import sha256
import csv, zipfile, json, sys
import numpy as np
H=3600;M=60
EST=timezone(timedelta(hours=-5))
ROOT=Path(sys.argv[1])
DIG={2020:'2ce7a9dc44ae0abb24d2142546e237fc34686d9f40b941ea9516a6217d9e8bee',
     2021:'604d3eab8975be93004cdb7161aaafb24dab320136b61c7f686ab9b059babc81'}
def load(yr):
    p=ROOT/f'USDJPY-M1-{yr}.zip'
    assert sha256(p.read_bytes()).hexdigest()==DIG[yr]
    book={}
    with zipfile.ZipFile(p) as z:
        names=[s for s in z.namelist() if s.endswith('.csv')]
        assert len(names)==1
        with z.open(names[0]) as r:
            for row in csv.reader(TextIOWrapper(r),delimiter=';'):
                s=row[0]
                local=datetime.fromisoformat(f'{s[:4]}-{s[4:6]}-{s[6:8]}T{s[9:11]}:{s[11:13]}:{s[13:]}')
                t=int(local.replace(tzinfo=EST).timestamp())
                if not year_start(yr)<=t<year_start(yr+1):continue
                c=float(row[4])
                assert len(row)==6 and t%M==0 and np.isfinite(c) and c>0
                assert t not in book or book[t]==c
                book[t]=c
    return book
def year_start(yr):
    return int(datetime(yr,1,1,tzinfo=timezone.utc).timestamp())
def word(book,t):
    opening=np.arange(t-121*M,t-M,M)
    assert len(opening)==120 and opening[-1]+M==t-M
    b=[book.get(x) for x in opening]
    if None in b:return -1
    return int(3*(1+np.sign(b[59]-b[0]))+1+np.sign(b[-1]-b[60]))
def read(path,sha):
    p=Path(path);assert sha256(p.read_bytes()).hexdigest()==sha
    with np.load(p) as f:return dict(f)
a=read(sys.argv[2],"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
b=read(sys.argv[3],"a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01")
for k in ('t','y','prior','cut'):np.testing.assert_equal(a[k],b[k])
t=a['t'];assert len(t)==43800 and (np.diff(t)>0).all() and (t%H==0).all() and t.max()<year_start(2022)
o=t-H;y=a['y'];u=a['cut']>a['prior'];v=b['min5']>a['prior']
x=np.full(len(o),-1);lag=x.copy()
toy={60*i:1.+i for i in range(120)}
assert word(toy,121*M)==8
toy.update({120*M:99999.,121*M:999999.})
assert word(toy,121*M)==8
toy[60*119]=0.1
assert word(toy,121*M)==6
for yr in (2020,2021):
    m=(o>=year_start(yr))&(o<year_start(yr+1))
    bk=load(yr)
    x[m]=[word(bk,i) for i in o[m]]
    lag[m]=[word(bk,i-H) for i in o[m]]
    del bk
eligible=(x>=0)&(lag>=0)&(u!=v)
train=(o>=year_start(2020))&(t<year_start(2021))
test=(o>=year_start(2021))&(o<year_start(2022))
keys=[v.astype(int),v.astype(int)*9+x,v.astype(int)*9+lag]
def route(Y):
    uhit=u==Y
    w=np.where(Y[train],.5/sum(Y[train]),.5/sum(~Y[train]))
    delta=(np.where(uhit,-1,1)[train])*w
    F=[];N=[]
    for k in keys:
        flip=np.zeros(len(Y),dtype=bool)
        n=[]
        for s in sorted(set(k[train&eligible])):
            z=(k==s)&eligible
            c=int((train&z).sum())
            if c>=24 and delta[z[train]].sum()>0:
                flip[z]=True;n.append(c)
        F.append(flip);N.append(n)
    return F,N
F,N=route(y)
np.testing.assert_array_equal(F,route(np.where(test,~y,y))[0])
Y=y[test];p0=u[test];hit=p0==Y;w=np.where(Y,.5/sum(Y),.5/sum(~Y))
g=np.unique((o[test]+3*86400)//604800,return_inverse=True)[1]
ix=np.random.default_rng(20261215).integers(g.max()+1,size=(4096,g.max()+1))
den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)[ix].sum(1)
r=dict(n=int(test.sum()),n_train=int(train.sum()),visible=int(((x>=0)&(lag>=0)&test).sum()), eligible=int((eligible&test).sum()), train_eligible=int((eligible&train).sum()),base=float(w@hit),oracle=float(w@(hit|eligible[test])))
for nm,f,n in zip(['sign','jpy','lag'],F,N):
    z=f[test];d=z*np.where(hit,-1,1)
    num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)[ix].sum(1)
    r[nm]=dict(score=float(w@(hit^z)),positive_cells=n,fix=int((z&~hit).sum()),harm=int((z&hit).sum()),
                pp95=(100*np.quantile((num/den).mean(1),[.025,.975])).tolist())
print(json.dumps(r,indent=2))
