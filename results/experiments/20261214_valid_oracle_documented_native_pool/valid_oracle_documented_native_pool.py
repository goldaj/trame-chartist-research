from valid_oracle_manifest import REFS
from pathlib import Path
import numpy as np,json,hashlib,sys
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def run(h,R,M):
    base,prefix,key,ref_sha=REFS[h]
    f=Path(base)/'private_predictions.npz';assert sha(f)==ref_sha
    with np.load(f) as D:
        t=D['t'];assert t.max()<1640995200 and np.all(np.diff(t)>0)
        y=D['y'].astype(bool);p=D['prior'];B=D[key]
    b=B>p;w=.5/np.bincount(y.astype(int),minlength=2)[y.astype(int)]
    N=[];C=[];ids=[];changes={}
    for row in R['candidates']:
        j=row['id'];spec=M.get(str(j))
        if not spec:continue
        f=Path(f'{prefix}{j:02d}')/'a/private_predictions.npz'
        assert sha(f)==row['sha256']
        with np.load(f) as D:
            assert np.array_equal(D['t'],t)
            assert np.array_equal(D['prior'],p) and np.array_equal(D['y'],y) and np.array_equal(D['base'],B)
            q=D['cross'];adj=D['adjustable'].astype(bool);T=D[spec['key']]
        assert q.shape==adj.shape==T.shape==b.shape and np.isfinite(q).all() and np.isfinite(T).all()
        c=np.where(adj,q>p,b);n=np.where(adj,q>T,b)
        N.append(n);C.append(c);ids.append(j)
        changes[j]=dict(n=int((c!=n).sum()),native_ba=float(w@(n==y)),uniform_ba=float(w@(c==y)))
    assert len(ids)==len(M)
    yr=(t-(3600 if h=='H' else 86400)).astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
    out=dict(registered=ids,changes=changes,ref=float(w@(b==y)))
    for label,A in [('common',C),('native',N)]:
        V=[];kept=[];known={np.packbits(b).tobytes()}
        for k,v in zip(ids,A):
            a,c=np.packbits(v).tobytes(),np.packbits(~v).tobytes()
            if a in known or c in known or v.min()==v.max():continue
            V.append(v);kept.append(k);known.add(a)
        v=np.asarray(V);yes=v.sum(axis=0)
        maj=np.where(yes*2==len(V),b,yes*2>len(V))
        G=(b==y)|np.any(v==y,axis=0)
        a=dict(n=len(V),kept=kept,oracle=float(w@G),majority=float(w@(maj==y)),
               fixes=int((G&(b!=y)).sum()),common_errors=int((~G).sum()),by_year={})
        for q in np.unique(yr):
            m=(yr==q);Y=y[m];z=np.bincount(Y.astype(int),minlength=2)
            if np.all(z):
                W=.5/z[Y.astype(int)]
                a['by_year'][int(q)]=dict(n=int(m.sum()),oracle=float(W@G[m]),ref=float(W@(b[m]==Y)))
        out[label]=a
    return out
if __name__=='__main__':
    R=json.loads(Path(sys.argv[1]).read_text());M=json.loads(Path(sys.argv[2]).read_text())
    print(json.dumps({h:run(h,R[h],M[h]) for h in ('H','D')},indent=2))
