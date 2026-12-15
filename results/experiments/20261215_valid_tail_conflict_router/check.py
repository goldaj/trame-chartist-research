from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="25e4bac5965d46f7bdc37d2143c2a84d7dc58f3bbe04de0ab00ca9d7d41dd8f5"
s=src.read_text()
needle="exec(compile(s,str(src),'exec'))"
assert s.count(needle)==1
s=s.replace(needle,"""needle='        R[str(yr)]=dict(n=int(m.sum()),train=int(T.sum()),active=int(E.sum()),'
where=s.index(needle)
s=s[:where]+'''        conflict=ok[m]&(F['signed'][m,-2]*F['signed'][m,-1]<0)
        side=q[m]>p[m];other=P['signed'][m]>p[m];D=side!=other
        delta=M['signed'].astype(int)-B.astype(int)
        assert np.all((delta!=0)==D)
        weight=np.where(z,.5/z.sum(),.5/(~z).sum())
        def ba(a):return float(weight@a)
        def entry(mask):
            a=B.copy();a[mask]=M['signed'][mask]
            w=q[m].copy();w[mask]=P['signed'][m][mask]
            V=mask&D
            return dict(n=int(sum(mask)),changed=int(sum(V)),repairs=int(sum(V&~B)),harms=int(sum(V&B)),
                        ba=ba(a),brier=float(np.square(w-z).mean()),delta_pp=100*float(weight@(V*delta)),ci_cut=ci(a,B))
        K=conflict&D
        cal=o[m].astype('datetime64[s]').astype('datetime64[M]')
        G=np.random.default_rng(20261215);null=np.zeros(4096)
        for k in np.unique(cal):
            for b0 in (0,1):
                I=np.flatnonzero(D&(cal==k)&(side==b0));n0=int(sum(K[I]))
                v=100*(weight*delta)[I]
                if n0==0:continue
                if n0==len(I):null+=v.sum();continue
                for j in range(len(null)):null[j]+=v[G.choice(len(I),n0,replace=False)].sum()
        here=entry(conflict)
        R[str(yr)]=dict(n=int(m.sum()),cut_ba=ba(B),cut_brier=float(np.square(q[m]-z).mean()),conflict=here,
          complement=entry(~conflict),all_expert=entry(np.ones(len(z),bool)),oracle=entry(D&~B),
          null_risk_pp=np.quantile(null,[.025,.5,.975]).tolist(),null_at_least=int(sum(null>=here['delta_pp']-1e-12)))
''' + s[s.index('    print(json.dumps',where):]
exec(compile(s,str(src),'exec'))""")
exec(compile(s,str(src),'exec'))
