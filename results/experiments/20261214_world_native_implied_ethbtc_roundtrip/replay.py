import sys,json,hashlib,zipfile,io,csv
from pathlib import Path
import numpy as np
pins={}
def read(roots,slug,expected,extra=None):
 out={};files=sorted(f for root in roots for f in Path(root).glob(f'{slug}-1h-202[01]-??.zip'))
 if extra:files.append(Path(extra))
 assert len(files)==expected
 for f in files:
  h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hashlib.sha256(f.read_bytes()).hexdigest()==h and n not in pins
  pins[n]=h
  with zipfile.ZipFile(f) as z:
   for row in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
    if row[0]=='open_time':continue
    k,cl=int(row[0]),int(row[6]); assert 1577836800000<=k<1640995200000 and cl<1640995200000 and k%3600000==0
    if cl-k!=3599999:continue
    assert k//1000 not in out
    out[k//1000]=np.log([float(row[1]),float(row[4])])
 return out
btc=read(sys.argv[2:3],'BTCUSDT',24);eth=read(sys.argv[3:5],'ETHUSDT',24,sys.argv[6]);peg=read(sys.argv[5:6],'ETHBTC',24)


out={}
for y,start,end in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
 t=[t for t in sorted(btc.keys()&eth.keys()&peg.keys()) if start<=t<end]
 eq=np.array([eth[k]-btc[k] for k in t])*10000
 native=np.array([peg[k] for k in t])*10000
 residue=native-eq;d=np.diff(residue,axis=1).ravel()
 a=np.diff(native,axis=1).ravel();b=np.diff(eq,axis=1).ravel()
 a[np.abs(a)<1e-10]=0;b[np.abs(b)<1e-10]=0
 assert np.max(np.abs((a-b)-d))<1e-9
 tails=[.5,.9,.95,.99]
 r=dict(n=len(t),residual=np.quantile(abs(d),tails).tolist(),opening=np.quantile(abs(residue[:,0]),tails).tolist(),closing=np.quantile(abs(residue[:,1]),tails).tolist())
 for eps in [0,1,5]:
  P=np.where(abs(a)>eps,np.sign(a),0);Q=np.where(abs(b)>eps,np.sign(b),0)
  neg=P*Q<0;one=(P==0)^(Q==0)
  r[str(eps)]=dict(opposite=int(neg.sum()),only_one_neutral=int(one.sum()),both_neutral=int(((P==0)&(Q==0)).sum()),strict_same=int((P*Q>0).sum()))
 out[y]=r
print(json.dumps(dict(metrics=out,pins=pins)))
