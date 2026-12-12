import csv
from collections import Counter
from decimal import Decimal
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import numpy as np
P='d1111ffb985ea76a3291f0f006cca652c8f8126811e932182b507e2ce86f695d'
def run():
    path=Path('rate-treasury-pre2022/method.csv');assert sha256(path.read_bytes()).hexdigest()==P
    curves=[];dates=[]
    with path.open(encoding='utf-8-sig',newline='') as f:
        for r in csv.DictReader(f):
            t=datetime.strptime(r['date'],'%m/%d/%Y')
            assert t.year<2022
            keys=[f'real_{method}_cmt_{mat}yr' for method in ('hs','mc') for mat in (5,7,10,20,30)]
            if any(not r[k] for k in keys):continue
            val=[Decimal(r[k])*100 for k in keys]
            if not all(x.is_finite() for x in val):continue
            assert all(x==int(x) for x in val)
            curves.append(list(map(int,val)));dates.append(t)
    assert len(set(dates))==len(dates)==251
    lines=np.asarray(curves).reshape(-1,2,5)
    a,b,p,d,e=np.moveaxis(lines,-1,0);assert np.all(e>a)
    n1=5*b-3*a-2*p;n2=2*d-p-e
    coarse=np.sign(np.stack((p-a,e-p),-1))
    print('n',len(lines),'coarse matching',np.array_equal(coarse[:,0,:],coarse[:,1,:]))
    for j,N,coeff in [(7,n1,5),(20,n2,2)]:
        raw=N/coeff; s=np.sign(raw)
        uncertain=abs(N)<=coeff
        different=s[:,0]!=s[:,1]
        opp=s[:,0]*s[:,1]<0
        print(j,'signs HS,MC',Counter(s[:,0]),Counter(s[:,1]),'different',int(sum(different)),
           'opposite',int(sum(opp)),'robust opposing',int(sum(opp&~uncertain.any(1))),
           'uncertain HS MC combined',uncertain.sum(0),int(sum(uncertain.any(1))),
           'abs med/p90/max in bp',np.quantile(abs(raw[:,0]-raw[:,1]),[.5,.9,1]))
if __name__=='__main__':run()
