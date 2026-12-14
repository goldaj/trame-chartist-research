import csv,math,sys,datetime,collections
from pathlib import Path
C=1640995200
def read(p):
    d={}
    with open(p) as fh:
        for r in csv.reader(fh):
            t=int(r[0]); assert t<C and t not in d
            a,b,v,n=map(float,(r[1],r[4],r[5],r[6]))
            if min(a,b,v,n)>0: d[t]=(math.log(a),math.log(b))
    return d
b,e,x=map(read,sys.argv[1:])
def lr(d,ts,kind):
    return sum(d[t][1]-d[t][0] for t in ts) if kind=='sum' else d[ts[-1]][1]-d[ts[0]][0]
def status(a,b,band):
    if min(abs(a),abs(b))<=band: return 'neutral'
    return 'opp' if a*b<0 else 'same'
out=collections.Counter()
for t in sorted(x):
    if t%14400!=10800 or t<1546300800: continue
    year=datetime.datetime.fromtimestamp(t,datetime.timezone.utc).year
    ts=[t-i*3600 for i in (3,2,1,0)]
    if not all(q in d for d in (b,e,x) for q in ts): continue
    native=[lr(x,ts,kind) for kind in ('endpoint','sum')]
    synth=[lr(e,ts,kind)-lr(b,ts,kind) for kind in ('endpoint','sum')]
    labs={}
    for i,j in [(0,0),(1,0),(0,1),(1,1)]:
        k=status(native[i],synth[j],.0001)
        labs[i,j]=k
        out[year,f'{i}{j}',k]+=1
    for i,j in [(1,0),(0,1),(1,1)]:
        out[year,f'00to{i}{j}',labs[0,0]+'->'+labs[i,j]]+=1
for key,n in sorted(out.items()): print(*key,n,sep=',')
