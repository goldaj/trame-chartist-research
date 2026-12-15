import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='d5ce8479e3ca05ed73392bc5691ba59343f6d0abd6b8dbfc1b0df4285f754aa4'
args_local=sys.argv.copy()
exec(compile(raw.decode().split('\ndef audit(',1)[0],str(src),'exec'))
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    G=read(args_local[8],'defa283c4f879cf92ccc015de757e00397722739556727e2d417c7bb86a7b6e9',args_local[:1]+[args_local[6]]+args_local[1:4],False)
for k in ('t','o','y','p','base'):np.testing.assert_equal(V[k],G[k])
O={}
for yr in (2020,2021):
    m=V['years']==yr;p=V['p'][m];y=V['y'][m]
    dec=lambda z:z[m]>p
    w=np.where(y,.5/sum(y),.5/sum(~y));assert np.isclose(w.sum(),1)
    Q=np.array([dec(v) for v in V['arms'].values()]+[dec(z['arms'][k]) for z,k in [(F,'fifo'),(F,'lifo'),(A,'activity'),(A,'hybrid')]])
    Q=np.unique(Q,axis=0)
    old=(Q==y).any(0);assert np.all(old|(dec(V['base'])!=y))
    H={k:dec(z)==y for k,z in G['arms'].items()}
    ctrl=old|H['returns']|H['central'];u=H['sign']&~ctrl;v=H['exact']&~ctrl
    O[yr]=dict(n=len(y),n_menu=len(Q),old_oracle=float(w@old),after_controls=float(w@ctrl),full_oracle=float(w@(ctrl|u|v)),
        sign_unique=int(sum(u&~v)),exact_unique=int(sum(v&~u)),both=int(sum(u&v)),
        sign_delta_pp=float(100*w@u),exact_delta_pp=float(100*w@v),ba={k:float(w@r) for k,r in H.items()})
print(json.dumps(O,indent=2))
