from pathlib import Path
import csv, io, zipfile, json, sys
from hashlib import sha256
from collections import Counter
import numpy as np
from source_input import assets,vec,read,FIRST,END,H
from duration_input import packets,SPLIT
from daily_input import gather,bootstrap,DAY,segment
from point_input import pinned,PILOT,TWIN,bump,expit,logit
from twin_input import daily,live_one
from fallback_input import stats
from research.trame_parallel.valid_midnight_marker import check_midnight
JULY=1625097600
AUG=1627776000
PIN='7048eb9eec2a091a3550f16870b93165eb21885ba6e217dac28682aebf248241'
def addition(d):
    folder=Path(d)
    f=folder/'ETHUSDT-1h-2021-07.zip'
    raw=f.read_bytes()
    assert sha256(raw).hexdigest()==PIN and Path(str(f)+'.CHECKSUM').read_text().split()[0]==PIN
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert len(z.namelist())==1
        rows=[r for r in csv.reader(io.StringIO(z.read(z.namelist()[0]).decode())) if r[0].lower() not in ('opentime','open_time')]
    assert len(rows)==744
    for j,r in enumerate(rows):
        start=(JULY+j*H)*1000
        assert int(r[0])==start and int(r[6])==start+H*1000-1
        assert np.isfinite([float(r[k]) for k in (1,4,5)]).all()
    return assets(folder,'ETHUSDT')[0]
def delayed(p):
    return [(None,)*3]+p[:-1]
if __name__=="__main__":
    ref=pinned(sys.argv[1],TWIN);dev=pinned(sys.argv[2],PILOT);add=addition(sys.argv[3])
    ref={k:np.asarray(v) if k in ('mean','norm','weights') else v for k,v in ref.items()}
    check_midnight(1577836800)
    grid,pold,pins=packets()
    E,_=assets(Path(sys.argv[4]),'ETHUSDT')
    assert all(not JULY<z<=AUG for z in E) and not(E.keys()&add.keys())
    E.update(add)
    pnew=[(b,vec(E.get(t),E.get(t-H)),g) if JULY<t<=AUG+H else (b,e,g)
          for t,(b,e,g) in zip(grid,pold)]
    nmodified=sum(x!=y for x,y in zip(pold,pnew))
    cut=(SPLIT-grid[0])//H
    old,new=(delayed(x)[cut:] for x in (pold,pnew))
    grid=grid[cut:]
    tt,raw=read('H1',Path('input'),H)
    k=np.searchsorted(tt,END)
    t,p=daily(tt[:k]-H,raw[:k,3]);tv,v=daily(tt[:k]-H,raw[:k,4])
    np.testing.assert_array_equal(t,tv)
    days=np.array([s for s in grid if s%DAY==0 and s+DAY<END])
    z=np.searchsorted(t,days)
    np.testing.assert_array_equal(t[z],days)
    np.testing.assert_array_equal(t[z+1],days+DAY)
    y=p[z+1,-1]>p[z,-1]
    prior=np.full(len(z),ref['prior'])
    q=np.array([live_one(t[i-20:i+1],p[i-20:i+1],v[i-20:i+1],ref) for i in z])
    batches=[gather(grid,x,days,None) for x in (old,new)]
    pred=[];active=[]
    for batch in batches:
        a=np.array([o in batch for o in days]);active.append(a)
        pp=q.copy()
        for j,i in enumerate(z):
            if a[j]:
                f=[np.log(p[i,-1]/p[i-1,-1]),*batch[days[j]][1]]
                pp[j]=expit(logit(q[j])+bump(f,dev))
        assert np.array_equal(pp[~a],q[~a]);pred.append(pp)
    assert len(days)==183 and active[0].sum()==147 and np.all(active[1]>=active[0])
    oldstats=stats(y,pred[0],q,prior)
    assert abs(oldstats['candidate']-.5708133971291867)<1e-12
    assert abs(stats(y[active[0]],pred[0][active[0]],q[active[0]],prior[active[0]])['candidate']-.6058333333333333)<1e-12
    changed=(pred[0]>prior)!=(pred[1]>prior)
    s0=(pred[0]>prior)==y;s1=(pred[1]>prior)==y
    labels=days.astype('datetime64[s]').astype('datetime64[M]')
    subgroup={}
    for name,m in [('newly',active[1]&~active[0]),('already',active[0]),('still_missing',~active[1])]:
        subgroup[name]=dict(n=int(m.sum()),changes=int((changed&m).sum()),
            fixed=int((~s0&s1&m).sum()),harmed=int((s0&~s1&m).sum()),
            proba_changed=int((m & (abs(pred[0]-pred[1])>1e-12)).sum()),
            by_month=Counter(map(str,labels[m])))
    segments=[set(map(tuple,segment(grid,x,None))) for x in (old,new)]
    seen=[set(s[0] for s in rows) for rows in segments]
    _,intervals=bootstrap(days+DAY,y,prior,[q,pred[1],pred[0],pred[1],pred[0]])
    print(json.dumps(dict(old=oldstats,new=stats(y,pred[1],q,prior),nmodified=nmodified,sha=PIN,
        CI_vs_TWIN=intervals[0],CI_vs_previous=intervals[4],subgroups=subgroup,
        boundaries=dict(old=len(seen[0]),new=len(seen[1]),same=len(seen[0]&seen[1]),same_full_token=len(segments[0]&segments[1]))),sort_keys=True))
