from pathlib import Path
import sys,struct,zlib,hashlib,json,decimal,datetime as dt
from collections import Counter
hdr=Path(sys.argv[1]).read_text().lower()
assert '206' in hdr and 'content-range: bytes 647791260-649191259/2097152000' in hdr
p=Path(sys.argv[2]); data=p.read_bytes()
assert len(data)==1400000 and data[:4]==b'PK\x03\x04'
ver,flags,method=struct.unpack_from('<HHH',data,4);n,e=struct.unpack_from('<HH',data,26)
assert not (flags&1) and method==8 and data[30:30+n]==b'ETHXBT_60.csv'
start=30+n+e; dec=zlib.decompressobj(-15);buf=b'';out=bytearray();counts=Counter();prev=None;first=None;gaps=Counter();cut=False;pos=start
for i in range(start,len(data),4096):
 chunk=dec.decompress(data[i:i+4096]);pos=i+min(4096,len(data)-i)
 parts=(buf+chunk).split(b'\n');buf=parts.pop()
 for line in parts:
  if not line:continue
  t=int(line.split(b',',1)[0])
  if t>=1640995200:cut=True;break
  assert t%3600==0 and (prev is None or t>prev)
  if first is None:first=t
  s=line.split(b',');assert len(s)==7
  a,h,l,b,v=[decimal.Decimal(q.decode()) for q in s[1:6]]
  assert 0<l<=min(a,b)<=max(a,b)<=h and v>0 and int(s[6])>0
  y=dt.datetime.fromtimestamp(t,dt.timezone.utc).year
  counts[y]+=1
  if prev is not None and t-prev>3600:gaps[y]+=(t-prev)//3600-1
  prev=t;out+=line+b'\n'
 if cut:break
assert out
Path(sys.argv[3]).write_bytes(out)
from math import log
def values(p,hash0):
 x=Path(p).read_bytes();assert hashlib.sha256(x).hexdigest()==hash0
 return ret(x)
def ret(x):
 out={}
 for q in x.splitlines():
  a=q.split(b',');k=int(a[0]);assert k<1640995200 and k%3600==0
  out[k]=10000*log(float(a[4])/float(a[1]))
 return out
A=values(sys.argv[4],"ab55abf2dda752d2f94943d5ed4aa1c329cf87247e53770176f80d5bf932b734")
B=values(sys.argv[5],"ecf2d49b2de59bf6fa53685f0501abda12d216f5821fc848b6519958e8628ee2")
C=ret(out);by_year={}
for k in sorted(A.keys()&B.keys()&C.keys()):
 y=dt.datetime.fromtimestamp(k,dt.timezone.utc).year;r=by_year.setdefault(y,[0,0,0]);r[0]+=1
 a,b=C[k],A[k]-B[k]
 if abs(a)>1e-10 and abs(b)>1e-10 and a*b<0:r[1]+=1
 if abs(a)>1 and abs(b)>1 and a*b<0:r[2]+=1
print(json.dumps(dict(common_by_year=by_year,member='ETHXBT_60.csv',first=int(first),last=int(prev),complete_to_boundary=cut,parsed_bytes_end=pos,years=dict(counts),absent_by_following_year=dict(gaps),safe_prefix_sha256=hashlib.sha256(out).hexdigest())))


