from july_input import addition
from source_input import assets,vec,read,FIRST,END,H,rank
from duration_input import packets,SPLIT
from daily_input import bootstrap
from twin_input import DAY,daily,live_one
from fallback_input import stats
from point_input import pinned,TWIN,expit,logit
from research.trame_parallel.valid_midnight_marker import check_midnight
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from hashlib import sha256
from pathlib import Path
import numpy as np
import sys,json

def block(rows,pooled):
    a=set();b=set()
    for i,(x,y,z) in enumerate(rows,1):
        if x is not None:a.add(x)
        b.update(j for j in (y,z) if j is not None)
        if rank(a|b) if pooled else rank(a) and rank(b):return i
    return 9
def panel(origin,momentum,rows,stress):
    h=int.from_bytes(sha256(f'partial-rank-v1:{origin}'.encode()).digest()[:8],'big')
    masked=stress and h%5==0
    q=3+(h//5)%16
    if masked:rows=[(x,None,None) if q<=j<q+3 else (x,y,z) for j,(x,y,z) in enumerate(rows)]
    coverage=sum(y is None or z is None for x,y,z in rows)/24
    f=[[momentum,coverage]+[block(rows[s:s+8],t)/9 for s in (0,8,16)] for t in (False,True)]
    f.append([momentum,coverage,0,0,0])
    return f,masked
if __name__=="__main__":
    assert block([((1,0),None,None),((0,1),None,None)],False)==9
    assert block([((1,0),None,None),((0,1),None,None)],True)==2
    fixture=[((1,0),(1,0),None),((0,1),None,(0,1))]
    assert block(fixture,False)==block(fixture+[(None,None,None)]*6,False)==2
    check_midnight(1577836800)
    ref=pinned(sys.argv[1],TWIN);ref={k:np.asarray(v) if k in ('mean','norm','weights') else v for k,v in ref.items()}
    new=addition(sys.argv[2]);grid,P,pin=packets()
    E,_=assets(Path(sys.argv[3]),'ETHUSDT');assert not (E.keys()&new.keys());E.update(new)
    P=[(b,vec(E.get(t),E.get(t-H)),g) if t in new or t-H in new else (b,e,g) for t,(b,e,g) in zip(grid,P)]
    U=dict(zip(grid,[((None),)*3]+P[:-1]))
    end,a=read('H1',Path('input'),H);k=np.searchsorted(end,END)
    t,z=daily(end[:k]-H,a[:k,3]);tv,v=daily(end[:k]-H,a[:k,4])
    np.testing.assert_array_equal(t,tv)
    eligible=np.array([o for o in grid if o%DAY==0 and o>=FIRST+DAY and o+DAY<END])
    i=np.searchsorted(t,eligible)
    np.testing.assert_array_equal(t[i],eligible);np.testing.assert_array_equal(t[i+1],eligible+DAY)
    np.testing.assert_array_equal(t[i-1],eligible-DAY)
    y=z[i+1,-1]>z[i,-1]
    sel=eligible>=SPLIT;tr=eligible+DAY<SPLIT
    i0=i[sel]
    base=np.array([live_one(t[j-20:j+1],z[j-20:j+1],v[j-20:j+1],ref) for j in i0])
    prior=np.full(len(base),ref['prior'])
    assert len(base)==183 and abs(stats(y[sel],base,base,prior)['TWIN']-.548086124401914)<1e-12
    data={};mask={}
    for mode in ('actual','stress'):
        f=[];d=[]
        for o,j in zip(eligible,i):
            rows=[U[o-q*H] for q in range(23,-1,-1)]
            ff,dd=panel(o,np.log(z[j,-1]/z[j-1,-1]),rows,mode=='stress')
            f.append(ff);d.append(dd)
        data[mode]=np.array(f);mask[mode]=np.array(d)
    models=[]
    for f in data['stress'][tr].transpose(1,0,2):
        sc=StandardScaler().fit(f)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(f),y[tr])
        models.append((sc,lr))
    results={};states={}
    for mode,ff in data.items():
        ys=y[sel];ds=eligible[sel]+DAY
        out=[base]
        for (sc,lr),x in zip(models,ff[sel].transpose(1,0,2)):
            out.append(expit(logit(base)+.25*np.clip(lr.decision_function(sc.transform(x))-lr.intercept_[0],-1,1)))
        states[mode]=np.asarray(out)>prior
        k,b=bootstrap(ds,ys,prior,[*out,out[1]])
        results[mode]=dict(s={n:stats(ys,p,base,prior) for n,p in zip(('TWIN','cert','pooled','mask_only'),out)},
            IC=b[:3],months=k,masked=int(mask[mode][sel].sum()),
            cert_blocks=int((ff[sel,0,2:]<1).sum()),pooled_blocks=int((ff[sel,1,2:]<1).sum()))
    print(json.dumps(dict(train=int(tr.sum()),train_masked=int(mask['stress'][tr].sum()),results=results,stress_direction_changes=(states['actual']!=states['stress']).sum(1).tolist(),stress_cert_day_age_changes=int(np.any(data['actual'][sel,0,2:]!=data['stress'][sel,0,2:],axis=1).sum())),sort_keys=True))
