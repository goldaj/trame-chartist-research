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

assert np.all(t<1640995200)
allowed=(S!=ref).any(0)
m=t.astype('datetime64[s]').astype('datetime64[M]')
Y=m.astype('datetime64[Y]').astype(int)+1970
def run(mask):
    rr=ref[mask];yy=y[mask]; mm=m[mask]; a=allowed[mask]
    N=len(rr); w=np.where(yy,50/yy.sum(),50/(~yy).sum())
    base=float(w@(rr==yy))
    delta=np.where(rr==yy,-w,w)
    def single():
        z=np.flatnonzero(a)
        return [[i] for i in z[np.argsort(-delta[z],kind='stable')] if delta[i]>0]
    def pairs(groups):
        out=[]
        for g in np.unique(groups):
            group=groups==g
            left=np.flatnonzero(group&a&rr); right=np.flatnonzero(group&a&~rr)
            left=left[np.argsort(-delta[left],kind='stable')]
            right=right[np.argsort(-delta[right],kind='stable')]
            out.extend((i,j) for i,j in zip(left,right) if delta[i]+delta[j]>0)
        return sorted(out,key=lambda z:-float(delta[list(z)].sum()))
    plans=[("free",single(),1),("same_period",pairs(np.zeros(N,int)),2),("same_month",pairs(mm),2)]
    out={}
    for pct in (.02,.05,.10,1):
        cap=int(np.floor(pct*N))
        p={}
        for name,plan,size in plans:
            z=np.asarray([i for subset in plan[:cap//size] for i in subset],int)
            pr=rr.copy(); pr[z]=~pr[z]
            assert len(z)<=cap and len(np.unique(z))==len(z) and np.all(a[z])
            if size==2:assert pr.sum()==rr.sum()
            if name=="same_month":
                for g in np.unique(mm):assert pr[mm==g].sum()==rr[mm==g].sum()
            sc=float(w@(pr==yy))
            assert abs(sc-float(base+delta[z].sum()))<1e-10
            p[name]=dict(score=sc,n_changes=len(z),up_net=int(pr.sum()-rr.sum()))
        vals=[p[key]['score'] for key,_,_ in plans]
        assert vals[0]+1e-10>=vals[1] and vals[1]+1e-10>=vals[2]
        out[str(pct)]=p
    return dict(n=N,base=base,can_flip=int(sum(a)),potential_fixes=int(sum(a&(rr!=yy))),budget=out)
out={str(n):run(i) for n,i in [('union',np.ones(len(t),bool))]+[(str(k),Y==k) for k in (2020,2021)]}
print(json.dumps(out,indent=2))
