import csv,math,sys,datetime,collections,statistics,bisect
import numpy as np
from pathlib import Path
C=1640995200
def read(p):
    d={}
    with open(p) as fh:
        for r in csv.reader(fh):
            t=int(r[0]); assert t<C and t not in d
            a,b,v,n=map(float,(r[1],r[4],r[5],r[6]))
            if min(a,b,v,n)>0: d[t]=(math.log(a),math.log(b),int(n),math.log(float(r[2])),math.log(float(r[3])))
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
    rng=max(b[t][3] for t in ts)-min(b[t][4] for t in ts)
    data.append((t,year,c1,c2,status(native[0],synth[0],.0001),status(native[1],synth[1],.0001),rng))
cuts=np.quantile([r[-1] for r in data if r[1]==2019],[.2,.4,.6,.8])
ts=[r[0] for r in data]
for j,(t,y,a,b,w,v,rng) in enumerate(data):
 if y<2020:continue
 i=bisect.bisect_left(ts,t-28*86400)
 if j-i<120: continue
 Q=int(np.searchsorted(cuts,rng,side='right'))
 for idx,(c,q) in enumerate([('native',a),('ethusd',b)]):
    med=statistics.median(r[2+idx] for r in data[i:j])
    k='low' if q<=med else 'high'
    for mode,s in [('endpoints',w),('bodies',v)]:
        out[y,c,Q,k,mode,'n']+=1
        out[y,c,Q,k,mode,'opp']+=s=='opp'
rows=[]
for y in [2020,2021]:
 for c in ['native','ethusd']:
  for mode in ['endpoints','bodies']:
   weights=np.array([sum(out[y,c,i,k,mode,'n'] for k in ['low','high']) for i in range(5)],float)
   weights/=weights.sum()
   for k in ['low','high']:
    n=np.array([out[y,c,i,k,mode,'n'] for i in range(5)])
    f=np.array([out[y,c,i,k,mode,'opp'] for i in range(5)])
    assert all(n>0)
    rows.append([y,c,mode,k,int(sum(n)),int(sum(f)),sum(f)/sum(n),float(weights@(f/n)),n.tolist(),f.tolist()])
import json;print(json.dumps(rows))
