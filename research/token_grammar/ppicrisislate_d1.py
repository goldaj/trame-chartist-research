"""D1-535: complete the 2020 vintage PPI–G.17 calendar."""
from datetime import timedelta
from hashlib import sha256
from pathlib import Path
import json
from industrycrisis_h1 import DATA as G17
import ppicrisisclock_h1 as early
import claimindustrygap_h1 as clock
PROTOCOL="9332ac6e2b9c90ce364add5081d113f584fb46e7"
LATE=[
 ("07102020","EDT","2020-06",[-.2,.2,-.3,.3]),
 ("08112020","EDT","2020-07",[.6,.8,.5,.3]),
 ("09102020","EDT","2020-08",[.3,.1,.5,.3]),
 ("10142020","EDT","2020-09",[.4,.4,.4,.4]),
 ("11132020","EST","2020-10",[.3,.5,.2,.2]),
 ("12112020","EST","2020-11",[.1,.4,0,.1])]
def collect(rows,mac):
    out=[]
    for (sd,zone,month,x),(gd,gzone,gmonth,g,_) in zip(rows,mac,strict=True):
        d=clock.date(sd[4:]+sd[:4]);k=clock.date(gd)
        a,b=clock.utc(d,8,30),clock.utc(k,9,15)
        assert a.astimezone(clock.ET).tzname()==zone and b.astimezone(clock.ET).tzname()==gzone
        assert month==gmonth==(d.replace(day=1)-timedelta(days=1)).strftime("%Y-%m")
        u,v=clock.h1(a),clock.h1(b);p,q=clock.d1(a),clock.d1(b)
        out.append(dict(month=month,ppi_url=f"https://www.bls.gov/news.release/archives/ppi_{sd}.htm",
            g17_url=f"https://www.federalreserve.gov/releases/g17/{gd}/g17.pdf#page=1",ppi_utc=a.isoformat(),
            g17_utc=b.isoformat(),ppi_d1=p.isoformat(),g17_d1=q.isoformat(),
            g17_minus_ppi_h1_hours=int((v-u)/clock.H),g17_minus_ppi_d1_days=int((q-p)/clock.DAY),
            ppi=dict(zip(["total","goods","services","ex_food_energy_trade"],x)),g17_total=g[0]))
    return out
def aggregate(r):
    gp=lambda x:x["ppi"]["total"]*x["g17_total"]
    return dict(n=len(r),same_d1=sum(x["g17_minus_ppi_d1_days"]==0 for x in r),
        ppi_earlier=sum(x["g17_minus_ppi_d1_days"]>0 for x in r),
        g17_earlier=sum(x["g17_minus_ppi_d1_days"]<0 for x in r),
        same_sign=sum(gp(x)>0 for x in r),opposed=sum(gp(x)<0 for x in r),
        with_zero=sum(gp(x)==0 for x in r))
def main():
    first=collect(early.PPI,G17[:6]);last=collect(LATE,G17[6:])
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      first_module_sha256=sha256(Path(early.__file__).read_bytes()).hexdigest(),
      new_rows=last,new_aggregate=aggregate(last),full_2020=aggregate(first+last),no_fit=True,reserve_opened=False),
      indent=2,sort_keys=True))
if __name__=="__main__":main()
