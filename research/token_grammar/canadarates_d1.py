"""D1-434: compare a Canadian target-rate series with the official effective dates."""
from collections import Counter
from datetime import date
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
from research.token_grammar.canadaclock_d1 import HOST,gate
PROTOCOL="ee17e4b2ec7653c4dcc8783271e628a76c2e6e69"
SERIES="V39079"
URL=HOST+"/valet/observations/V39079/json?start_date=2016-12-01&end_date=2021-12-31"
LOOKUP=HOST+"/rates/interest-rates/key-interest-rates/?dFrom=2015-04-02&dTo=2025-04-02&lookupPage=lookup_key_interest.php&searchDiff=&searchType=dates&searchValue=&startRange=1935-01-01&submit=Submit&theme_mode=light"
TABLE=[
 ("2017-07-12","0.75",25,"2017-07-12","/2017/07/fad-press-release-2017-07-12/"),
 ("2017-09-06","1.00",25,"2017-09-06","/2017/09/fad-press-release-2017-09-06/"),
 ("2018-01-17","1.25",25,"2018-01-17","/2018/01/fad-press-release-2018-01-17/"),
 ("2018-07-11","1.50",25,"2018-07-11","/2018/07/fad-press-release-2018-07-11/"),
 ("2018-10-24","1.75",25,"2018-10-24","/2018/10/fad-press-release-2018-10-24/"),
 ("2020-03-04","1.25",-50,"2020-03-04","/2020/03/fad-press-release-2020-03-04/"),
 ("2020-03-16","0.75",-50,"2020-03-13","/2020/03/bank-of-canada-lowers-overnight-rate-target-to-%C2%BE-percent/"),
 ("2020-03-27","0.25",-50,"2020-03-27","/2020/03/press-release-2020-03-27/"),
]
def parse(data):
    assert set(data["seriesDetail"])=={SERIES}
    records=data["observations"];prior=None;last=None;changes=[];availability={};missing=0
    for o in records:
        day=date.fromisoformat(o["d"])
        assert date(2016,12,1)<=day<=date(2021,12,31) and (last is None or day>last)
        last=day
        v=o[SERIES].get("v")
        if v is None or v=="":
            missing+=1;continue
        x=Decimal(v);assert x.is_finite()
        availability[day.isoformat()]=x
        if prior is not None and x!=prior and day.year>=2017:
            bp=(x-prior)*100;assert bp==int(bp)
            changes.append((day.isoformat(),format(x,".2f"),int(bp)))
        prior=x
    assert prior is not None
    return changes,availability,missing
def check():
    def d(rows):
        return {"seriesDetail":{SERIES:{}}, "observations":[{"d":k,SERIES:{"v":v}} for k,v in rows]}
    fixture=[("2016-12-30","0.50"),("2017-01-02",None),("2017-01-03","0.00")]
    m,a,n=parse(d(fixture));assert n==1 and m==[("2017-01-03","0.00",-50)]
    try:parse(d(fixture+[fixture[-1]]))
    except AssertionError: pass
    else: raise AssertionError("duplicate accepted")
def run(path):
    check();raw=path.read_bytes();assert len(raw)<=262144
    data=json.loads(raw);moves,avail,missing=parse(data)
    expected=[(k,v,b) for k,v,b,_,_ in TABLE];assert moves==expected
    mar={d:format(avail[d],".2f") for d in ("2020-03-13","2020-03-16")}
    assert mar=={"2020-03-13":"1.25","2020-03-16":"0.75"}
    out=[]
    for e,v,b,a,url in TABLE:
        ed,ad=map(date.fromisoformat,(e,a));lo,z=gate(ad);_,z2=gate(ed)
        out.append(dict(effective=e,announced=a,notice=HOST+url,rate_percent=v,change_bp=b,
           first_origin_by_announcement=z.isoformat(),first_origin_by_effective_if_mistaken=z2.isoformat(),
           difference_days=(ed-ad).days,first_received_utc=None))
    c=Counter(x[0][:4] for x in moves)
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      url=URL,lookup=LOOKUP,source_sha256=sha256(raw).hexdigest(),source_bytes=len(raw),
      source_rows=len(data["observations"]),nonvalues=missing,source_valid_rows=len(avail),
      changes_by_year={str(y):c[str(y)] for y in range(2017,2022)},march_case=mar,changes=out,models_fitted=0)
if __name__=="__main__":
    import sys
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
