from valid_oracle_manifest import REFS
from pathlib import Path
from collections import Counter
import numpy as np,hashlib,json,sys
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def load_pool(h,reg):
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
    return t,Y,V,ids
