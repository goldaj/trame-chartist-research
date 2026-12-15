from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="b5322d23724fcac9a2133b78f6a9886d5d1c799104fe87a4a07eee8d285e9670"
s=src.read_text()
needle="exec(compile(s,str(src),'exec'))"
assert s.count(needle)==1
s=s.replace(needle,"""needle='        scr={}'
assert s.count(needle)==1
s=s.replace(needle,'''        keys=['TWIN','uniform','large','small']
        value=np.stack([P[k][m] for k in keys],axis=1);decision=value>p[m,None]
        correctness=decision==yy[:,None]
        dates=t[m];assert np.all(np.diff(dates)==tr.DAY)
        def select(lag):
            choice=np.zeros(len(dates),int);valid=np.zeros(len(dates),bool)
            for i0 in range(30+lag,len(dates)):
                J0=np.arange(i0-lag-30,i0-lag)
                assert np.all(dates[J0]<=dates[i0]-tr.DAY)
                Y0=yy[J0]
                if not Y0.any() or Y0.all():continue
                N0=sum(Y0);N1=len(Y0)-N0
                C0=correctness[J0]
                choice[i0]=np.argmax(C0[Y0].sum(0)*N1+C0[~Y0].sum(0)*N0)
                valid[i0]=True
            for i0 in range(0,len(dates),17): assert not valid[i0] or i0>=30+lag
            g=q.copy();g[m]=value[np.arange(len(dates)),choice]
            return g,np.bincount(choice,minlength=4).tolist(),int(sum(valid))
        P['causal'],select0,n0=select(0);P['late'],select1,n1=select(30)
        fixed=correctness[:,:2].any(1);oracle=correctness.any(1)
        def ba(a):return float((a[yy].mean()+a[~yy].mean())/2)
        audit=dict(causal_activations=n0,late_activations=n1,chosen=select0,delayed=select1,
                   oracle_base=ba(fixed),oracle_full=ba(oracle),unique_large=int(sum(~fixed&correctness[:,2]&~correctness[:,3])),
                   unique_small=int(sum(~fixed&correctness[:,3]&~correctness[:,2])),shared=int(sum(~fixed&correctness[:,2]&correctness[:,3])))
        scr={}''')
s=s.replace("scores=scr)","scores=scr,audit=audit)")
s=s.replace("ci_uniform=ci(h,H['uniform'])","ci_uniform=ci(h,H['uniform']),ci_late=ci(h,H['late'])")
exec(compile(s,str(src),'exec'))""")
exec(compile(s,str(src),'exec'))
