from pathlib import Path
from hashlib import sha1
from contextlib import redirect_stdout
from io import StringIO
import json,sys
HOOK=""" from math import comb
 want=(4,16) if B['START']==s('2021-01-01') else (10,13)
 assert (stats['clock']['repair'],stats['clock']['harm'])==want
 witness=(hit['reverse']!=b)|(hit['bare']!=b)|(hit['global']!=b)
 f=(hit['clock']!=b);ek=seen[i]&~witness
 bins=abs(q[i]-p[i])>np.median(abs(q[train]-p[train]))
 gg=(M.astype(int)*2+sd[i])*2+bins
 A=[np.array([1.]),np.array([1.])]; n_groups=0
 weights=[50/(~yy).sum(),50/yy.sum()]
 for h0 in np.unique(gg[ek]):
  g=ek&(gg==h0);N=int(g.sum());K=int((g&~b).sum());F=int((g&f).sum())
  n_groups+=0<F<N and 0<K<N
  pr=np.array([comb(K,k)*comb(N-K,F-k)/comb(N,F) if 0<=F-k<=N-K else 0 for k in range(min(F,K)+1)])
  assert abs(pr.sum()-1)<1e-12
  true_side=1-int(sd[i][g][0])
  A[true_side]=np.convolve(A[true_side],pr)
 observed=[int((f&ek&~b&(yy==z)).sum()) for z in range(2)]
 pv=A[0][:,None]*A[1][None,:]
 values=weights[0]*np.arange(len(A[0]))[:,None]+weights[1]*np.arange(len(A[1]))[None,:]
 d0,d1=np.argsort(values.ravel()),sum(observed[k]*weights[k] for k in range(2))
 ix=min(len(d0)-1,np.searchsorted(np.cumsum(pv.ravel()[d0]),.95))
 return dict(n=len(i),eligible=int(ek.sum()),flips=int((f&ek).sum()),groups_permutable=n_groups,
  observed_down_up=observed,expected_down_up=[float(np.arange(len(z))@z) for z in A],
  points=float(d1),expected_points=float((pv*values).sum()),p95=float(values.ravel()[d0[ix]]),
  upper_tail=float(pv[values>=d1-1e-12].sum()),upper_tail_not_up=float(A[0][observed[0]:].sum()))
"""
base,source,parent=sys.argv[1:]
b=Path(parent).read_bytes()
assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()=='46a16bc2995ee8cd2a1647f2a1bd1c7a3c7d6cc1'
p=b.decode();st=p.index(" return dict(n=len(i)");en=p.index("def main():",st)
a={'__name__':'__replay__'};exec(p[:st]+HOOK+p[en:],a)
sys.argv=[parent,base,source]
o=StringIO()
with redirect_stdout(o):a['main']()
r=json.loads(o.getvalue());r.pop('sources');r.pop('rejected_nonstandard_close')
print(json.dumps(r,indent=2))
