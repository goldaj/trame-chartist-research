from bisect import bisect_right
from datetime import datetime,timezone
from pathlib import Path
import csv,hashlib,zipfile,io,json,sys
import numpy as np
P=8*3600*1000
L=60*1000
F=int(datetime(2021,1,1,tzinfo=timezone.utc).timestamp()*1000)
T=int(datetime(2022,1,1,tzinfo=timezone.utc).timestamp()*1000)

def slot(t):
    k=(t+P//2)//P
    if abs(t-P*k)>L:return None
    return k
def read(folder,symbol):
    data={}; rejects=0
    for y in (2020,2021):
        for m in range(1,13):
            f=Path(folder)/f'{symbol}-fundingRate-{y}-{m:02}.zip'
            assert hashlib.sha256(f.read_bytes()).hexdigest()==Path(str(f)+'.CHECKSUM').read_text().split()[0]
            with zipfile.ZipFile(f) as z,io.TextIOWrapper(z.open(f.name.replace('.zip','.csv'))) as h:
                for q in csv.DictReader(h):
                    x=int(q['calc_time'])
                    assert datetime.fromtimestamp(x/1000,timezone.utc).strftime('%Y-%m')==f'{y}-{m:02}'
                    if x>=T:continue
                    k=slot(x)
                    if k is None or k*P>=T or int(q['funding_interval_hours'])!=8:
                        rejects+=1; continue
                    assert k not in data
                    data[k]=x
    return data,rejects
def audit(A,B):
    K=sorted(A.keys()&B.keys())
    R=[max(A[k],B[k])+P for k in K]
    assert all(a<b for a,b in zip(R,R[1:]))
    ks=[k for k in K if F<=k*P<T]
    d=[A[k]-k*P for k in ks]
    def support(step):
        usable=early=0
        for t in range(F,T,step):
            j=bisect_right(R,t)-1
            q=bisect_right(K,t//P-1)-1
            if j>=0 and t-R[j]<P and all(K[j]-s in A and K[j]-s in B for s in range(4)):usable+=1
            if q>=0 and R[q]>t:early+=1
        return dict(total=(T-F)//step,eligible=usable,nominal_advance=early)
    return dict(pairs=len(ks),expected2021=(T-F)//P,btc_frac_sec=sum(A[k]%1000!=0 for k in ks),
        exact_pair=sum(A[k]==B[k] for k in ks),offset_range_ms=[min(d),max(d)],
        absolute_offset_pct=np.quantile(np.abs(d),[.5,.9,.95,1]).tolist(),
        contiguous_nominal_four=sum(all(k-s in A and k-s in B for s in range(4)) for k in ks),
        h1=support(3600000),d1=support(86400000))
def main(dir_btc,dir_eth):
    assert slot(3*P+3000)==3 and slot(3*P+L+1) is None
    # Nominal payment+8h is insufficient if the actual timestamp is late.
    assert bisect_right([4*P+3000],4*P)==0 and bisect_right([4*P+3000],4*P+3000)==1
    A,ar=read(dir_btc,'BTCUSDT');B,br=read(dir_eth,'ETHUSDT')
    print(json.dumps(dict(rejects_btc=ar,rejects_eth=br,**audit(A,B)),indent=2))
if __name__=='__main__':main(*sys.argv[1:])
