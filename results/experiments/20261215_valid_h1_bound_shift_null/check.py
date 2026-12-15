import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='e691167b87ff9a943ad283c7b3a8e40efe78352e21368321cd5cd05437193998'
exec(compile(raw.decode().split('\nO={}',1)[0],str(src),'exec'))
O={}
for yr in (2020,2021):
    m=V['years']==yr;p=V['p'][m];y=V['y'][m]
    dec=lambda z:z[m]>p
    B=dec(V['base']);D=dec(G['arms']['exact'])!=B
    w=np.where(y,.5/sum(y),.5/sum(~y));assert np.isclose(w.sum(),1)
    Q=np.array([dec(v) for v in V['arms'].values()]+[dec(z['arms'][k]) for z,k in [(F,'fifo'),(F,'lifo'),(A,'activity'),(A,'hybrid')]])
    old=(Q==y).any(0);assert np.all(old|(B!=y))
    H={k:dec(z)==y for k,z in G['arms'].items()}
    ctrl=old|H['returns']|H['central'];a=w*(~ctrl)
    assert np.all(B[~ctrl]!=y[~ctrl])
    cal=V['o'][m].astype("datetime64[s]").astype("datetime64[M]")
    cells=[np.flatnonzero((cal==q)&(B==b)) for q in np.unique(cal) for b in (False,True)]
    cells=[i for i in cells if len(i)]
    assert sum(map(len,cells))==len(D)
    rng=np.random.default_rng(20261215)
    null=[];ns=[]
    for i in range(128):
        cand=D.copy()
        for ix in cells:
            if len(ix)>1:
                cand[ix]=np.roll(D[ix],rng.integers(1,len(ix)))
                assert np.sum(D[ix])==np.sum(cand[ix])
        null.append(float(a@cand))
        ns.append(int(sum(cand&~ctrl)))
    actual=float(a@D)
    O[yr]=dict(n=len(y),actual_flip=int(sum(D)),actual_unique=int(sum(D&~ctrl)),actual_gain_pp=100*actual,
        title_score_causal=float(w@H['exact']),oracle_without=float(w@ctrl),oracle_with=float(w@ctrl+actual),naive_control_pp=(100*np.quantile(null,[0,.025,.5,.975,1])).tolist(),
        controls_ge_observed=int(sum(v>=actual-1e-14 for v in null)),control_counts=[min(ns),float(np.median(ns)),max(ns)])
print(json.dumps(O,indent=2))
