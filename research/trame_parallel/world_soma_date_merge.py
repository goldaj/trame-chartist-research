"""Check operation-date merge and next-midnight guard for SOMA summaries."""
import json,sys
from datetime import datetime,date,time,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
N=ZoneInfo('America/New_York')
def run(folder,manifest):
    report={}
    for y,meta in json.loads(manifest.read_text()).items():
        f=folder/(y+'.json');raw=f.read_bytes();assert sha256(raw).hexdigest()==meta["sha256"]
        x=json.loads(raw)['seclending']['operations']
        d={}
        for r in x:
            if r.get('operationType')!='Securities Lending' or r.get('auctionStatus')!='Results':continue
            day=r["operationDate"];assert day.startswith(y) and day<'2022-01-01'
            z=datetime.fromisoformat(day+'T'+r["closeTime"]).replace(tzinfo=N)
            m=datetime.fromisoformat(r["lastUpdated"]).replace(tzinfo=N)
            u=r["totalParAmtSubmitted"];v=r["totalParAmtAccepted"]
            assert 0<=v<=u and u>0
            d.setdefault(day,[]).append((z,m,u,v))
        multi=[];late=[]
        for key,r in sorted(d.items()):
            r.sort()
            day=date.fromisoformat(key)
            if len(r)>1:
                a,b=sum(x[2] for x in r),sum(x[3] for x in r)
                first=r[0][3]/r[0][2];mean=sum(x[3]/x[2] for x in r)/len(r)
                multi.append(dict(date=key,ops=len(r),first_gap_pp=100*(b/a-first),equal_weight_gap_pp=100*(b/a-mean)))
            latest=max(m for _,m,_,_ in r)
            end=max(k for k,_,_,_ in r)
            gate=datetime.combine(max(day,latest.date())+timedelta(days=1),time(0),N)
            assert gate>=max(latest,end)
            for z,m,_,_ in r:
                lag=(m.astimezone(timezone.utc)-z.astimezone(timezone.utc)).total_seconds()/60
                if lag>15:late.append(dict(date=key,reported_delay_minutes=lag))
        report[y]=dict(unique_dates=len(d),multi=multi,late=late)
    return report
if __name__=="__main__":print(json.dumps(run(*map(Path,sys.argv[1:])),sort_keys=True,indent=2))
