"""D1-577: qualify the six New York Fed first press releases of early 2019."""
from datetime import timedelta
from hashlib import sha256
from pathlib import Path
import json
from research.token_grammar.expectationcurve_d1 import gate
P="84aa242cabefce14525568210592b7921dc7f79d"
BASE="https://www.newyorkfed.org/newsevents/news/research/2019/"
# Median changes as separately quoted or explicitly stated unchanged.
DATA=[
 ("2018-12","2019-01-14",30,30,None,None,198,198,None),
 ("2019-01","2019-02-11",30,30,0,0,198,199,[0,0]),
 ("2019-02","2019-03-11",28,28,-1,-1,198,198,[-2,-2]),
 ("2019-03","2019-04-08",28,29,1,1,198,198,[0,1]),
 ("2019-04","2019-05-13",26,27,-1,-1,198,199,[-2,-2]),
 ("2019-05","2019-06-10",25,26,1,1,199,200,[-1,-1])]
def main():
    rows=[];last=None
    for m,d,a,b,u,v,la,lb,deltas in DATA:
        late,first=gate(d)
        if last is not None:assert [a-last[0],b-last[1]]==deltas
        last=(a,b)
        rows.append(dict(month=m,release_date_ny=d,source=BASE+d.replace("-",""),median_lines=[la,lb],
          median_inflation_tenths=[a,b],announced_changes_tenths=deltas,uncertainty_directions=[u,v],
          slope_tenths=a-b,upper_publication_bound=late.isoformat(),gate_h1=(late+timedelta(hours=1)).isoformat(),
          gate_d1=first.isoformat()))
    assert [int(r["upper_publication_bound"][11:13]) for r in rows]==[5,5,4,4,4,4]
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      releases=rows,first_press_count=6,adjacent_quoted_moves_reconciled=5,explicit_numeric_reprints_in_block=0,
      unqualified_sce_release_months_2019=[f"2019-{m:02}" for m in range(7,13)],
      total_verified_2019_2021=30,reserve_opened=False,no_fit=True),indent=2,sort_keys=True))
if __name__=="__main__":main()
