import sys,json,hashlib
from pathlib import Path
wp,wc,src,*args=sys.argv[1:]
data=Path(src).read_bytes()
assert hashlib.sha256(data).hexdigest()=='ba18be99652ccf633f8788cf48cd11b863c9fba7d7f6c46739b6f9f2619a92db'
sys.argv=[src,*args]
needle=b'M=Path(m2).read_bytes()'
assert data.count(needle)==1
exec(compile(data.split(needle)[0],src,'exec'))
W0=Path(wc).read_bytes()
assert hashlib.sha256(W0).hexdigest()=='e06e195de8e78f36ce63c7fbf92791fcabfe4f0919e57058c3898d2b56f7691e'
st=' q=pp>s;assert np.array_equal(q[~j],B[~j])'
assert W0.decode().count(st)==1
sys.argv=[wc,wp,t]
WEI={'print':lambda *_:None,'stash':{}}
exec(compile(W0.decode().replace(st,st+';stash[nam]=(q.copy(),j.copy())'),wc,'exec'),WEI)
assert np.array_equal(WEI['o']*86400,o) and np.array_equal(WEI['y'],y) and np.array_equal(WEI['B'],b)
arm,present=WEI['stash']['equal_age']
assert len(np.unique(arm[m]))==2
for v in [b,q,new,W['pred']['joint'],T['stash']['long']['position'],D['stash']['long']['dislocation']]+[P['zk'][x] for x in [('long','BIT'),('long','KRA'),('near','BIT')]]:
 assert np.any(arm[m]!=v[m]) and np.any(arm[m]==v[m])
fresh=m&(arm!=b);miss=e&silent
ixs=[np.flatnonzero(m&present&(P['month']==k)&(b==l)&(silent==c)) for k in np.unique(P['month'][m]) for l in (0,1) for c in (0,1)]
rng=np.random.default_rng(17);null=[]
for _ in range(4096):
 r=np.zeros(len(y),bool)
 for ix in ixs:r[ix]=rng.permutation(fresh[ix])
 null.append(score(r&miss))
prev=base+score(e&~silent)
print(json.dumps(dict(base=base,n=int(sum(m)),n_support=int(sum(m&present)),old_ceiling=prev,new_ceiling=prev+score(fresh&miss),remaining=int(sum(miss&~fresh)),new_repairs=int(sum(miss&fresh)),new_harms=int(sum(fresh&silent&~e)),only_silent=row(fresh&silent),overall=row(fresh),placebo=np.quantile(null,[.05,.5,.95]).tolist(),upper_tail=float(np.mean(np.asarray(null)>=score(fresh&miss)-1e-10)))))
