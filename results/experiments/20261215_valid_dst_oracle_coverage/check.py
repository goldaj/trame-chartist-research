import sys,hashlib,io,contextlib
from pathlib import Path
import numpy as np,json
args=sys.argv.copy()
def read(path,h,args0):
    raw=Path(path).read_bytes();assert hashlib.sha256(raw).hexdigest()==h
    sys.argv=args0.copy();z={}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(raw.decode(),path,'exec'),z)
    return z
F=read(args[1],'1418ba3e9264d2cbfe3e116bb0cf331dd2fe8f48e223ca4246c9d9cf38fbae86',[args[0],args[3],args[4],args[5]])
G=read(args[2],'0e55797e787e3167fa021ec6e79ffad879f99d529c8f39d51b636d8c9e3d0ab5',[args[0],args[1],args[3],args[4],args[6]])
O={}
for clock,Z in [('H1',F),('D1',G)]:
    O[clock]={}
    cut='CUT' if clock=='H1' else 'TWIN'
    for yr in (2020,2021):
        m=Z['years']==yr;y=Z['y'][m];p=Z['p'][m]
        w=np.where(y,.5/sum(y),.5/sum(~y));assert np.isclose(w.sum(),1)
        a={k:z[m]>p for k,z in Z['arms'].items()}
        srcN=Z['X'][m,16]>0;srcP=Z['X'][m,17]>0
        D={k:a[k]!=a['UTC'] for k in ('NY','Paris')}
        assert not np.any(D['NY']&~srcN) and not np.any(D['Paris']&~srcP)
        hit={k:v==y for k,v in a.items()}
        old=hit[cut]|hit['UTC']
        u=hit['NY']&~old;v=hit['Paris']&~old
        z={'NYonly':srcN&~srcP,'Parisonly':srcP&~srcN,'both':srcN&srcP,'neither':~(srcP|srcN)}
        O[clock][yr]=dict(n=len(y),baseline=float(w@hit[cut]),old_oracle=float(w@old),oracle_all=float(w@(old|u|v)),
            NY_only=int(sum(u&~v)),Paris_only=int(sum(v&~u)),both=int(sum(u&v)),
            by_input={k:[int(sum(j)),int(sum(j&D['NY'])),int(sum(j&D['Paris']))] for k,j in z.items()})
print(json.dumps(O,indent=2))
