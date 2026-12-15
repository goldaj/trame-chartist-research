import csv, io,sys
from urllib.request import urlopen
url='https://cdn-api.cboe.com/api/global/us_indices/daily_prices/GVZ_History.csv'
with urlopen(url,timeout=8) as r:
    assert r.status==200
    rd=csv.reader(io.TextIOWrapper(r,encoding='utf-8-sig',newline=''))
    h=next(rd);assert h[0].strip().upper()=='DATE' and h[1]=='GVZ'
    from datetime import datetime
    rows=[];old=''
    for row in rd:
        t=datetime.strptime(row[0],'%m/%d/%Y').date().isoformat()
        assert t>old;old=t
        if t>='2022-01-01':break
        j=h.index('GVZ')
        if row[j] and row[j]!='.':
            v=float(row[j]);assert v>0
            rows.append((t,row[j]))
    assert len(rows)>2000 and all(d<'2022-01-01' for d,v in rows)
    with open(sys.argv[1],'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(('date','close'));w.writerows(rows)
