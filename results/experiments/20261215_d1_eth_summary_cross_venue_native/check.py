from pathlib import Path
import sys
import hashlib
import json
import numpy as np
src,B,E=map(Path,sys.argv[1:4])
pins=['060bc0935cb509f5f6ebc9e653583db5fa920c958eb4419fc10347209a6fe2a0',
      '804d03af291247826f76db51f898a87dc76fbe512a754abfa635541389415a41',
      'dd1c3577e0a5cdfd055603c4084ca2b5976ea56b7bfe12456a4a1b866d32a1ac']
assert [hashlib.sha256(z.read_bytes()).hexdigest() for z in (src,B,E)]==pins
sys.argv=[str(src),*sys.argv[4:]]
def native(f):
    m={}
    for row in json.loads(f.read_bytes()):
        o,c=int(row[0]),int(row[6])
        assert o%86400000==0 and 1577836800000<=o<1640995200000 and c==o+86400000-1
        t=(c+1)//1000
        if t<1640995200:
            z=float(row[4]);assert t not in m and np.isfinite(z) and z>0
            m[t]=float(np.log(z))
    return m
BBC=native(B);EEC=native(E)
assert set(BBC)==set(EEC) and len(BBC)==730
NAT={t:(p,EEC[t]) for t,p in BBC.items()}
s=src.read_text()
a=s.index('    bt,bx,bad=archive()');b=s.index('    ts=np.array',a)
s=s[:a]+"    Z=NAT\n"+s[b:]
s=s.replace('np.arange(-24,1)','np.arange(-25,1)')
a=s.index('    b,e,b1,e1=[feat(');b=s.index("\n'''+s[b:]",a)
s=s[:a]+'''    b,e,b1,e1=[feat(a[:,1:,i]) for i in range(4)]
    c,d,c1,d1=[feat(a[:,:-1,i]) for i in range(4)]
    proxy=feat(a[:,1:,3]-a[:,1:,2]+a[:,1:,0])
    lag_proxy=feat(a[:,:-1,3]-a[:,:-1,2]+a[:,:-1,0])
    F=dict(btc_bit=b,bit_marginal=np.c_[b,e],btc_bin=b1,bin_marginal=np.c_[b1,e1],proxy=np.c_[b,proxy],
           lag_btc_bit=c,lag_bit=np.c_[c,d],lag_btc_bin=c1,lag_bin=np.c_[c1,d1],lag_proxy=np.c_[c,lag_proxy])
'''+s[b:]
s=s.replace("ci_bit=ci(h,H['bit_marginal'])","ci_bit=ci(h,H['bit_marginal']),ci_lag_bit_btc=ci(h,H['lag_btc_bit']),ci_lag_bin_btc=ci(h,H['lag_btc_bin'])")
exec(compile(s,str(src),'exec'))
