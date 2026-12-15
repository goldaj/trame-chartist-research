from decimal import Decimal as D
from datetime import date
import csv,json,sys
# Cboe C2021081100, CSMI original and corrected versions.
with open(sys.argv[1], newline='') as f:
    d=[(date.fromisoformat(k),D(v),D(w)) for k,v,w in csv.reader(f)]
assert [x[0] for x in d]==[date(2021,8,k) for k in (5,6,9,10)]
def s(x):return int(x>0)-int(x<0)
signs=lambda k:[s(b[k]-a[k]) for a,b in zip(d,d[1:])]
def eligible(published, origin):
    return published is not None and published<origin
assert not eligible(None,d[-1][0])
assert not eligible(date(2021,8,11),date(2021,8,11))
assert eligible(date(2021,8,11),date(2021,8,12))
assert len(d)==4 and signs(1)==[0,0,0] and signs(2)==[1,1,1]
print(json.dumps(dict(observations=len(d),adjacent_sign_changes=sum(a!=b for a,b in zip(signs(1),signs(2))),
                      original_total_pct=float(100*(d[-1][1]/d[0][1]-1)),
                      corrected_total_pct=float(100*(d[-1][2]/d[0][2]-1)),
                      largest_relative_revision_pct=float(max(100*(a[2]/a[1]-1) for a in d)),
                      correction_reception_time_verified=False,market_forecasts_run=0),indent=2))
