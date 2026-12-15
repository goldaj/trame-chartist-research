import contextlib,hashlib,io,json,sys
from pathlib import Path
import numpy as np
argv=sys.argv[:]
def replay(path,args):
    b=Path(path).read_bytes()
    sys.argv=[argv[0],*args]; z={}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(b.decode(),path,'exec'),z)
    return z,hashlib.sha256(b).hexdigest()
L,h=replay(argv[1],argv[3:]);F,k=replay(argv[2],[argv[1],*argv[3:]])
for a in ('o','t','y','p','years'):
    np.testing.assert_array_equal(L[a],F[a])
np.testing.assert_array_equal(L['arms']['CUT'],F['arms']['CUT'])
out={'script_sha256':[h,k],'train_sizes':[int(L['tr'].sum()),int(F['tr'].sum())],'support_changes':int(sum(L['ok']!=F['ok'])),'years':{}}
for yr in (2020,2021):
    m=L['years']==yr;y=L['y'][m];p=L['p'][m]
    np.testing.assert_array_equal(L['ok'][m],F['ok'][m])
    assert L['ok'][m].all()
    w=np.where(y,.5/sum(y),.5/sum(~y));assert np.isclose(w.sum(),1)
    A,B=[{k:(v[m]>p)==y for k,v in S['arms'].items()} for S in (L,F)]
    core=A['CUT'].copy()
    for Z in (A,B):
        for j in ('ohlc','halves','matched'):core|=Z[j]
    l=A['dates']&~core; f=B['dates']&~core
    defs={'lag_excl':l&~f,'fresh_excl':f&~l,'both':l&f}
    out['years'][yr]=dict(n=len(y),control=float(w@core),union=float(w@(core|l|f)),
       additions={n:[int(q.sum()),100*float(w@q)] for n,q in defs.items()},
       fresh_switch=int(sum(A['dates']!=B['dates'])),
       fresh_repairs=int(sum(~A['dates']&B['dates'])),
       fresh_harms=int(sum(A['dates']&~B['dates'])),
       fresh_gain_pp=float(100*(w@B['dates']-w@A['dates'])))
print(json.dumps(out,indent=2))
