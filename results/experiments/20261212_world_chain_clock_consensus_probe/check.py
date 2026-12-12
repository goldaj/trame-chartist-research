from pathlib import Path
import json,sys
from hashlib import sha256
from statistics import median
from itertools import accumulate
from datetime import datetime,timezone
def run(p):
    z=[]
    for h in (700000,700010,700020,700030):
        b=(p/f'{h}.json').read_bytes()
        print(h,sha256(b).hexdigest())
        obj=json.loads(b);assert len(obj)==10
        assert [x['height'] for x in obj]==list(range(h,h-10,-1))
        z+=obj[::-1]
    assert len({x['id'] for x in z})==40
    assert all(a['id']==b['previousblockhash'] for a,b in zip(z,z[1:]))
    assert all(x['tx_count']>0 and x['weight']>0 for x in z)
    tt=[x['timestamp'] for x in z];mt=[x['mediantime'] for x in z]
    assert all(datetime.fromtimestamp(t,timezone.utc).year==2021 for t in tt+mt)
    print('recomputed MTP',sum(mt[i]==median(tt[i-10:i+1]) for i in range(10,40)),'of',30)
    assert all(mt[i]==median(tt[i-10:i+1]) for i in range(10,40))
    print('inversions_raw_MTP',sum(b<a for a,b in zip(tt,tt[1:])),sum(b<a for a,b in zip(mt,mt[1:])))
    print('worst_signed_raw_gap_s',min(b-a for a,b in zip(tt,tt[1:])))
    mx=list(accumulate(tt,max))
    for k in (3,6):
        n=40-k
        waits=[mx[i+k]-tt[i] for i in range(n)]
        swaps=sum(mx[i+k]//3600!=tt[i]//3600 for i in range(n))
        print(k,n,min(waits),median(waits),max(waits),swaps)
    print('total_tx',sum(x['tx_count'] for x in z))
if __name__=='__main__':run(Path(sys.argv[1]))
