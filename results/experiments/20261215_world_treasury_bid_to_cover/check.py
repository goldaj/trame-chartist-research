from pathlib import Path
import sys,hashlib,json
from collections import Counter
import numpy as np
p=Path(sys.argv[1]);pin="03931a31885414b41ddc05117c7daeac9aa38571dde8bd130b8e99f63c58671c"
assert hashlib.sha256(p.read_bytes()).hexdigest()==pin
rows=json.loads(p.read_bytes())['data']
days=[];issue=[];announce=[];tim=[];V=[];auction=[]
for r in rows:
    a=r['auction_date'];b=r['issue_date'];c=r['announcemt_date']
    assert r['security_type']=='Bill' and r['security_term']=='13-Week' and '2017-01-01'<=a<'2022-01-01' and c<=a<b
    days.append(a);issue.append(b);announce.append(c);tim.append(r['closing_time_comp'])
    assert r['pdf_filenm_comp_results']!='null' and r['xml_filenm_comp_results']!='null'
    def g(k):
        q=float(r[k]) if r[k] not in ('null',None) else 0
        assert np.isfinite(q) and q>=0
        return q
    v,t=g('total_tendered'),g('total_accepted');w,u=g('soma_tendered'),g('soma_accepted')
    i,j=g('comp_tendered'),g('comp_accepted')
    I,J=g('indirect_bidder_tendered'),g('indirect_bidder_accepted')
    ss=[sum(g(k+'_bidder_'+l) if k!='primary' else g('primary_dealer_'+l) for k in ('primary','direct','indirect')) for l in ('tendered','accepted')]
    V.append([g('bid_to_cover_ratio'),v/t,(v-w)/(t-u),i/j,I/i,J/j,ss[0]-i,ss[1]-j])
D=np.array(days,dtype='datetime64[D]');P=np.array(V);m=np.diff(D).astype(int);z=m<=9
assert np.all(m>0)
out=dict(records=len(P),times=Counter(tim),auction_to_settlement=Counter((np.array(issue,dtype='datetime64[D]')-D).astype(int).tolist()),
    announced_to_auction=Counter((D-np.array(announce,dtype='datetime64[D]')).astype(int).tolist()),
    ratio_matches=(abs(P[:,1:4]-P[:,:1])<=.005000001).sum(0).tolist(),
    maximum_ratio_errors=abs(P[:,1:4]-P[:,:1]).max(0).tolist(),
    class_sum_matches=(P[:,6:]==0).sum(0).tolist(),
    signed_change_opposite=int(sum((np.sign(np.diff(P[:,4]))*np.sign(np.diff(P[:,5]))<0)&z)),
    same_intervals=int(sum(z)),pdf_xml_names=len(rows))
print(json.dumps(dict(pin=pin,**out),indent=2))
