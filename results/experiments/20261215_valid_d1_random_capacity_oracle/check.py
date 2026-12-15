import sys,hashlib,io,contextlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='eaac360715382dc18366546179cac9216178c14815fa420b056bf493f09f2e3c'
args=sys.argv.copy()
exec(compile(raw.decode().split('\nO={}',1)[0],str(src),'exec'))
with contextlib.redirect_stdout(io.StringIO()):
    M=load(args[8],'52adad5665ec795a82bd81b02313c2c89c8a8f292b839b818e7b56f0ea59ae04',[args[0],args[9],args[10],args[3],args[1],args[2]],lambda s:s)
for k in ('t','o','y','p','base'):np.testing.assert_equal(M[k],V[k])
O={}
for yr,ref in [(2020,.8056236216613579),(2021,.7500604083605169)]:
    m=V['years']==yr;p=V['p'][m];y=V['y'][m]
    w=np.where(y,.5/sum(y),.5/sum(~y));assert np.isclose(w.sum(),1)
    K=np.unique(np.stack([v[m]>p for v in V['arms'].values()]+[F['arms'][k][m]>p for k in ('returns','prefix','confirmation')]),axis=0)
    old=(K==y).any(0);assert np.isclose(w@old,ref)
    A={k:(v[m]>p)==y for k,v in M['arms'].items()}
    ctrl=old|A['clock_0']|A['activity_0']; h0=ctrl|A['clock_16']|A['clock_128']
    z={k:v&~ctrl for k,v in A.items() if not k.endswith('_0') and k!='TWIN'}
    x=z['activity_16']&~h0;q=z['activity_128']&~h0
    O[yr]=dict(n=int(sum(m)),weights_qualified=int(sum(m&M['ok'])),old_oracle=float(w@old),
        baseline_oracle=float(w@ctrl),clock_oracle=float(w@h0),oracle_all=float(w@(h0|x|q)),
        changes_vs_lin={k:int(sum(v^A[k.rsplit('_',1)[0]+'_0'])) for k,v in A.items() if k in z},
        unique_vs_linear={k:int(sum(v)) for k,v in z.items()},
        unique_activity_beyond_clock=[int(sum(x&~q)),int(sum(q&~x)),int(sum(x&q))],
        ba={k:float(w@v) for k,v in A.items()})
print(json.dumps(O,indent=2))
