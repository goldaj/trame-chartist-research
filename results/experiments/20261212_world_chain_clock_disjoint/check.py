from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from statistics import median
from itertools import accumulate
import json,sys
def run(path):
    for anchor in (630000,680000,710000):
        z=[]
        for h in (anchor,anchor+10):
            f=path/f'{h}.json'
            if not f.exists():print(h,'missing');continue
            b=f.read_bytes();data=json.loads(b);print(h,sha256(b).hexdigest())
            assert [x['height'] for x in data]==list(range(h,h-10,-1))
            z+=data[::-1]
        if len(z)!=20:print('incomplete',anchor,len(z));continue
        assert all(a['id']==b['previousblockhash'] for a,b in zip(z,z[1:]))
        ts=[x['timestamp'] for x in z];m=[x['mediantime'] for x in z]
        assert all(2019<=datetime.fromtimestamp(t,timezone.utc).year<2022 for t in ts+m)
        assert all(m[i]==median(ts[i-10:i+1]) for i in range(10,20))
        print(anchor,'inversions',sum(a>b for a,b in zip(ts,ts[1:])),
              'mtp_already_hour',sum(a//3600!=b//3600 for a,b in zip(ts,m)),
              'mtp_gap_sec_med',median(a-b for a,b in zip(ts,m)))
        cum=list(accumulate(ts,max))
        a=[cum[i+6] for i in range(14)]
        back=[max(ts[i:i+7]) for i in range(14)]
        print('k6',sum(u!=v for u,v in zip(a,back)),
              sum(u//3600!=v//3600 for u,v in zip(a,ts)),
              'median_delay_s',median(u-v for u,v in zip(a,ts)))
if __name__=='__main__':run(Path(sys.argv[1]))
