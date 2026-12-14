import csv,math,sys,datetime,collections,statistics,bisect
from pathlib import Path
C=1640995200
def read(p):
    d={}
    with open(p) as fh:
        for r in csv.reader(fh):
            t=int(r[0]); assert t<C and t not in d
            a,b,v,n=map(float,(r[1],r[4],r[5],r[6]))
            if min(a,b,v,n)>0: d[t]=(math.log(a),math.log(b),int(n))
    return d
b,e,x=map(read,sys.argv[1:])
def lr(d,ts,kind):
    return sum(d[t][1]-d[t][0] for t in ts) if kind=='sum' else d[ts[-1]][1]-d[ts[0]][0]
def status(a,b,band):
    if min(abs(a),abs(b))<=band: return 'neutral'
    return 'opp' if a*b<0 else 'same'
out=collections.Counter(); data=[]
for t in sorted(x):
    if t%14400!=10800 or t<1546300800: continue
    year=datetime.datetime.fromtimestamp(t,datetime.timezone.utc).year
    ts=[t-i*3600 for i in (3,2,1,0)]
    if not all(q in d for d in (b,e,x) for q in ts): continue
    native=[lr(x,ts,kind) for kind in ('endpoint','sum')]
    synth=[lr(e,ts,kind)-lr(b,ts,kind) for kind in ('endpoint','sum')]
    c1=sum(x[t][2] for t in ts); c2=sum(e[t][2] for t in ts)
    data.append((t,year,c1,c2,status(native[0],synth[0],.0001),status(native[1],synth[1],.0001)))
m=[statistics.median(r[i] for r in data if r[1]==2019) for i in [2,3]]
ts=[r[0] for r in data]
for j,(t,y,a,b,w,v) in enumerate(data):
 if y<2020:continue
 i=bisect.bisect_left(ts,t-28*86400)
 if j-i<120: continue
 for idx,(c,q,cut) in enumerate([('native',a,m[0]),('ethusd',b,m[1])]):
    med=statistics.median(r[2+idx] for r in data[i:j])
    for typ,th in [('fixed',cut),('past28d',med)]:
     k='low' if q<=th else 'high'
     for mode,s in [('endpoints',w),('bodies',v)]:
        out[y,c,typ,k,mode,s]+=1
print('year,threshold_leg,version,group,construction,category,count')
for k,n in sorted(out.items()): print(*k,n,sep=',')
