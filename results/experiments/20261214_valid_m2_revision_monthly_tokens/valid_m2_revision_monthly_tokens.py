from datetime import date
from decimal import Decimal as D
import json
R2019='5.8 3.6 3.9 3.0 8.2 9.7 5.8 6.2 7.3 10.1 7.7 5.9'
O2019='6.8 2.5 3.9 3.9 7.9 10.5 6.4 5.8 7.2 10.1 8.0 4.4'
R2020='6.3 4.9 41.9 77.1 59.9 19.2 9.4 4.1 14.7 9.7 13.8 10.8'
O2020='7.6 3.4 42.1 77.3 59.8 19.9 10.0 4.3 14.8 8.8 16.1 5.3'
def run():
    U=[(y,m,i,j) for y,R,O in ((2019,R2019,O2019),(2020,R2020,O2020)) for m,(i,j) in enumerate(zip(map(D,R.split()),map(D,O.split())),1)]
    assert len(U)==24 and U[0][0:2]==(2019,1) and U[-1][0:2]==(2020,12)
    out={}
    for b in (D(0),D(1)):
        s=lambda x:(x>b)-(x<-b)
        g=[(f'{y}-{m:02}',str(i),str(j)) for y,m,i,j in U if s(i)!=s(j)]
        c=[];strict=[]
        for (z,k,a,h),(y,m,u,v) in zip(U,U[1:]):
            assert (z*12+k+1)==(y*12+m)
            dr,do=u-a,v-h
            if s(dr)!=s(do):c.append((f'{y}-{m:02}',str(dr),str(do)))
            if s(dr)*s(do)<0:strict.append(f'{y}-{m:02}')
        out[str(b)]=dict(growth_token_different=g,acceleration_different=c,strict_accel_inversion=strict)
    return dict(n=len(U),n_adjacent=len(U)-1,available_revisions_at_or_after_utc='2021-03-23T17:00:00Z',
                days_to_publication_example_latest_reference=(date(2021,3,23)-date(2020,12,31)).days,
                range_summary=out)
if __name__=='__main__':print(json.dumps(run(),indent=2))
