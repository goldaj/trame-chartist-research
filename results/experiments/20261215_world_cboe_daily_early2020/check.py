from pathlib import Path
import sys,hashlib,json
from collections import Counter
import numpy as np
p=Path(sys.argv[1]);M=json.loads((p/'manifest.json').read_text())
keys=('SUM OF ALL PRODUCTS','INDEX OPTIONS','EQUITY OPTIONS','EXCHANGE TRADED PRODUCTS')
ratios=('TOTAL PUT/CALL RATIO','INDEX PUT/CALL RATIO','EQUITY PUT/CALL RATIO','EXCHANGE TRADED PRODUCTS PUT/CALL RATIO')
status={};out={};hashes=set()
for d,rec in M.items():
    mo=d[:7];status.setdefault(mo,Counter())[rec['status']]+=1
    if rec['status'] not in ('200','cache'):continue
    raw=(p/(d+'.json')).read_bytes();assert hashlib.sha256(raw).hexdigest()==rec['sha'] and len(raw)==rec['bytes']
    hashes.add(rec['sha']);z=json.loads(raw)
    assert all([x['name'] for x in z[k]]==['VOLUME','OPEN INTEREST'] for k in keys)
    A=np.array([[[int(x[k]) for k in ('call','put','total')] for x in z[n]] for n in keys])
    assert np.all(A>0)
    O=out.setdefault(mo,Counter())
    q={x['name']:float(x['value']) for x in z['ratios']}
    V=A[:,0]
    O.update(retrieved=1,exact_volume_rows=int(sum(V[:,0]+V[:,1]==V[:,2])),
        exact_oi_rows=int(sum(A[:,1,0]+A[:,1,1]==A[:,1,2])),
        exact_volume_decomposition=int(np.all(A[0,0]==A[1:,0].sum(0))),
        exact_interest_decomposition=int(np.all(A[0,1]==A[1:,1].sum(0))),
        ratio_matches=int(sum(abs(V[:,1]/V[:,0]-np.array([q[k] for k in ratios]))<=.0050000001)),
        has_timestamp=int(any('date' in k.lower() or 'time' in k.lower() for k in z)))
print(json.dumps(dict(manifest_sha=hashlib.sha256((p/'manifest.json').read_bytes()).hexdigest(),
   attempted_calendar=len(M),unique_files=len(hashes),status_by_month=status,result=out),indent=2))
