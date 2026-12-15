from pathlib import Path
import sys,json,hashlib
from collections import Counter
import numpy as np
p=Path(sys.argv[1]);pin="2397505c90d92eabeb5d5d252c966ce1a83b15fb46937eeffb2d23220b2d8867"
assert hashlib.sha256(p.read_bytes()).hexdigest()==pin
A=json.loads(p.read_bytes())['data']
G={'Yes':[],'No':[]};C={k:Counter() for k in G};seen=set();ten={k:Counter() for k in G}
for r in A:
    a=r['auction_date'];b=r['inflation_index_security'];cid=r['cusip']
    assert (a,cid) not in seen and r['original_security_term']=='10-Year' and r['security_type']=='Note'
    assert '2017-01-01'<=a<'2022-01-01' and r['announcemt_date']<=a<r['issue_date']
    seen.add((a,cid));G[b].append(a);g=lambda k:float(r[k]) if r[k] not in ('null',None) else 0
    q=(g('total_tendered')-g('soma_tendered'))/(g('total_accepted')-g('soma_accepted'))
    C[b].update(books=1,match=int(abs(q-g('bid_to_cover_ratio'))<=.0050000001),reopens=int(r['reopening']=='Yes'),
      result_pdf=int(r['pdf_filenm_comp_results']!='null'),regular_hour=int(r['closing_time_comp']=='01:00 PM'))
    ten[b][r['security_term']]+=1
X=np.array(sorted(G["No"]),dtype='datetime64[D]');Y=np.array(sorted(G["Yes"]),dtype='datetime64[D]')
j=np.searchsorted(X,Y)-1
d=(Y[j>=0]-X[j[j>=0]]).astype(int);M=Counter(X.astype('datetime64[M]').astype(str))
V=np.array(sorted(r['auction_date'] for r in A if r['inflation_index_security']=='No' and r['security_term'].startswith(('9-Year','10-Year'))),dtype='datetime64[D]')
h=np.searchsorted(V,Y)-1;dm=(Y[h>=0]-V[h[h>=0]]).astype(int);VM=Counter(V.astype('datetime64[M]').astype(str))
print(json.dumps(dict(nominal_remaining_term_9_to_10=len(V),term_filtered_within_7=int(sum(dm<=7)),term_filtered_within_14=int(sum(dm<=14)),
    term_filtered_median=float(np.median(dm)),term_filtered_month_multiple=int(sum(x>1 for x in VM.values())),pin=pin,records=len(seen),groups=C,terms=ten,
    previous_nominal_found=len(d),within_7=int(sum(d<=7)),within_14=int(sum(d<=14)),
    distance_median_days=float(np.median(d)),same_date=int(np.isin(Y,X).sum()),
    month_multiple_nominal=int(sum(x>1 for x in M.values())),months_nominal=len(M)),indent=2))
