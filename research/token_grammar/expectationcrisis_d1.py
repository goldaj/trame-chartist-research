"""D1-575: dated SCE publications and special weekly bin disclosure during 2020."""
from datetime import timedelta,date
from hashlib import sha256
from pathlib import Path
import json
from research.token_grammar.expectationcurve_d1 import gate
P="8b312a8006544a96760611659bae0adefdebd29b"
BASE="https://www.newyorkfed.org/newsevents/news/research/2020/"
BLOG="https://libertystreeteconomics.newyorkfed.org/2020/04/coronavirus-outbreak-sends-consumer-expectations-plummeting/"
TABLE="https://www.newyorkfed.org/medialibrary/media/research/blog/2020/LSE_2020_just-released-sce-april_kosar_tbl#page=1"
DATA=[
 ("2019-12","2020-01-13",25,25,1,0,198,199),
 ("2020-01","2020-02-10",25,25,-1,-1,198,199),
 ("2020-02","2020-03-09",25,26,1,1,199,200),
 ("2020-03","2020-04-06",25,24,1,1,201,203),
 ("2020-04","2020-05-11",26,26,1,1,198,200),
 ("2020-05","2020-06-08",30,26,1,None,198,199),
]
REPRINT=[("2020-02","2020-01",3,25),("2020-03","2020-02",3,26)]
W=[["2020-03-02","2020-03-09",229,213],["2020-03-10","2020-03-16",252,239],
   ["2020-03-17","2020-03-23",400,331],["2020-03-24","2020-03-31",330,276]]
def main():
    rows=[];obs={m:{1:a,3:b} for m,d,a,b,*_ in DATA}
    assert all(prev<cur and x==obs[prev][h] for cur,prev,h,x in REPRINT)
    h=timedelta(hours=1)
    for m,d,a,b,u,v,la,lb in DATA:
        late,first=gate(d)
        rows.append(dict(month=m,release_date_ny=d,source=BASE+d.replace("-",""),median_lines=[la,lb],
          median_inflation_tenths=[a,b],uncertainty_directions=[u,v],slope_tenths=a-b,
          upper_publication_bound=late.isoformat(),gate_h1=(late+h).isoformat(),gate_d1=first.isoformat()))
    event=rows[3];assert event["month"]=="2020-03" and event["release_date_ny"]=="2020-04-06"
    assert all(date.fromisoformat(x)<=date.fromisoformat(y)<date.fromisoformat(event["release_date_ny"]) for x,y,*_ in W)
    assert [int(r["upper_publication_bound"][11:13]) for r in rows]==[5,5,4,4,4,4]
    weekly=dict(blog=BLOG,table=TABLE,blog_date=event["release_date_ny"],gate_h1=event["gate_h1"],
      gate_d1=event["gate_d1"],table_lines=[13,14],weekly_uncertainty_hundredths=W,
      monthly_feb=[210,221],monthly_mar=[316,264],
      first_to_last_percent=[100*(W[-1][i]/W[0][i]-1) for i in (2,3)],
      all_four_bins_same_known_release=True,independent_weekly_announcements=0)
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      releases=rows,already_verified_2021=12,total_verified_2020_2021=18,reprints=REPRINT,
      sample_extension_contiguous=False,weekly=weekly,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()
