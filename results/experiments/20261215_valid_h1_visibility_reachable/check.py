from pathlib import Path
import sys,hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="4f994a4a02960ee1d39e523dc258960690176b38e4635d112aa72277f51f9350"
s=src.read_text()
a=s.index('    assert "PRED[str(yr)]"')
s=s[:a]+'''    needle="w=q.copy();w[E]=tr.fit(u,q,y,T,E);P[name]=w"
    assert source.count(needle)==1
    source=source.replace(needle,needle+"""
            if name=='geometry':
                b=u[T]
                mu=b.mean(axis=0);sd=np.maximum(1., b.std(axis=0))
                u0=(b-mu)/sd;v0=(u[E]-mu)/sd
                coef=np.linalg.solve(u0.T@u0/len(u0)+.1*np.eye(u0.shape[1]),u0.T@(y[T]-q[T])/len(u0))
                d=.5*(v0@coef)
                np.testing.assert_array_equal(np.clip(q[E]+d,0,1),w[E])
                F0=np.zeros(len(t),bool)
                F0[E]=(np.clip(q[E]+np.abs(d),0,1)>p[E])!=(np.clip(q[E]-np.abs(d),0,1)>p[E])
                REACH[str(yr)]=F0[m]""")
'''+s[a:]
s=s.replace('"PRED":{}}','"PRED":{},"REACH":{}}')
a=s.index('    D=[np.array');b=s.index('assert set(out)',a)
s=s[:a]+'''    K0=Z['REACH'][yr]
    assert len(K0)==len(V) and not np.any(V&~K0)
    def null(mask):
        C0=[np.array([1.]),np.array([1.])]
        forced=0;cells=0
        for a in np.unique(cal):
            for side in (False,True):
                b=(cal==a)&(B==side)&mask;n=int(b.sum());k=int(sum(b&V));c=int(sum(b&N))
                if n:
                    lo=max(0,k+c-n);hi=min(k,c)
                    H=np.zeros(hi+1);H[lo:]=hypergeom.pmf(np.arange(lo,hi+1),n,c,k)
                    C0[int(not side)]=np.convolve(C0[int(not side)],H)
                    if k:
                        cells+=1;forced+=int(lo==hi)
        x=np.arange(len(C0[0]))[:,None];z=np.arange(len(C0[1]))[None,:]
        sums=x*nc[1]+z*nc[0]
        prob=C0[0][:,None]*C0[1][None,:]
        assert abs(prob.sum()-1)<1e-10
        threshold=int(sum(S&~y))*nc[1]+int(sum(S&y))*nc[0]
        return dict(p=float(np.clip(prob[sums>=threshold].sum(),0,1)),expected_pp=float((sums*prob).sum()*50/(nc[0]*nc[1])),
            expected_count=float(((x+z)*prob).sum()),cells_with_switches=cells,cells_forced=forced)
    out[yr]=dict(n=len(y),reachable=int(sum(K0)),novel_in_mask=int(sum(K0&N)),novel_out_mask=int(sum(~K0&N)),candidate_changes=int(sum(V)),
                 real_unique=int(sum(S)),real_pp=float(100*(weight@S)),global_null=null(np.ones(len(y),bool)),threshold_null=null(K0))
'''+s[b:]
exec(compile(s,str(src),'exec'))
