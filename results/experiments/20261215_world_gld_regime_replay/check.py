from pathlib import Path
from hashlib import sha256
import sys,json
import numpy as np
old=Path(sys.argv[2]).read_bytes()
assert sha256(old).hexdigest()=="805f451942dc38e580159853996da90791c661081f2d9dd09f2a08c2974b4e2d"
src=old.decode().split('\nout={}',1)[0].replace('6a36fe1257fe1ecc8c38c55a1bf871948206760c76d2f4ff6ab797406095a23f','5d465c2c13ca78a6e90651e5a8d4e5dd55ab34079616ac72b6d0fab359e566a1')
exec(compile(src,sys.argv[2],'exec'))
assert (len(days),len(sessions),holidays,len(origin))==(4463,4309,154,4298)
def describe(v):
    assert len(v)==63
    sd=v.std(); assert sd>0
    a=v[:-1];b=v[1:];aa=a-a.mean();bb=b-b.mean()
    den=np.linalg.norm(aa)*np.linalg.norm(bb)
    return [np.log(sd),v.mean()/sd,(aa@bb)/den if den else 0.]
def reg_at(k,r0):
    z=origin[k]
    return describe(r0[z-63:z])
def windows(i,r0):
    candidates=np.arange(503,i-251,63)
    assert len(candidates) and np.all(candidates<=i-252)
    pool=np.array([reg_at(k,r0) for k in candidates])
    current=reg_at(i,r0)
    sd=pool.std(0)
    dist=np.linalg.norm((pool-current)/np.where(sd>0,sd,1),axis=1)
    j=int(candidates[len(dist)-1-int(np.argmin(dist[::-1]))])
    close=t<o[i];rids=np.flatnonzero(close)
    assert len(rids)>=504
    end=int(candidates[-1])
    out={
      'recent':np.isin(np.arange(len(y)),rids[-504:]),
      'analog':np.isin(np.arange(len(y)),np.arange(j-503,j+1)),
      'old_recency':np.isin(np.arange(len(y)),np.arange(end-503,end+1)),
      'all':close}
    assert all(np.all(t[zz]<o[i]) for zz in out.values())
    return out, j, end
names=['recent','analog','old_recency','all']
Q=np.full((4,len(y)),np.nan)
quarter=(o.astype('datetime64[M]').astype(int)//3)
scopes=o>=np.datetime64('2012')
ages=[];changed=0
for q in np.unique(quarter[scopes]):
    ev=scopes&(quarter==q)
    i=int(np.flatnonzero(ev)[0])
    tr,j,end=windows(i,r)
    if not ages:
        future=r.copy();future[origin[i]:]*=-61
        tr2,j2,end2=windows(i,future)
        assert j2==j and end2==end
        for key in names:np.testing.assert_equal(tr[key],tr2[key])
        x=y.copy(); old_pred=fit(U,tr['analog'])[ev]
        y=np.where(t>=o[i],~x,x)
        np.testing.assert_equal(fit(U,tr['analog'])[ev],old_pred)
        y=x
    ages.append(i-j); changed+=j!=end
    for p0,k in zip(Q,names):
        p0[ev]=fit(U,tr[k])[ev]
assert np.isfinite(Q[:,scopes]).all()
def stats(m):
    Y=y[m];q=Q[:,m];hit=(q>.5)==Y
    w=np.where(Y,.5/sum(Y),.5/sum(~Y))
    _,g=np.unique(M[m],return_inverse=True)
    b=np.random.default_rng(42).integers(g.max()+1,size=(4096,g.max()+1))
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)[b].sum(1)
    def delta(j,k):
        d=hit[j].astype(int)-hit[k].astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)[b].sum(1)
        return (100*np.quantile((num/den).mean(1),[.025,.975])).tolist()
    results={}
    for j,key in enumerate(names):
        results[key]=dict(ba=float(w@hit[j]),brier=float(np.square(q[j]-Y).mean()),
                         pp95_vs_recent=delta(j,0),pp95_vs_old_recency=delta(j,2),
                         flips_vs_recent=int(sum(hit[j]!=hit[0])))
    return dict(n=int(m.sum()),arms=results)
out=dict(quarters=len(ages),analog_different_from_latest_eligible=changed,
         analog_age_in_eligible_origins=[int(np.min(ages)),float(np.median(ages)),int(np.max(ages))],
         early=stats(scopes&(o<np.datetime64('2019'))),late=stats(scopes&(o>=np.datetime64('2019'))),pooled=stats(scopes))
print(json.dumps(out,indent=2))
