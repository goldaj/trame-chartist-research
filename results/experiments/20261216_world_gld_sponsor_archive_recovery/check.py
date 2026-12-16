from pathlib import Path
import sys,hashlib,json
from datetime import datetime
import numpy as np
import openpyxl
from scipy.special import expit
from scipy.optimize import minimize
source=Path(sys.argv[1])
sheet=openpyxl.load_workbook(source,read_only=True,data_only=True)['US GLD Historical Archive']
assert next(sheet.values)[:2]==('Date','Closing Price')
days=[]; low=np.datetime64('2022-01-01')
def date(x):return np.datetime64(datetime.strptime(x,'%d-%b-%Y').date())
for (d,) in sheet.iter_rows(min_row=2,max_col=1,values_only=True):
 if date(d)>=low:break
 days.append(date(d))
prices=[]; sessions=[]; holidays=0
for i,(d,v) in enumerate(sheet.iter_rows(min_row=2,max_row=1+len(days),max_col=2,values_only=True)):
 assert date(d)==days[i]
 if v=='US Holiday':holidays+=1;continue
 assert isinstance(v,(float,int)) and v>0
 prices.append(v);sessions.append(days[i])
dates=np.array(sessions);assert np.all(np.diff(dates)>np.timedelta64(0,'D')) and dates[-1]<low
assert all(d.astype(object).weekday()<5 for d in dates)
pr=np.log(np.asarray(prices));r=np.diff(pr)
import csv
dst=Path(sys.argv[2])
with dst.open("w",encoding="utf-8",newline="") as f:
 writer=csv.writer(f,lineterminator="\n");writer.writerow(["session","close"])
 for d,p in zip(dates,prices):writer.writerow([str(d),str(p)])
print(json.dumps(dict(sessions=len(sessions),blank_holidays=holidays,first=str(dates[0]),last=str(dates[-1]),workbook_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),closes_sha256=hashlib.sha256(dst.read_bytes()).hexdigest()),indent=2))
