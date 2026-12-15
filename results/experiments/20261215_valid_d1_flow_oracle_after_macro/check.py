import sys,hashlib,io,contextlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='e44a8193a9d76259b7db75077e3b8b8228a3c50d6c2a4d0c251055e8d0684df8'
args=sys.argv.copy()
exec(compile(raw.decode().split('\nO={}',1)[0],str(src),'exec'))
with contextlib.redirect_stdout(io.StringIO()):
    G=load(args[12],'0d4dc7daac2b381b4db190d4dac7b9a6a6f5ae66882c8b2e570b73964c3829e6',[args[0],args[13],args[14],args[3],args[1],args[2]],lambda s:s)
for k in ('t','o','y','p','base'):np.testing.assert_equal(G[k],V[k])
O={}
for yr,ref in [(2020,.8495773094829702),(2021,.7915911562160203)]:
    m=V['years']==yr;p=V['p'][m];y=V['y'][m]
    w=np.where(y,.5/sum(y),.5/sum(~y));assert np.isclose(w.sum(),1)
    Q=np.array([z[m]>p for z in V['arms'].values()]+[F['arms'][k][m]>p for k in ('returns','prefix','confirmation')]+[z[m]>p for z in M['A'].values()])
    Q=np.unique(Q,axis=0);old=(Q==y).any(0);assert np.isclose(w@old,ref)
    R={k:(z[m]>p)==y for k,z in G['arms'].items()}
    ctrl=old|R['sums']|R['lag']|R['matched']
    u=R['actual']&~ctrl
    O[yr]=dict(n=len(y),n_menu=len(Q),old_oracle=float(w@old),after_controls=float(w@ctrl),full_oracle=float(w@(ctrl|u)),
        actual_extra=int(sum(u)),actual_classes=[int(sum(u&~y)),int(sum(u&y))],actual_gain_pp=float(100*w@u),
        novel_after_old={k:int(sum(v&~old)) for k,v in R.items()}, ba={k:float(w@r) for k,r in R.items()})
print(json.dumps(O,indent=2))
