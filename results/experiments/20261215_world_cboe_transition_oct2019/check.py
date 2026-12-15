from pathlib import Path
from collections import Counter
import csv,sys,json,hashlib
from datetime import datetime
root,old,calendar=map(Path,sys.argv[1:])
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(old)=="0c49f75637aa83152d28129edb1fb3593d314e0ea7dff1396a39f1a6f2c56030"
assert sha(calendar)=="54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32"
dates=[d for d,_ in json.loads(calendar.read_bytes()) if d[:7]=='2019-10']
with old.open(newline="") as f:
    next(f);next(f)
    hist={datetime.strptime(z['DATE'],'%m/%d/%Y').date().isoformat() for z in csv.DictReader(f)}
assert max(hist)=="2019-10-04"
p=root/"manifest.json";M=json.loads(p.read_bytes());reused={'2019-10-03','2019-10-04'}
assert set(dates)-reused==set(M)
O=Counter();K=set();C=Counter();gap=longest=0
keys=('SUM OF ALL PRODUCTS','INDEX OPTIONS','EQUITY OPTIONS','EXCHANGE TRADED PRODUCTS')
names=('TOTAL PUT/CALL RATIO','INDEX PUT/CALL RATIO','EQUITY PUT/CALL RATIO','EXCHANGE TRADED PRODUCTS PUT/CALL RATIO')
for d,r in M.items():
    C[r['status']]+=1
    if r['status'] not in ('200','cache'):continue
    f=root/(d+".json");assert sha(f)==r['sha'] and f.stat().st_size==r['bytes']
    z=json.loads(f.read_bytes());K.add(d)
    R={a['name']:float(a['value']) for a in z['ratios']}
    V=[]
    for k,n in zip(keys,names):
        v,o=z[k];assert v['name']=='VOLUME' and o['name']=='OPEN INTEREST'
        a,b,c=[int(v[x]) for x in ('call','put','total')]
        V.append((a,b,c));O['sum_rows']+=int(a+b==c);O['ratio_rows']+=int(abs(b/a-R[n])<=.0050000001)
    O['category_decomposition']+=int(V[0]==tuple(sum(g) for g in zip(*V[1:])))
    O['has_stamp']+=int(any('date' in k.lower() or 'time' in k.lower() for k in z))
after=[d for d in dates if d>max(hist)]
for d in after:
    gap=0 if d in K else gap+1;longest=max(longest,gap)
print(json.dumps(dict(manifest_sha=sha(p),reference_sessions=len(dates),old_end=max(hist),known_prior_failed=len(reused),
    sources_overlap=len(K&hist),first_daily=min(K),last_daily=max(K),after_n=len(after),after_found=len(K&set(after)),
    longest_missing_after=longest,missing_after_status=Counter(M[d]['status'] for d in after if d not in K),
    first_final_contiguous=next((d for d in after if set(after[after.index(d):])<=K),None),
    statuses=C,checks=O),indent=2))
