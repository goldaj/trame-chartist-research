import sys,json,hashlib
from pathlib import Path
import numpy as np
args=sys.argv[:]
def read(path,cmd):
    src=Path(path).read_text()
    if 'tmp-d1-prefix-bound' in path:
        old="t=head[head.index('TH=np.quantile'):]"
        assert old in src
        src=src.replace(old,"t=head[head.index('TH=np.quantile'):head.index('O=dict')]")
    else:
        src=src[:src.index('O=dict')]
    z={};sys.argv=cmd
    exec(compile(src,path,'exec'),z)
    return z
P=read(args[1],[args[0],args[3],args[4],args[5],args[6]])
D=read(args[2],[args[0],args[1],args[4]])
R={}
for h,Z,k,N in [('H1',P,10,12),('D1',D,22,24)]:
    O={}
    for year in (2020,2021):
        p=Z['blocks'](year);X=np.c_[np.zeros(len(p)),np.cumsum(p,axis=1)]
        hi=X.argmax(1);lo=X.argmin(1);A=X[:,:k+1];a=A.argmax(1);b=A.argmin(1)
        x=X[:,k];high=A.max(1);low=A.min(1)
        real=np.sign(b-a);target=np.sign(lo-hi)
        rows=[]
        for t in Z['TH']:
            up=x+(N-k)*t;dn=x-(N-k)*t
            cert=((real>0)&(up<=high))|((real<0)&(dn>=low))
            fail=(abs(p[:,k:])>t).any(1)
            err=cert&(real!=target)
            assert not np.any(err&~fail)
            pair=(up<high)&(dn>low)
            rows.append(dict(bound=float(t),certified=int(sum(cert)),errors=int(sum(err)),suffix_breach=int(sum(fail)),cert_breach=int(sum(cert&fail)),pair=int(sum(pair))))
        O[year]=dict(n=len(p),naive_wrong=int(sum(real!=target)),stats=rows)
    R[h]=O
print(json.dumps(R,indent=2))
