from pathlib import Path
from hashlib import sha1
from contextlib import redirect_stdout
from io import StringIO
import json,sys
HOOK=""" target=loss['BITSTAMP']-loss['fusion']
 expected=0.00016343637280427797 if B['START']==s('2021-01-01') else 0.00018547268961728158
 assert abs(target.mean()-expected)<1e-12
 same=(sign0[i]==sign1[i])&common[i]
 prev=np.ones(len(i),bool);result={}
 for bp in (1,2,5):
  eps=bp/10000
  assert min(cut0,cut1)>eps
  L0=(a0[i]>cut0+eps).sum(1);H0=(a0[i]>max(0,cut0-eps)).sum(1)
  L1=(a1[i]>cut1+eps).sum(1);H1=(a1[i]>max(0,cut1-eps)).sum(1)
  assert (L0<=sign0[i]).all() and (sign0[i]<=H0).all() and (L1<=sign1[i]).all() and (sign1[i]<=H1).all()
  robust=((L0>H1)|(L1>H0))&common[i]
  ambiguous=common[i]&~same&~robust
  assert np.all(~robust|prev) and not (same&robust).any();prev=robust
  ret={}
  for n,m in [('same',same),('robust',robust),('ambiguous',ambiguous),('missing',~common[i])]:
   part=target*m
   ret[n]=dict(n=int(m.sum()),contribution=float(part.mean()),conditional_mean=float(target[m].mean()) if m.any() else None,CI=ci(part))
  assert np.isclose(sum(v['contribution'] for v in ret.values()),target.mean(),atol=1e-12)
  result[bp]=ret
 return dict(n=len(i),overall=float(target.mean()),band=result)
"""
base,p,model=sys.argv[1:]
b=Path(model).read_bytes()
assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()=='d473096ba46eb221e850fea6608bf67e5e38ef5b'
s=b.decode();st=s.index(" return dict(n=len(i)");en=s.index("def main():",st)
a={'__name__':'__replay__'};exec(s[:st]+HOOK+s[en:],a)
sys.argv=[model,base,p]
o=StringIO()
with redirect_stdout(o):a['main']()
r=json.loads(o.getvalue())
r.pop('sources');r.pop('rejected_nonstandard_close')
print(json.dumps(r,indent=2))
