from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def file(i,h):
    s=Path(sys.argv[i]).read_bytes()
    assert sha1(f'blob {len(s)}\0'.encode()+s).hexdigest()==h
    return s.decode()
k=file(1,'d36379e4cc53c570f6e37dbd7f8d5658278af0d3')
b=file(2,'10c6180e85ec6d893f128f902da9568d4825835b')
e=file(3,'db398c6201313831583e1eb98004c5a69d975803')
A={}
hook='    print(json.dumps(out,indent=2))'
assert k.count(hook)==1
exec(k.replace(hook,"    DATA.update(t=t[mon],y=y[mon],votes={k:p[mon]>pr[mon] for k,(_,p) in HITS.items()})"),{'__name__':'__main__','DATA':A})
B={'__name__':'__lib__'}
exec(b,B)
c,f=B['read']('H1',Path('input'),3600)
use=c<B['END'];c,f=c[use],f[use]
assert sha256(c.astype('<i8').tobytes()+f.astype('<f8').tobytes()).hexdigest()==B['PIN']
orig=B['load_all']
def own(*args):
    t,h,y,q,p,test,ok,train,F,amp,ao=orig(*args)
    return t,h,y,q,p,test,ok,train&(t>=1546300800),F,amp,ao
B['load_all']=own
P={}
g={'__name__':'__lib__','DATA':P}
assert e.count('        R[name]=')==1
exec(e.replace('        R[name]=',"        DATA[name]=(t[test],y[test],q[test]>p[test],S['decaying'][0][test,2:].sum(1)>.5)\n"+'        R[name]='),g)
g['selftest']()
g['evaluate'](B,'H1',c,f)
t=A['t'];y=A['y'];ref=A['votes']['CUT']
for a,b,c,_ in P.values():
    np.testing.assert_array_equal(t,a);np.testing.assert_array_equal(y,b);np.testing.assert_array_equal(ref,c)
V=np.array(list(A['votes'].values()));Z=np.array([v[3] for v in P.values()])
S=np.vstack((V,Z));assert len(S)==7 and len(y)==17520
assert len({r.tobytes() for r in S})==7
assert all(r.any() and (~r).any() for r in S)
assert not any(np.all(a!=b) for i,a in enumerate(S) for b in S[i+1:])

from itertools import combinations
assert np.all(t<1640995200)
names=list(A['votes'])+list(P)
assert len(names)==len(S) and names.count('CUT')==1
anchor=names.index('CUT')
np.testing.assert_array_equal(S[anchor],ref)
candidate=sorted(n for n in names if n!='CUT')
year=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
good=S==y
def metric(mask,hit):
    Y=y[mask]; H=hit[mask]
    return float(50*(H[Y].mean()+H[~Y].mean()))
def evaluate(train,test):
    a=year==train;b=year==test
    old=metric(b,good[anchor]); full=metric(b,good.any(0))
    total=int(sum(b&~good[anchor]&good.any(0)))
    out={'n':int(sum(b)), 'CUT':old,'full':full,'total_repairs':total,'sizes':{}}
    prev=-np.inf
    for size in (1,2,3):
        menu=[]
        for c in combinations(candidate,size):
            ix=[anchor]+[names.index(n) for n in c];hit=good[ix].any(0)
            menu.append((c,metric(a,hit),metric(b,hit),int(sum(b&~good[anchor]&hit))))
        best=sorted(menu,key=lambda r:(-round(r[1],11),r[0]))[0]
        dest=sorted(menu,key=lambda r:(-round(r[2],11),r[0]))[0]
        assert dest[2]+1e-10>=prev and old<=best[2]<=full+1e-10
        prev=dest[2]
        out['sizes'][size]=dict(selected=best[0],source_score=best[1],transfer=best[2],
                               repair_count=best[3],repair_share=best[3]/total,
                               destination_best=dest[0],ceiling_same_size=dest[2],
                               median=float(np.median([r[2] for r in menu])),menus=len(menu))
    return out
print(json.dumps({'forward':evaluate(2020,2021),'reverse_descriptive':evaluate(2021,2020)},indent=2))
