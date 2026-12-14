from valid_oracle_manifest import REFS
from pathlib import Path
from collections import Counter
import numpy as np,hashlib,json,sys
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def run(h,reg):
    base,prefix,key,ref_sha=REFS[h]
    ref=Path(base)/'private_predictions.npz'
    assert sha(ref)==ref_sha
    with np.load(ref,allow_pickle=False) as z:
        t=z['t'];assert t.max()<1640995200 and np.all(np.diff(t)>0)
        Y=z['y'].astype(bool);prior=z['prior'];B=z[key]
    assert len(t)==(43800 if h=='H' else 1826)
    b=B>prior;n=len(t);w=.5/np.bincount(Y.astype(int),minlength=2)[Y.astype(int)]
    errors=b!=Y;bw=float(w[~errors].sum())
    votes=[b];ids=[];bad=Counter();seen={np.packbits(b).tobytes()}
    for row in reg['candidates']:
        j=row['id'];f=Path(f'{prefix}{j:02d}')/'a/private_predictions.npz'
        assert f.is_file() and f.stat().st_size==row['bytes'] and sha(f)==row['sha256']
        with np.load(f,allow_pickle=False) as z:
            tt=z['t']
            if not np.array_equal(tt,t):
                bad['timestamps']+=1;continue
            if (not np.array_equal(z['y'],Y)) or (not np.array_equal(z['prior'],prior)) or (not np.array_equal(z['base'],B)):
                bad['label_prior_or_base']+=1;continue
            q=z['cross'];valid=z['adjustable']
        if q.shape!=(n,) or not np.isfinite(q).all() or np.any((q<0)|(q>1)) or valid.shape!=(n,) or not np.isin(valid,[False,True]).all():
            bad['schema']+=1;continue
        v=q>prior
        if np.any((v!=b)&~valid.astype(bool)):
            bad['different_outside_mask']+=1;continue
        bits=np.packbits(v).tobytes();anti=np.packbits(~v).tobytes()
        if v.min()==v.max():bad['constant']+=1;continue
        if bits in seen:bad['duplicate_or_base']+=1;continue
        if anti in seen:bad['exact_complement']+=1;continue
        seen.add(bits);votes.append(v);ids.append(j)
    assert len(ids)>0
    V=np.asarray(votes).T
    C=V==Y[:,None]
    disagreement=(V[:,1:]!=b[:,None]).any(axis=1)
    repair=errors&disagreement
    assert np.array_equal(repair,errors&C[:,1:].any(axis=1))
    u=float(w[repair].sum())
    correct_count=C[:,1:].sum(axis=1)
    by_count=np.bincount(correct_count[repair])
    origin=(t-(3600 if h=='H' else 86400)).astype('datetime64[s]')
    year=origin.astype('datetime64[Y]').astype(int)+1970
    month=origin.astype('datetime64[M]')
    def best(gr):
        z=0.
        for k in np.unique(gr):
            m=gr==k;z+=float((w[m]@C[m]).max())
        return z
    rng=np.random.default_rng(20261214)
    hours=t//3600-1 if h=='H' else t//3600-24
    phase=hours%24 if h=='H' else (hours//24+3)%7
    strata=(year*24+phase)*2+b.astype(int)
    G=[]
    for k in np.unique(strata):
        src=strata==k
        E=w[src]*errors[src]
        A=disagreement[src]
        if A.any():G.append((E,A))
    perm=[sum(float(e@np.roll(a,rng.integers(len(a)))) for e,a in G) for _ in range(256)]
    width={}
    for m in sorted(set(min(q,len(ids)) for q in (1,4,16,64,len(ids)))):
        r=errors&C[:,1:m+1].any(axis=1)
        width[m]=dict(ba=bw+float(w[r].sum()),repairable=int(r.sum()))
    Ystats={}
    for yr in np.unique(year):
        m=year==yr;den=np.bincount(Y[m].astype(int),minlength=2)
        if not np.all(den):continue
        ww=.5/den[Y[m].astype(int)]
        Ystats[int(yr)]=dict(n=int(m.sum()),repairs=int((m&repair).sum()),
                            reference=float(ww@(~errors[m])),oracle=float(ww@(~errors[m]|repair[m])))
    necessary={}
    for k in (.5,.8,1.):
        correct=k*u;harm=correct-(.60-bw)
        necessary[str(k)]=dict(max_false_weight=None if harm<0 else harm,
                                precision_min=correct/(correct+harm) if harm>=0 else None)
    a=V[:,1:].sum(axis=1);major=np.where(2*a==len(ids),b,2*a>len(ids))
    return dict(n=n,files_frozen=len(reg['candidates']),admitted_ids=ids,rejected=bad,reference=bw,
                majority=float(w@(major==Y)),disagreement=int(disagreement.sum()),errors=int(errors.sum()),
                repairs=int(repair.sum()),repairs_unique=int(np.sum(repair&(correct_count==1))),
                joint_errors=int(np.sum(~C.any(axis=1))),repair_count_by_class=np.bincount(Y[repair].astype(int),minlength=2).tolist(),
                weighted_repair=u,oracle=bw+u,perfect_opposite_control=1.,
                best_single=best(np.zeros(n,dtype=int)),year_oracle=best(year),month_oracle=best(month),
                placebo_oracle_percentiles=(bw+np.quantile(perm,[.025,.5,.975])).tolist(),
                width=width,year=Ystats,necessary_for_60=necessary)
if __name__=='__main__':
    m=json.loads(Path(sys.argv[1]).read_text())
    print(json.dumps({h:run(h,m[h]) for h in ('H','D')},indent=2))
