# Usage: python check.py archive.csv
import csv,sys
from datetime import datetime
def parse(x):
 for fmt in ("%Y-%m-%d","%m/%d/%Y","%m/%d/%y","%Y%m%d"):
  try:return datetime.strptime(x.strip(),fmt).date()
  except ValueError:pass
 raise ValueError("unknown archive date format")
with open(sys.argv[1],encoding="utf-8-sig") as f:
 r=csv.reader(f)
 assert next(r)==["date","VX1","VX2"]
 dates={parse(row[0]) for row in r if row}
 assert dates
 print(dict(dates=len(dates),first=str(min(dates)),pre2022=sum(d.year<2022 for d in dates)))
