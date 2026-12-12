import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from twin_input import daily,cohort,DAY,END,H,encode,read,fit,predict,live_one
from research.trame_parallel.valid_midnight_marker import check_midnight
def guarded(when,cut,t,x,v,r,m):
    t,x,v,r=map(np.asarray,(t,x,v,r))
    if (t.shape!=(21,) or x.shape!=(21,24) or v.shape!=x.shape or r.shape!=t.shape
        or when%DAY or cut<when or t.dtype.kind not in 'iu' or r.dtype.kind not in 'iu'):
        raise ValueError('shape or timestamps')
    if not np.array_equal(t,when-DAY*np.arange(20,-1,-1)):
        raise ValueError('wrong origin or gap')
    if np.any((r<t)|(r>cut)):raise ValueError('no causal receipt')
    if not (np.isfinite(x).all() and (x>0).all() and np.isfinite(v).all() and (v>=0).all()):
        raise ValueError('invalid bar')
    return live_one(t,x,v,m)
def tests(m):
    o=1577836800;t=o-DAY*np.arange(20,-1,-1);q=o+60;r=t+30
    x=np.ones((21,24));v=x.copy()
    valid=[o,q,t,x,v,r,m]
    assert np.isfinite(guarded(*valid))
    duplicate=t.copy();duplicate[-2]=duplicate[-3]
    late=r.copy();late[-1]=q+1
    early=r.copy();early[-1]=o-1
    xp=x.copy();xp[-1,-1]=np.nan
    vn=v.copy();vn[-1,-1]=-1
    bad=[(2,t-DAY),(2,t+DAY),(2,duplicate),(5,late),(5,early),(3,xp),(4,vn),(3,x[1:])]
    for k,obj in bad:
        a=valid.copy();a[k]=obj
        try:guarded(*a)
        except ValueError:pass
        else:raise AssertionError(k)
    return len(bad)
if __name__=='__main__':
    check_midnight(1577836800)
    end,a=read('H1',Path('input'),H);n=np.searchsorted(end,END)
    end,a=end[:n],a[:n]
    pin=sha256(end.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(end-H,a[:,3]);tv,v=daily(end-H,a[:,4])
    np.testing.assert_array_equal(t,tv)
    i=cohort(t);target=t[i+1];y=p[i+1,-1]>p[i,-1]
    full=encode(t,p,i,v)['additive']
    n=0;rows={};failed=0
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),'s').astype(int));e=int(np.datetime64(str(yr+1),'s').astype(int))
        tr=target<s-20*DAY;va=(s<=target)&(target<e)
        m=fit(full[tr],y[tr]);batch=predict(full[va],m)
        if yr==2017:failed=tests(m)
        tmp=[]
        for j in i[va]:
            sl=slice(j-20,j+1);o=t[j]
            tmp.append(guarded(o,o+60,t[sl],p[sl],v[sl],t[sl]+30,m))
        np.testing.assert_allclose(tmp,batch,rtol=0,atol=1e-12)
        np.testing.assert_array_equal(np.array(tmp)>m['prior'],batch>m['prior'])
        rows[yr]=dict(n=len(tmp),max_abs_error=float(abs(batch-np.array(tmp)).max()))
        n+=len(tmp)
    assert n==1826 and failed==8 and target.max()<END
    print(json.dumps(dict(n=n,invalid_rejected=failed,per_fold=rows,sha256=pin),sort_keys=True))
