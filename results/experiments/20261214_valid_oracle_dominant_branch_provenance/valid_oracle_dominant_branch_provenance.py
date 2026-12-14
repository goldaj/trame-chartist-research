from valid_frozen_oracle_reader import load_pool
import numpy as np,json,sys
from pathlib import Path
KEY={'H':(765,720),'D':(681,635)}
def run(h,R,native=False):
    t,y,V,ids=load_pool(h,R)
    ts=(t-(3600 if h=='H' else 86400)).astype('datetime64[s]')
    sel=[ids.index(z)+1 for z in KEY[h]]
    a,b=V[:,sel].T;ref=V[:,0]
    changes=[]
    if native:
        prefix='exotic' if h=='H' else 'daily'
        outv=[]
        for j,k,old in zip(KEY[h],('prior_relay','priors_frozen'),(a,b)):
            with np.load(Path(prefix+str(j))/'a/private_predictions.npz',allow_pickle=False) as Z:
                assert np.array_equal(Z['t'],t)
                th=Z[k];q=Z['cross'];valid=Z['adjustable'].astype(bool)
                assert np.isfinite(th).all() and th.shape==t.shape
                z=np.where(valid,q>th,ref)
                changes.append(int((old!=z).sum()))
                outv.append(z)
        a,b=outv
    regimes={'early':(ts>=np.datetime64('2017-01-01'))&(ts<np.datetime64('2019-01-01')),
             'late':ts>=np.datetime64('2019-01-01')}
    out={}
    rng=np.random.default_rng(20261214)
    for name,m in regimes.items():
        A=a[m];B=b[m];Y=y[m];Q=ref[m];ok=Q==Y;n=len(Y);G=ts[m].astype('datetime64[Y]').astype(int)
        W=.5/np.bincount(Y.astype(int),minlength=2)[Y.astype(int)]
        X=A==Y;Z=B==Y;opposed=A!=B;available=float(W[opposed].sum())
        def ba(c):return float(W@c)
        r=(~ok)&(X|Z)
        strata=G*4+Y.astype(int)*2+Q.astype(int)
        groups=[np.flatnonzero(strata==s) for s in np.unique(strata)]
        control=[]
        for _ in range(256):
            F=B.copy()
            for g in groups:F[g]=rng.permutation(B[g])
            assert all(B[g].sum()==F[g].sum() for g in groups)
            control.append(ba(ok|X|(F==Y)))
        out[name]=dict(n=n,ref=ba(ok),branch_a=ba(X),branch_b=ba(Z),
                       rate_up_a=float(A.mean()),rate_up_b=float(B.mean()),
                       same_when_both_correct=int((X&Z).sum()),joint_errors_alone=int((~(X|Z)).sum()),
                       repairs_a=int((~ok&X).sum()),harms_a=int((ok&~X).sum()),
                       repairs_b=int((~ok&Z).sum()),harms_b=int((ok&~Z).sum()),
                       union_repairs=int(r.sum()),mutual_opposition=int(opposed.sum()),
                       menu_oracle=ba(ok|X|Z),stratified_placebo_q=np.quantile(control,[.025,.5,.975]).tolist(),
                       weighted_mask=available,precision_needed_on_disagreements=(.6-ba(ok&~opposed))/available,
                       oracle_switch_only_on_disagreements=ba(ok|opposed))
    full=.5/np.bincount(y.astype(int),minlength=2)[y.astype(int)]
    return dict(ids=KEY[h],threshold_changed_votes=changes,
                full_ba=[float(full@(a==y)),float(full@(b==y))],periods=out)
if __name__=='__main__':
    r=json.loads(Path(sys.argv[1]).read_text())
    print(json.dumps({h:{name:run(h,r[h],flag) for name,flag in [('common',False),('native',True)]} for h in ('H','D')},indent=2))
