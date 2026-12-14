import sys,json,hashlib
from pathlib import Path
src,*args=sys.argv[1:]
data=Path(src).read_bytes()
assert hashlib.sha256(data).hexdigest()=='ba18be99652ccf633f8788cf48cd11b863c9fba7d7f6c46739b6f9f2619a92db'
sys.argv=[src,*args]
needle=b'M=Path(m2).read_bytes()'
assert data.count(needle)==1
exec(compile(data.split(needle)[0],src,'exec'))
A=np.stack([m&(P['zk'][x]!=b) for x in [('long','BIT'),('long','KRA'),('near','BIT')]]+[m&(W['pred']['joint']!=b),m&(T['stash']['long']['position']!=b),m&(D['stash']['long']['dislocation']!=b),f,m&(new!=b)])
labels=['BIT_long','KRA_long','BIT_near','WORLD','position','dislocation','FIFO','ADS']
ct=A.sum(0)
assert np.array_equal(silent,m&(ct==0))
halves=[o<1625097600,o>=1625097600]
cells=[(h,c,e&j&(y==c)) for h,j in enumerate(halves,1) for c in (0,1)]
rows={}
for h,c,index in cells:
 rows[f'H{h}:{c}']=dict(base_errors=int(sum(index)),common=int(sum(index&silent)),reachable={l:int(sum(index&v)) for l,v in zip(labels,A)},exclusive={l:int(sum(index&v&(ct==1))) for l,v in zip(labels,A)})
assert sum(z['common'] for z in rows.values())==9 and sum(z['base_errors'] for z in rows.values())==int(sum(e))
base=score(m&~e);result=base+score(e&~silent)
assert abs(result-97.4616858237548)<1e-8
ixs=[np.flatnonzero(m&(P['month']==k)&(b==l)) for k in np.unique(P['month'][m]) for l in (0,1)]
rng=np.random.default_rng(17);null=[];con=[]
for _ in range(4096):
 R=np.zeros_like(A)
 for ix in ixs:
  if not len(ix):continue
  R[:,ix]=A[:,np.roll(ix,int(rng.integers(len(ix))))]
  a0=np.packbits(A[:,ix],axis=0)[0];r0=np.packbits(R[:,ix],axis=0)[0]
  assert sorted(zip(a0,np.roll(a0,-1)))==sorted(zip(r0,np.roll(r0,-1)))
 miss=e&~R.any(0)
 null.append(100-score(miss))
 con.append(max(int(sum(miss&j)) for _,_,j in cells))
obs=max(z['common'] for z in rows.values())
print(json.dumps(dict(rows=rows,oracle=result,placebo=np.quantile(null,[.05,.5,.95]).tolist(),upper_tail=float(np.mean(np.asarray(null)>=result-1e-10)),maxcell_observed=obs,maxcell_placebo=np.quantile(con,[.05,.5,.95]).tolist())))
