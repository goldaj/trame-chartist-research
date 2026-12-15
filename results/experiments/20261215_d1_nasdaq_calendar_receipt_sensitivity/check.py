from pathlib import Path
import sys
import hashlib,json
src=Path(sys.argv.pop(1));clock=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="321cef2454259d7947c1d3de943965db6978d1f71486647900fc4a50dfeda460"
raw=clock.read_bytes()
assert hashlib.sha1(("blob "+str(len(raw))+chr(0)).encode()+raw).hexdigest()=="219ab3c8128f2ddeaead5418611d7d829d4c8ff3"
G0=json.loads(raw)
assert len(G0["different"])==15
cor={d["dateUTC"]:d["plannedAge"] for d in G0["different"]}
s=src.read_text()
needle="exec(compile(s,str(src),'exec'))"
assert s.count(needle)==1
s=s.replace(needle,"""needle='    F=dict(btc=f,age=q0,weekday=np.c_[f,np.eye(7)[weekday(anchor),1:]],fixed=np.c_[q0,f[:,:2]*a0[:,None]],rolled=np.c_[q0,f[:,:2]*a3[:,None]])'
assert s.count(needle)==1
s=s.replace(needle,needle+'''
    D0=anchor.astype('datetime64[s]').astype('datetime64[D]').astype(str)
    true=np.array([cor.get(d,a0[k]) for k,d in enumerate(D0)])
    G1=np.c_[f,true]
    P1=dict(age=np.c_[f,true],fixed=np.c_[G1,f[:,:2]*true[:,None]])
''')
needle='            w=q.copy();w[ev]=tr.fit(z,q,y,train,ev);P[name]=w'
assert s.count(needle)==1
s=s.replace(needle,needle+'''
            if name in P1 and yr==2021:
                f1=f.copy();f1[ev]=P1[name][ev]
                assert np.all(f1[train]==f[train])
                zz=(f1-ft.mean(0))/np.maximum(ft.std(0),1e-12)
                w2=q.copy();w2[ev]=tr.fit(zz,q,y,train,ev)
                np.testing.assert_array_equal(w2[true==a0],w[true==a0])
                P[name+'_actual']=w2
''')
needle='        scr={}'
assert s.count(needle)==1
s=s.replace(needle,'''        audit={}
        if yr==2021:
            affected=(true!=a0)[m];assert sum(affected)==15
            def ba(x):return float((x[yy].mean()+x[~yy].mean())/2)
            for k in ('age','fixed'):
                h=(P[k][m]>p[m])==yy;jj=(P[k+'_actual'][m]>p[m])==yy
                audit[k]=dict(different=int(sum(h!=jj)),repairs=int(sum(jj&~h)),harms=int(sum(~jj&h)),ci_nominal=ci(jj,h),
                    matching=int(sum(P[k][m]==P[k+'_actual'][m])),potential=ba(h|affected),nominal=ba(h))
        scr={}''')
s=s.replace('scores=scr)','scores=scr,audit=audit)')
exec(compile(s,str(src),'exec'))""")
exec(compile(s,str(src),'exec'))

