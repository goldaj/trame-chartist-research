"""One nominal weekday versus one observed quote session, archived data only."""
import bisect,json,sys
from datetime import date,datetime,timedelta,timezone
from research.trame_parallel.world_boc_lag import gate,read,PIN
def weekday(d):
    u=d+timedelta(days=1)
    while u.weekday()>=5:u+=timedelta(days=1)
    return u
def main(path):
    r=read(path); dates=[d for d,_ in r];m=len(r)-1
    assert date(2021,9,30) not in dates
    k=dates.index(date(2021,9,29))
    assert weekday(dates[k])==date(2021,9,30) and dates[k+1]==date(2021,10,1)
    d0=[gate(d,0) for d in dates]
    dw=[gate(weekday(d),0) for d in dates[:-1]]
    ds=d0[1:]
    assert len(ds)==len(dw)==m and all(a<=b for a,b in zip(dw,ds))
    start=int(datetime(2017,5,1,tzinfo=timezone.utc).timestamp())
    end=d0[-1]
    result={}
    for step in (3600,86400):
        counts=[0,0,0,0];age=[]
        for t in range(start,end,step):
            a,b,c=(bisect.bisect_right(g,t)-1 for g in (d0,dw,ds))
            if min(a,b,c)<0:continue
            counts[0]+=1
            counts[1]+=b!=c
            counts[2]+=r[b][1]!=r[c][1]
            counts[3]+=r[a][1]==r[c][1]
            age.append((t-d0[c])/3600)
        result[str(step)]=dict(n=counts[0],source_date_disagrees=counts[1],word_disagrees=counts[2],
                                  word_equal_nominal=counts[3],observed_session_age_median_h=sorted(age)[len(age)//2])
    print(json.dumps(dict(pin=PIN,quotes=len(dates)+1,lag_pairs=m,weekdays_not_next_session=sum(a!=b for a,b in zip(dw,ds)),
            source_calendar_difference_h=max((b-a)/3600 for a,b in zip(dw,ds)),results=result),sort_keys=True,indent=2))
if __name__=="__main__":main(sys.argv[1])
