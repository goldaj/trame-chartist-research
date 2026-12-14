import csv,sys
from collections import defaultdict, Counter

def read(f):
 d=defaultdict(dict)
 with open(f) as x:
  for row in csv.DictReader(x):
   d[row['archive']][row['field']]=tuple(int(row[k]) for k in ('weekly_average_usd_mn','weekly_change_usd_mn','wednesday_usd_mn'))
 return d
p=read(sys.argv[1])['20211126']
D=read(sys.argv[2]); totals=Counter(); maxdiff=0; mismatches=[]
for stamp,s in sorted(D.items()):
 for k in ('reserve_bank_credit','reverse_repo_total','tga','reserve_balances'):
  a,g,w=s[k]
  delta=a-p[k][0]-g
  maxdiff=max(maxdiff,abs(delta))
  if delta: mismatches.append((stamp,k,delta))
  totals[k]+=int(g*(w-p[k][2])<0)
 residual=[s['reverse_repo_total'][j]-s['foreign'][j]-s['others'][j] for j in (0,2)]
 print(stamp,residual,round(100*s['others'][0]/s['reverse_repo_total'][0],2),round(100*s['others'][2]/s['reverse_repo_total'][2],2))
 p=s
print(dict(totals),maxdiff,mismatches)

