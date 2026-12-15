from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def frozen(path,pin):
 b=Path(path).read_bytes()
 assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==pin
 d={'__name__':'__replay__'};exec(b,d);return d
B=frozen(sys.argv[1],'10c6180e85ec6d893f128f902da9568d4825835b')
G=frozen(sys.argv[2],'110c9be31e8d926e60a12bc201129a522cb7b775')
c,d=B['read']('H1',Path('input'),3600)
assert np.all(c<=1640995200)
use=c<1640995200;c,d=c[use],d[use]
assert sha256(c.astype('<i8').tobytes()+d.astype('<f8').tobytes()).hexdigest()==B['PIN']
valid=set(c[(d[:,4]>0)&(c>=1609459200)])
a={};H=G['H'];ms=G['ms'];stamp=G['stamp']
for sym,path in zip(G['SYMBOLS'][:4],sys.argv[3:]):
 a[sym],f=G['feed'](sym,path);assert not f['missing_files'] and not f['duplicates'] and not f['off_grid']
assert len(a)==4
grid=range(ms('2021-01-01'), ms('2022-01-01'),H)
gaps=[t for t in grid if all(t not in D for D in a.values())];assert len(gaps)==13
groups=[]
for t in gaps:
 if not groups or t-H!=groups[-1][-1]:groups.append([])
 groups[-1].append(t)
out=[]
for g in groups:
 nxt=min(t for t in grid if t>g[-1] and all(D.get(t)==(H-1,True) for D in a.values()))
 out.append(dict(first_open=stamp(g[0]),end_exclusive=stamp(g[-1]+H),n=len(g),first_next_complete_open=stamp(nxt),
                 bitstamp_active_in_gap=sum((t+H)//1000 in valid for t in g)))
print(json.dumps(dict(gaps=out,n=sum(len(g) for g in groups)),indent=2))
