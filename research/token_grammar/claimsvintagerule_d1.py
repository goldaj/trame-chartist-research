"""D1-512: preserve three DOL first editions across the 2020 method change."""
from datetime import date,timedelta
from hashlib import sha256
import json
from pathlib import Path
P="2f42787e6856a35ec89d5f10de744e0d36f5d03b"
BASE="https://www.dol.gov/newsroom/releases/eta/eta"
# date, referenced week, initial thousands, initial delta, prior revised, subsequent table thousands and delta.
D=[
 ("2020-08-27","2020-08-22",1006,-98,1104,872,-48),
 ("2020-09-03","2020-08-29",881,-130,1011,875,3),
 ("2020-09-10","2020-09-05",884,0,884,881,6),
]
def sign(x):return (x>0)-(x<0)
def run(out):
    d0=date.fromisoformat("2021-07-08");rows=[]
    for d,w,x,g,q,z,h in D:
        day=date.fromisoformat(d);week=date.fromisoformat(w)
        assert x-q==g and week<day<d0
        e=(z-x)/x
        rows.append(dict(publication=d,observation=w,original=BASE+d.replace("-","")+"#page=1",
          d1_candidate=(day+timedelta(days=1)).isoformat()+"T00:00:00Z",
          relative_later_change=e,old_direction=sign(g),new_direction=sign(h),
          first_release_later_table_would_reverse_or_neutralize=sign(g)!=sign(h),
          impossible_earlier_replay_of_later_table=(d0-day).days,fixture=(abs(e)>.10 or sign(g)!=sign(h))))
    assert all(v["fixture"] for v in rows)
    # Subsequent original editions distinguished from the July 2021 vintage.
    assert D[1][4]-D[0][2]==5 and D[2][4]-D[1][2]==3
    result=dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence_sha256=sha256(json.dumps(D,separators=(",",":")).encode()).hexdigest(),
      later_table=BASE+"20210708#page=6",additive_announcement=BASE+"20200903#page=1",
      fitted=False,rows=rows)
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
