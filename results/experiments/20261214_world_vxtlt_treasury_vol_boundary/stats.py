import csv,hashlib,json,math,sys
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);D={};H={}
for n in ('VIX','VXTLT'):
 f=(p if n=='VXTLT' else Path(sys.argv[2]))/(n+'_2017_2021.csv');H[n]=hashlib.sha256(f.read_bytes()).hexdigest()
 with f.open() as s:
  a={d:float(v) for d,v in csv.reader(s)}
 assert a and all('2017-01-01'<=d<'2022-01-01' for d in a)
 D[n]=a
common=sorted(set(D['VIX'])&set(D['VXTLT']));S=np.array(common)
x,z=[np.array([D[n][d] for d in common]) for n in ('VIX','VXTLT')]
u,v=np.diff(np.log(x)),np.diff(np.log(z));opp=u*v<0
r=dict(fingerprints=H,counts={k:len(v) for k,v in D.items()},matched=len(common),close_start=common[0],close_end=common[-1],
       missing={k:len(a)-len(common) for k,a in D.items()},all_correlation=float(np.corrcoef(u,v)[0,1]),strict_opposite=int(sum(opp)),
       years={})
for yr in range(2017,2022):
 g=np.char.startswith(S[1:],str(yr));r['years'][yr]=dict(n=int(g.sum()),opposite=int(sum(g&opp)),raw_correlation=float(np.corrcoef(u[g],v[g])[0,1]),vxtlt_higher_change=int(sum(g&(v>u))))
print(json.dumps(r))
