from pathlib import Path
import sys,hashlib,json
import numpy as np
p=Path(sys.argv[1]);pin="4a01093a41267656ae22c7558d4813ac5e9dca253eec63b7463f0e9f2b5aa124"
assert hashlib.sha256(p.read_bytes()).hexdigest()==pin
s=p.read_text();ns={};before=sys.argv
try:
    sys.argv=[sys.argv[0],sys.argv[2]]
    exec(compile(s[:s.index(';L={}')],str(p),'exec'),ns)
finally:sys.argv=before
use=ns["dates"]>=np.datetime64("2012-06-11");v=ns["M"][use];dates=ns["dates"][use]
assert len(dates)==1842
d=(v[:,:,1]-v[:,:,0]).astype(int);n=(v[:,:,0]+v[:,:,1]).astype(int)
np.testing.assert_equal(d[:,1:].sum(1),d[:,0]);np.testing.assert_equal(n[:,1:].sum(1),n[:,0])
x=d[:,1:]/n[:,1:]
true=np.sign(d[:,0])
def sgn(f):return np.where(abs(f)<1e-14,0,np.sign(f))
def sign(v):return (v>0).astype(int)-(v<0).astype(int)
np.testing.assert_equal(sgn((x*n[:,1:]).sum(1)),true)
z=dict(equal_vote=sign(sign(d[:,1:]).sum(1)),equal_magnitude=sgn(x.mean(1)),
       weighted=sgn((x*n[:,1:]).sum(1)),placebo=sgn((x*np.roll(n[:,1:],1,axis=1)).sum(1)))
u=np.arange(len(n));i=np.argmax(n[:,1:],axis=1)
without=sign(d[:,0]-d[u,i+1]);D={}
for h,k in [('all',np.ones(len(n),bool)),('2012_16',dates<np.datetime64('2017')),('2017_19',dates>=np.datetime64('2017'))]:
   D[h]=dict(n=int(sum(k)),leader_volume_removed_diff=int(sum(k&(without!=true))),
      strict_all_classes_same=int(sum(k&((d[:,1:]>0).all(1)|(d[:,1:]<0).all(1)))),
      encodings={q:dict(correct=int(sum(k&(a==true))),wrong_signed=int(sum(k&(a*true<0))),unknown=int(sum(k&(a==0))))
           for q,a in z.items()})
print(json.dumps(dict(pin=pin,scores=D),indent=2))
