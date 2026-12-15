from pathlib import Path
import sys,hashlib,csv,json
from datetime import date
from collections import Counter
import numpy as np
pins=['db7121bad2f88373dc5299c278eda9e1410c3f06202ce9d7e8a609cae0c0fc72',
      'd160c985f3bdbffb3a74acef306378c5ac8335768584d0e7763480bb08e97e4f']
files=list(map(Path,sys.argv[1:]))
assert [hashlib.sha256(z.read_bytes()).hexdigest() for z in files]==pins
def take(f,key):
    R={};C={name:Counter() for name in ('FREQ','TIME_FORMAT','OBS_STATUS','OBS_CONF','COLLECTION')}
    with f.open(newline="") as stream:
        for x in csv.DictReader(stream):
            d=date.fromisoformat(x['TIME_PERIOD'])
            assert x['KEY']==key and date(2016,1,1)<=d<date(2022,1,1) and d not in R
            y=float(x['OBS_VALUE'])
            assert np.isfinite(y) and 0<=y<=1
            R[d]=y
            for name in C:C[name][x[name]]+=1
    s=sorted(R)
    info=dict(n=len(R),first=str(s[0]),last=str(s[-1]),
        weekday=Counter(d.strftime('%A') for d in s),
        intervals=Counter((b-a).days for a,b in zip(s,s[1:])),metadata=C)
    return R,info
old,A=take(files[0],'CISS.D.U2.Z0Z.4F.EC.SS_CI.IDX')
new,B=take(files[1],'CISS.D.U2.Z0Z.4F.EC.SS_CIN.IDX')
C=sorted(set(old)&set(new));a=np.array([old[d] for d in C]);b=np.array([new[d] for d in C])
print(json.dumps(dict(pins=pins,old=A,new=B,overlap=len(C),levels_equal_to_4=int(sum(np.round(a,4)==np.round(b,4))),
    same_changes=int(sum(np.sign(np.diff(a))==np.sign(np.diff(b)))),
    changes=len(C)-1,median_abs_level_delta=float(np.median(abs(a-b))),rank_corr=float(np.corrcoef(np.argsort(np.argsort(a)),np.argsort(np.argsort(b)))[0,1])),indent=2))
