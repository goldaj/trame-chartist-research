import csv,hashlib,io,json,re,sys,zipfile
from pathlib import Path
import numpy as np
from decimal import Decimal
root=Path(sys.argv[1])
a,b=1577836800,1640995200
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
r=root/'exotic54/private_predictions.npz'
assert sha(r)=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
z=np.load(r); t=z['t']; assert (t<b).all() and (t%3600==0).all()
y=z['y'].astype(bool); p=z['cut']>z['prior']
O=t-3600
ix=(O>=a)&(O<b)
def read(d,s):
    out={}; files=[]; discard=0
    for f in sorted((root/d).glob(s+'-fundingRate-20[0-2][01]-??.zip')):
        assert re.fullmatch(r'.*-(2020|2021)-\d\d.zip',f.name)
        h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and sha(f)==h
        files.append([n,h])
        with zipfile.ZipFile(f) as q:
            rr=csv.DictReader(io.TextIOWrapper(q.open(q.namelist()[0])))
            for row in rr:
                m=int(row['calc_time']);grid=m//28800000*28800
                if not(m>=a*1000 and m<b*1000 and m-grid*1000<=60000 and int(row['funding_interval_hours'])==8):
                    discard+=1;continue
                assert grid not in out
                out[grid]=(m,Decimal(row['last_funding_rate']))
    assert len(files)==24,len(files)
    return out,dict(rows=len(out),discard=discard,files=files)
B,bm=read('funding_sources','BTCUSDT');E,em=read('ethfunding_sources','ETHUSDT')
f={int(x):j for j,x in enumerate(O) if ix[j]}
S=np.zeros(len(y),np.int8);L=S.copy()
def sign(x):return int(x>0)-int(x<0)
def vote(k):
    if not all(q in B and q in E for q in (k,k-28800)):return 0
    x=sign(B[k][1]-B[k-28800][1]);z=sign(E[k][1]-E[k-28800][1])
    return -x if x*z==-1 else 0
n=0
for k in sorted(B.keys()&E.keys()):
    if not (k-28800 in B and k-28800 in E):continue
    ev=(max(B[k][0],E[k][0])+3600000+3599999)//3600000*3600
    j=f.get(ev)
    if j is None:continue
    assert (O[j]*1000-max(B[k][0],E[k][0]))>=3600000
    n+=1;S[j]=vote(k);L[j]=vote(k-28800)
def ba(v,m):
    return sum(float(np.mean(v[m&(y==c)]==c)) for c in (False,True))/2
def arm(s,m):
    h=np.where(m,s>0,p); fix=(h==y)&(p!=y); harm=(h!=y)&(p==y)
    return dict(n=int(m.sum()),changed=int(np.sum(h!=p)),fix=int(fix.sum()),harm=int(harm.sum()),ba=ba(h,ix),ceiling=ba(np.where(fix,y,p),np.ones(len(y),bool)))
mask=(S!=0)&(L!=0)
print(json.dumps(dict(n=int(ix.sum()),events=n,base=ba(p,ix),global_cut=ba(p,np.ones(len(y),bool)),main=arm(S,S!=0),inverse=arm(-S,S!=0),same_current=arm(S,mask),same_stale=arm(L,mask),sources=[bm,em])))
