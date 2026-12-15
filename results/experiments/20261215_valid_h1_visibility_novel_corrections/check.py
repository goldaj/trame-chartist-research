from pathlib import Path
import contextlib,io,sys,hashlib,runpy,json
import numpy as np
from scipy.stats import hypergeom
gld,nav,archive,cal,graph=map(Path,sys.argv[1:])
pins=['14345764a975bac60436e55c2e76d8ce8c0ceb27004bc9502020ec80a222b9b5',
      'c9e104079cb0510a66f94f5f5da0c525135f02dc4524d68b17709dbd31bf1f03']
assert [hashlib.sha256(z.read_bytes()).hexdigest() for z in (gld,graph)]==pins
old=sys.argv[:]
try:
    sys.argv=list(map(str,(gld,nav,archive,cal)))
    with contextlib.redirect_stdout(io.StringIO()): G=runpy.run_path(str(gld))
    source=graph.read_text()
    source=source.replace("out={}", "PRED[str(yr)]=(t[m],y[m],p[m],q[m],{k:v[m].copy() for k,v in P.items()})\n        out={}")
    assert "PRED[str(yr)]" in source
    Z={"__name__":"__main__","PRED":{}}
    with contextlib.redirect_stdout(io.StringIO()):exec(compile(source,str(graph),'exec'),Z)
finally:sys.argv=old
out={}
for yr,(t,y,p,q,P) in Z['PRED'].items():
    m=np.isin(G['t'],t)
    assert int(m.sum())==len(t)
    for k,x in zip(('t','y','p','q'),(t,y,p,q)):np.testing.assert_equal(G[k][m],x)
    B=q>p;K=B==y
    P['GLD']=G['P']['premium'][m]
    menu=['GLD','common','reflection']
    F={k:(P[k]>p)!=B for k in [*menu,'geometry']}
    C=np.any([F[k] for k in menu],axis=0)&~K
    N=~K&~C;V=F['geometry'];S=N&V
    cal=(t-3600)//604800
    nc=[int(sum(~y)),int(sum(y))]
    weight=np.where(y,.5/nc[1],.5/nc[0])
    D=[np.array([1.]),np.array([1.])]
    for a in np.unique(cal):
        for side in (False,True):
            b=(cal==a)&(B==side);n=int(b.sum());k=int(sum(b&V));c=int(sum(b&N))
            if n:
                lo=max(0,k+c-n);hi=min(k,c)
                H=np.zeros(hi+1);H[lo:]=hypergeom.pmf(np.arange(lo,hi+1),n,c,k)
                D[int(not side)]=np.convolve(D[int(not side)],H)
    sums=np.arange(len(D[0]))[:,None]*nc[1]+np.arange(len(D[1]))[None,:]*nc[0]
    prob=D[0][:,None]*D[1][None,:]
    unique=[int(sum(S&~y)),int(sum(S&y))]
    exact_prob=float(np.clip(prob[sums>=unique[0]*nc[1]+unique[1]*nc[0]].sum(),0,1))
    out[yr]=dict(n=len(y),cut=float(weight@K),oracle_menu=float(weight@(K|C)),
       oracle_plus=float(weight@(K|C|S)),unique=unique,harm=int(sum(V&K)),
       shared_repairs=int(sum(V&C)),candidate_switches=int(V.sum()),novel_weeks=int(len(np.unique(cal[S]))),weeks=int(len(np.unique(cal))),matched_p=exact_prob,
       expected_add_pp=float((sums*prob).sum()*50/(nc[0]*nc[1])),
       individual_menu_repairs={k:int(sum(F[k]&~K)) for k in menu})
assert set(out)=={'2020','2021'}
print(json.dumps(dict(code_pins=pins,data=out),indent=2))
