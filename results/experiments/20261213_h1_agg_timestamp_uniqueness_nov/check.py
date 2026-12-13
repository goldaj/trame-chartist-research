import csv,hashlib,io,json,sys,zipfile
from collections import Counter
from pathlib import Path
KEY="7019d8ed5ed068b34b02045134d09377f99f8ec9a4b9200cdc264f7ab867b32a"
def analyze(rows):
    by=Counter(t for t,s,q,n in rows)
    faux=[row for row in rows if by[row[0]]==1 and row[3]>1]
    result=dict(rows=len(rows),naive_unique=sum(v==1 for v in by.values()),false_unique=len(faux),affected_minutes=len({m//60000 for m,s,q,n in faux}),affected_hours=len({m//3600000 for m,s,q,n in faux}))
    net=[Counter(),Counter()]
    gross=[0,0]
    for u,v in zip(rows,rows[1:]):
        a,side,_,n=u
        b,side2,q,m=v
        if not (a//3600000==b//3600000 and b%3600000<3599000 and 0<b-a<20 and side==side2 and by[a]==by[b]==1):continue
        for k in (0,1):
            if k and (n>1 or m>1):continue
            net[k][b//3600000]+=q if side=="False" else -q
            gross[k]+=q
    h={t//3600000 for t,*_ in rows}
    sign=lambda x:(x>0)-(x<0)
    result.update(hours=len(h),hours_sign_different=sum(sign(net[0][j])!=sign(net[1][j]) for j in h),hours_net_different=sum(net[0][j]!=net[1][j] for j in h),gross=gross,total=sum(q for t,s,q,n in rows))
    return result
fixture=analyze([(1,"False",50,2),(2,"False",20,1),(3,"True",10,1)])
assert fixture["false_unique"]==1 and fixture["hours_sign_different"]==1 and fixture["gross"]==[20,0]
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()==KEY
with zipfile.ZipFile(p) as z, z.open(z.namelist()[0]) as f:
    rows=[(int(t),s,int(q.replace(".","")),int(b)-int(a)+1) for _,_,q,a,b,t,s,_ in csv.reader(io.TextIOWrapper(f))]
assert len(rows)==1245946
print(json.dumps(analyze(rows),sort_keys=True))
