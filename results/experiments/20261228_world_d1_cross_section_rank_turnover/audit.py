import sys
import evaluate as a
ts,d,_=a.read(sys.argv[1:]);c=d[:,:,0]
r=[[0]*4]+[[c[i,t]/c[i,t-1]-1 for i in range(4)] for t in range(1,len(ts))]
v=range(34,len(ts)-1)
print(dict(origins=len(v),tie_days=sum(len(set(r[t]))<4 for t in v),tie_prev_days=sum(len(set(r[t-1]))<4 for t in v),per_target_diffs=[sum(a.state(r[t-1],r[t],g)[3]!=a.state(r[t-1],r[t],g)[4] for t in v) for g in range(4)]))
