import re, sys, hashlib
from collections import Counter
from datetime import date,timedelta
raw=open(sys.argv[1]).read()
assert 'Chicago Fed National Financial Conditions Index' in raw
d=[date.fromisoformat(x) for x in re.findall(r'^\s*(\d{4}-\d{2}-\d{2})\s*$',raw,re.M) if x<'2022-01-01']
assert d==sorted(set(d)) and d[-1].year==2021
week=lambda x:x-timedelta(days=x.weekday())
w=Counter(map(week,d))
m=week(d[0]); end=week(d[-1])
allw=[m+timedelta(days=x) for x in range(0,(end-m).days+1,7)]
print(len(d),d[0],d[-1],len(allw),Counter(x.weekday() for x in d))
print('missing',*[str(x) for x in allw if x not in w])
print('multi-date weeks',*[str(x) for x in w if w[x]>1])
print('ends',[(str(x),x.weekday()) for x in d if x.year==2021 and x.weekday()!=2])
print(hashlib.sha256(('\n'.join(map(str,d))+'\n').encode()).hexdigest())
