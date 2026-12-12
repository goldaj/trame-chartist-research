from datetime import datetime,date,timedelta
from pathlib import Path
from statistics import median
from hashlib import sha256
from collections import Counter
import json,sys,math

def run(p):
    b=p.read_bytes()
    print('sha256',sha256(b).hexdigest())
    src=json.loads(b);assert 'next_page_url' not in src
    tab={}
    for s in src['data']:
        assert s['asset']=='btc'
        ts=datetime.fromisoformat(s['time'].replace('Z','+00:00'))
        assert ts.utcoffset()==timedelta(0) and ts.hour==ts.minute==ts.second==ts.microsecond==0
        d=ts.date();assert d.year==2021 and d not in tab
        a,t=map(int,(s['AdrActCnt'],s['TxCnt']))
        assert a>0 and t>0
        tab[d]=(a,t)
    days=sorted(tab)
    assert days==[date(2021,1,1)+timedelta(days=i) for i in range(365)]
    def cat(x):return -1 if x<=-.05 else 1 if x>=.05 else 0
    cnt=Counter()
    for before,after in zip(days,days[1:]):
        a0,t0=tab[before];a1,t1=tab[after]
        a,t=math.log(a1/a0), math.log(t1/t0)
        x,y,z=cat(a),cat(t),cat(a-t)
        k='weekend' if after.weekday()>=5 else 'weekday'
        for tag in ('all',k):
            cnt[tag,'n']+=1
            cnt[tag,'address_sign_diff']+=(x!=y)
            cnt[tag,'ratio_sign_diff']+=(z!=y)
            cnt[tag,'address_strict_opposition']+=(x*y==-1)
            cnt[tag,'ratio_strict_opposition']+=(z*y==-1)
    for k in ('all','weekend','weekday'):
        print(k,{what:n for (label,what),n in cnt.items() if label==k})
    print('median_addresses_per_tx',{k:median(tab[d][0]/tab[d][1] for d in days if (d.weekday()>=5)==weekend)
            for k,weekend in (('weekend',True),('weekday',False))})
if __name__=='__main__':run(Path(sys.argv[1]))
