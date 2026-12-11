from datetime import datetime, date, timedelta
DATA=[["01022020","2019-12-27",48,29,34],["01092020","2020-01-03",44,34,28],["01162020","2020-01-10",46,28,30]]
for issue, start, plan, first, second in DATA:
    d=date.fromisoformat(start)
    edition=datetime.strptime(issue,"%m%d%Y").date()
    lo,hi=first,first+second
    lo_error,hi_error=lo-plan,hi-plan
    assert (edition-d).days==6 and lo_error<0<hi_error
    print(edition,d,d+timedelta(days=9),lo,hi,lo_error,hi_error)
