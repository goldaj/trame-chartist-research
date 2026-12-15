from pathlib import Path
import sys
import hashlib
src,gvz,vix,gld=map(Path,sys.argv[1:])
pins=['c9e104079cb0510a66f94f5f5da0c525135f02dc4524d68b17709dbd31bf1f03',
      '30595baa57a05471f7e7597eb44c92ffa5084fe965fd9eddcf2c267bfe3a0559',
      '89240e92f156d99b81dae156c1affd4b7842467dc7db1bfc96378255250f7679',
      '54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32']
assert [hashlib.sha256(u.read_bytes()).hexdigest() for u in (src,gvz,vix,gld)]==pins
s=src.read_text()
a=s.index('def graph');b=s.index('    f=Path("exotic54')
s=s[:a]+'''def tokens(o,A):
    import csv
    D=dict(json.loads(gld.read_bytes()))
    def load(f):
        with f.open() as h:return {z['date']:float(z['close']) for z in csv.DictReader(h)}
    G,V=load(gvz),load(vix)
    assert max(set(D)|set(G)|set(V))<'2022-01-01'
    S=sorted(D);prices=np.log([D[j] for j in S]);ret=np.diff(prices)
    start={u:j for j,u in enumerate(S)}
    C=sorted(k for k in set(G)&set(V)&set(D) if start[k]>=20)
    days=np.array(C,dtype='datetime64[D]').astype(int)
    a=np.log([G[d] for d in C]);b=np.log([V[d] for d in C])
    r=np.log([max(1e-6,np.std(ret[start[d]-20:start[d]])*100*np.sqrt(252)) for d in C])
    u=a-r;v=b-r
    def locate(day,cutoff):
        jj=np.searchsorted(days[:cutoff],day-2,side='right')-1
        return jj if jj>=2 and day-days[jj-1]<=7 else -1
    ds=o//86400;U,inv=np.unique(ds,return_inverse=True)
    j=np.array([locate(k,len(days)) for k in U]);has=j>=2
    for i in np.flatnonzero(has)[::23]:
        k=int(np.searchsorted(days,U[i]-2,side='right'))
        assert locate(U[i],k)==j[i] and days[j[i]]<=U[i]-2
        assert days[j[i]-1]<=U[i]-2
    jj=np.maximum(j[inv],2)
    sgn=np.sign(np.log(A[:,-1]/A[:,0]));C0=np.c_[ds-days[jj],np.log(A[:,-1]/A[:,0])]
    def block(z,h=0):
        k=jj-h
        return np.c_[z[k],z[k]-z[k-1]]
    X=dict(common=C0,level=np.c_[C0,block(a)],gvz_gap=np.c_[C0,block(u)],
           vix_gap=np.c_[C0,block(v)],delayed=np.c_[C0,block(u,1)],
           gvz_interact=np.c_[C0,block(u),block(u)*sgn[:,None]],
           vix_interact=np.c_[C0,block(v),block(v)*sgn[:,None]])
    return X,has[inv],days[jj]

def main():
'''+s[b:]
s=s.replace('F=grams(np.log(A))','F,has,ed=tokens(o,A);ok&=has')
s=s.replace("ci_reflection=ci(h,M['reflection'])","ci_vix=ci(h,M['vix_gap']),ci_vix_interact=ci(h,M['vix_interact'])")
s=s.replace("changed_graph=int(sum(np.any(F['geometry'][E,5:]!=F['reflection'][E,5:],1)))","distinct_source_days=int(len(np.unique(ed[E])))")
s=s.replace('dict(pins=PINS,results=R)','dict(pins=PINS+tuple(pins),results=R)')
exec(compile(s,str(src),'exec'))
