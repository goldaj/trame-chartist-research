import sys
import hashlib
from pathlib import Path
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="c257e53c0baa828b448dad8f9ecadc0ec8c326f94627a5f703abe274c956bffd"
s=src.read_text()
needle="exec(compile(s,str(src),'exec'))"
assert s.count(needle)==1
s=s.replace(needle,"""needle='        R[str(yr)]=dict(n=int(m.sum()),train=int(T.sum()),active=int(E.sum()),'
where=s.index(needle)
s=s[:where]+'''        C=M['CUT'];base=C|M['common']|M['absolute']
        S=M['signed'];K=M['both'];allm=base|S|K
        def ba(a):return float((a[z].mean()+a[~z].mean())/2)
        def months(a):
            k=(o[m].astype('datetime64[s]').astype('datetime64[M]')).astype(str)
            return {v:int(sum(a&(k==v))) for v in np.unique(k)}
        metrics=dict(cut=ba(C),base=ba(base),plus_signed=ba(base|S),plus_combined=ba(base|K),all=ba(allm),
             errors_cut=int(sum(~C)),remaining_base=int(sum(~base)),remaining_all=int(sum(~allm)),covered_share=float(sum(~C&allm)/sum(~C)),
             gain_signed=int(sum(S&~base)),gain_combined=int(sum(K&~base)),shared=int(sum(S&K&~base)),
             signed_unique=int(sum(S&~(base|K))),signed_unique_month=months(S&~(base|K)))
        R[str(yr)]=metrics
''' + s[s.index('    print(json.dumps',where):]
exec(compile(s,str(src),'exec'))""")
exec(compile(s,str(src),'exec'))
