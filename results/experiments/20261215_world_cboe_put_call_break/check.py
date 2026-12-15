from pathlib import Path
from datetime import datetime
import csv,sys,hashlib,json
import numpy as np
root=Path(sys.argv[1]);keys=('totalpc','equitypc','indexpc','etppc')
pins=["0c49f75637aa83152d28129edb1fb3593d314e0ea7dff1396a39f1a6f2c56030","2e73b05586b558d6763c8ab110edf9ee8bc1989384bd2b568da93dc80aa29349","d619345a5ad883c5180ade2e04fd152b463991325bb2001851038b1ce5baa805","8369274a132ba629169174347b195fb37b919ac6ef3b9c614c45ed07420a5d25"]
src=[]
for k,hs in zip(keys,pins):
    f=root/(k+'.csv');assert hashlib.sha256(f.read_bytes()).hexdigest()==hs
    v={}
    with f.open(newline='') as h:
        r=csv.reader(h);comment=next(r)[0];kind=next(r)
        assert any(k0 in ' '.join(kind).upper() for k0 in ['TOTAL','EQUITY','INDEX','ETP'])
        assert next(r)[0]=='DATE'
        for row in r:
            if not row or not row[0].strip():continue
            d=datetime.strptime(row[0],'%m/%d/%Y').date().isoformat()
            assert d not in v and d<='2019-10-04'
            a,b,c=map(int,row[1:4]);p=float(row[4])
            assert min(a,b,c)>=0
            v[d]=(a,b,c,p)
    src.append(v)
dates=sorted(set.intersection(*(set(v) for v in src)));M=np.array([[v[d] for v in src] for d in dates])
dates=np.array(dates,dtype='datetime64[D]');L={}
for k,a,b in [('occ','2006-11-01','2012-06-01'),('bridge','2012-06-01','2012-06-11'),
              ('preliminary','2012-06-11','2019-10-05'),('recent','2017-01-01','2019-10-05')]:
    use=(dates>=np.datetime64(a))&(dates<np.datetime64(b));m=M[use]
    q=m[:,:,1]-m[:,:,0]
    residual=m[:,0,:2]-m[:,1:,:2].sum(1)
    ratio=np.divide(m[:,:,1],m[:,:,0],out=np.full(m.shape[:2],np.nan),where=m[:,:,0]>0)
    L[k]=dict(n=int(sum(use)),nonpositive=(m[:,:,:2]<=0).sum(0).tolist(),
        column_total_mismatch=(m[:,:,:2].sum(2)!=m[:,:,2]).sum(0).tolist(),
        printed_ratio_error_gt_half_cent=(abs(ratio-m[:,:,3])>.0050000001).sum(0).tolist(),
        total_parts_exact=int(sum((residual==0).all(1))),max_abs_residual=np.abs(residual).max(0).tolist(),
        equity_index_strict_opposite=int(sum(q[:,1]*q[:,2]<0)),equity_etp_strict_opposite=int(sum(q[:,1]*q[:,3]<0)))
print(json.dumps(dict(pins=pins,common=len(dates),rows=[len(j) for j in src],first=str(dates[0]),last=str(dates[-1]),result=L),indent=2))
