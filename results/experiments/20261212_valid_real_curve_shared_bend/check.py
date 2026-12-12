import csv
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from datetime import datetime
from itertools import product
from collections import Counter
import numpy as np

P='d1111ffb985ea76a3291f0f006cca652c8f8126811e932182b507e2ce86f695d'
W=np.array([10,-6,1,-10,5]) # 10 * D; coefficient order b,a,c,d,e
def run():
    assert max(abs(W@v) for v in product((-0.5,0.5),repeat=5))==16
    path=Path('rate-treasury-pre2022/method.csv'); assert sha256(path.read_bytes()).hexdigest()==P
    curves=[];dates=[]
    with path.open(encoding='utf-8-sig',newline='') as f:
        for r in csv.DictReader(f):
            t=datetime.strptime(r['date'],'%m/%d/%Y')
            assert t.year<2022
            keys=[f'real_{method}_cmt_{mat}yr' for method in ('hs','mc') for mat in (7,5,10,20,30)]
            if any(not r[k] for k in keys):continue
            val=[Decimal(r[k])*100 for k in keys]
            if not all(x.is_finite() for x in val):continue
            assert all(x==int(x) for x in val)
            curves.append(list(map(int,val)));dates.append(t)
    assert len(set(dates))==len(dates)==251
    z=np.asarray(curves).reshape(-1,2,5)@W
    def states(edge):
        return np.sign(z)*(abs(z)>edge)
    def rowtype(a,b):
        return ('agreed' if a==b else 'opposed') if a and b else ('one' if a or b else 'none')
    prev=None
    for edge in (20,16,0):
        s=states(edge)
        cats=[rowtype(*row) for row in s]
        print(edge, 'coverage', (s!=0).sum(0),dict(Counter(cats)))
        if prev is not None:print('transitions',dict(Counter((a,b) for a,b in zip(prev,cats) if a!=b)))
        prev=cats
    print('HS-MC absolute diff quantiles in bp',np.quantile(abs(z[:,0]-z[:,1])/10,[.5,.9,1]))
if __name__=='__main__':run()
