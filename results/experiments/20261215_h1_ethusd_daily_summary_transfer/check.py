from pathlib import Path
import sys
import hashlib
from research.token_grammar.wickchoir import bars
src,d1,folder=map(Path,sys.argv[1:4])
pins=['c9e104079cb0510a66f94f5f5da0c525135f02dc4524d68b17709dbd31bf1f03',
      '56d9d3b1737215f7c10b601754f1ee50fe23aca6e2d235bf551b93083a6f0751']
assert [hashlib.sha256(z.read_bytes()).hexdigest() for z in (src,d1)]==pins
t0=d1.read_text();i=t0.index('EPINS=');j=t0.index('k=h1.read_text()',i)
s=src.read_text()
a=s.index('def graph');b=s.index('    f=Path("exotic54')
s=s[:a]+t0[i:j]+'''
def feats(x):
    r=np.diff(x,axis=1)
    return np.c_[r[:,-1],r.sum(1),np.abs(r).sum(1)]
def main():
'''+s[b:]
a=s.index('    o=t-H;A,ok=');b=s.index('    R={}',a)
s=s[:a]+'''    dt,dx=bars(s,x,tr.DAY,H)
    Bd=dict(zip(dt,dx[:,3]));Ed=loadeth()
    cl=np.array(sorted(set(Bd)&set(Ed)));V=np.log([[Bd[d],Ed[d]] for d in cl])
    o=t-H;last=(o-H)//tr.DAY*tr.DAY
    assert np.all(last<=o-H)
    mid=o%tr.DAY==0
    assert np.all(last[mid]==o[mid]-tr.DAY) and np.all(last[o%tr.DAY==H]==o[o%tr.DAY==H]-H)
    want=last[:,None]+tr.DAY*np.arange(-25,1)
    j=np.minimum(np.searchsorted(cl,want),len(cl)-1);ok=(cl[j]==want).all(1);A=V[j]
    for k in np.flatnonzero(ok)[::729]:
        end=np.searchsorted(cl,o[k]-H,side='right')
        assert np.all(j[k]<end)
        np.testing.assert_equal(A[k],V[:end][j[k]])
    B=feats(A[:,1:,0]);E=feats(A[:,1:,1]);Z=feats(A[:,:-1,1])
    F=dict(btc=B,eth=E,marginal=np.c_[B,E],lag=np.c_[B,Z])
'''+s[b:]
s=s.replace("different_common=int(sum(h!=M['common'])),","different_btc=int(sum(h!=M['btc'])),")
s=s.replace("ci_reflection=ci(h,M['reflection']),ci_common=ci(h,M['common'])","ci_lag=ci(h,M['lag']),ci_btc=ci(h,M['btc'])")
s=s.replace("changed_graph=int(sum(np.any(F['geometry'][E,5:]!=F['reflection'][E,5:],1)))","source_closes=int(len(np.unique(last[E])))")
s=s.replace("dict(pins=PINS,results=R)","dict(pins=PINS+tuple(pins),eth=EPINS,results=R)")
exec(compile(s,str(src),'exec'))
