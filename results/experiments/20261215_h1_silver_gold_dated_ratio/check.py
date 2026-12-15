from pathlib import Path
import runpy,sys,hashlib
src,slv,archive,cal=map(Path,sys.argv[1:5])
pins=['c9e104079cb0510a66f94f5f5da0c525135f02dc4524d68b17709dbd31bf1f03',
      '185047508ff8b65eb17ef926ffe28bd3d05bc742f1857fc6a4245f722ca49548',
      'b1de4fd7d2b33847157352dac79442b964ef58fdf401436b0dc0da4de564bcc8',
      '54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32']
assert [hashlib.sha256(z.read_bytes()).hexdigest() for z in (src,slv,archive,cal)]==pins
read_silver=runpy.run_path(str(slv))['read']
s=src.read_text()
a=s.index('def graph');b=s.index('    f=Path("exotic54')
s=s[:a]+'''def tokens(o,A):
    S=read_silver(archive);G=dict(json.loads(cal.read_bytes()))
    C=sorted(set(S)&set(G))
    days=np.array(C,dtype='datetime64[D]').astype(int)
    a=np.log([float(S[d][0]) for d in C]);b=np.log([float(G[d]) for d in C])
    def locate(day,cutoff):
        jj=np.searchsorted(days[:cutoff],day-2,side='right')-1
        return jj if jj>=21 and day-days[jj-1]<=7 and np.all(np.diff(days[jj-21:jj+1])<=5) else -1
    ds=o//86400;U,inv=np.unique(ds,return_inverse=True)
    j=np.array([locate(k,len(days)) for k in U]);has=j>=21
    for i in np.flatnonzero(has)[::23]:
        k=int(np.searchsorted(days,U[i]-2,side='right'))
        assert locate(U[i],k)==j[i] and days[j[i]]<=U[i]-2
        assert days[j[i]-1]<=U[i]-2
    jj=np.maximum(j[inv],21)
    C0=np.c_[ds-days[jj],np.log(A[:,-1]/A[:,0])]
    def block(z,h=0):
        k=jj-h
        return z[k,None]-z[k[:,None]-np.array([1,5,20])]
    X=dict(common=C0,silver=np.c_[C0,block(a)],gold=np.c_[C0,block(b)],
           add=np.c_[C0,block(a),block(b)],relative=np.c_[C0,block(a-b)],delayed=np.c_[C0,block(a-b,1)])
    return X,has[inv],days[jj]

def main():
'''+s[b:]
s=s.replace('F=grams(np.log(A))','F,has,ed=tokens(o,A);ok&=has')
s=s.replace("ci_reflection=ci(h,M['reflection'])","ci_gold=ci(h,M['gold']),ci_add=ci(h,M['add'])")
s=s.replace("changed_graph=int(sum(np.any(F['geometry'][E,5:]!=F['reflection'][E,5:],1)))","distinct_source_days=int(len(np.unique(ed[E])))")
s=s.replace('dict(pins=PINS,results=R)','dict(pins=PINS+tuple(pins),results=R)')
exec(compile(s,str(src),'exec'))
