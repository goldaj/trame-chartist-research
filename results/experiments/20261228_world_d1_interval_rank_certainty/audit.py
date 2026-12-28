import sys,json
import evaluate as a
from itertools import combinations
x,d,_=a.read(sys.argv[1:]);c=d[:,:,0];v=range(34,len(x)-1);out={}
for name,ids in [('all',v),('2019',[t for t in v if 1546300800<=x[t+1]<1577836800]),('2020-21',[t for t in v if x[t+1]>=1577836800])]:
    n=zero=common=touch=disjoint=0;zcount=[0]*4
    for t in ids:
        intervals=[(d[i,t,2]/c[i,t-1]-1,d[i,t,1]/c[i,t-1]-1) for i in range(4)];n+=1
        zero+=all(l<=0<=h for l,h in intervals);common+=max(l for l,h in intervals)<=min(h for l,h in intervals)
        for i,(l,h) in enumerate(intervals):zcount[i]+=l<=0<=h
        for (l,h),(p,q) in combinations(intervals,2):disjoint+=h<p or q<l;touch+=h==p or q==l
    out[name]=dict(n=n,includes_zero_all=zero,common_intersection=common,disjoint_pairs=disjoint,touch_pairs=touch,zero_each=zcount)
print(json.dumps(out,indent=2))
