import csv, zipfile, io,sys
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
H=3600
folder=Path(sys.argv[1]);meta=json.loads(Path(sys.argv[2]).read_text())
zc={}
for m,e in meta["months"].items():
    if "sha256" not in e:continue
    name=f"ZECUSDT-1h-{m}.zip"
    raw=(folder/name).read_bytes();assert sha256(raw).hexdigest()==e["sha256"]
    n=len(zc)
    with zipfile.ZipFile(io.BytesIO(raw)) as z,z.open(name[:-4]+".csv") as f:
        for r in csv.reader(io.TextIOWrapper(f)):
            if not r:continue
            u=int(r[0]);v=int(r[6])
            if u%(H*1000)!=0 or v!=u+H*1000-1 or datetime.fromtimestamp(u/1000,timezone.utc).strftime("%Y-%m")!=m:continue
            i=u//1000+H
            assert i not in zc and i<=1640995200 and float(r[4])>0
            zc[i]=float(r[4])
    assert len(zc)-n==e["rows"]
assert len(zc)==meta["h1"] and len(zc)>4500
assert sha256(tr.files(Path("input"),"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
t0,c=read("H1",Path("input"),H)
from collections import Counter
rawclose=dict(zip(t0,c[:,3]))
def signal(t):
    x=t-H;y=t-2*H
    if not all(i in zc and i in rawclose for i in (x,y)):return "X",0
    a=int(np.sign(rawclose[x]-rawclose[y]));b=int(np.sign(zc[x]-zc[y]))
    return ("N",0) if not a*b else ("C",a) if a==b else ("A" if a>0 else "B",0)
def parse(rows):
    f=None
    for i,(a,sign) in enumerate(rows):
        if a=="X":f=None;continue
        if not f:
            if a in "AB":f=[i,a,int(a=="A"),int(a=="B")]
            continue
        if a in "AB":f[2+(a=="B")]+=1
        if a=="C" and f[2] and f[3]:yield (i,i-f[0]+1,*f[1:],sign)
        if a=="C" or i-f[0]==3:f=None
assert list(parse([(a,1) for a in "ABNC"]))==[(3,4,"A",1,1,1)]
start=int(datetime(2021,1,1,tzinfo=timezone.utc).timestamp())
end=int(datetime(2022,1,1,tzinfo=timezone.utc).timestamp())
rows=[signal(t) for t in range(start,end,H)]
t=list(parse(rows))
for k in (22,888,4096,len(rows)-5):assert list(parse(rows[:k]))==[r for r in t if r[0]<k]
cut=int((datetime(2021,7,1,tzinfo=timezone.utc).timestamp()-start)//H)
for title,show in (("all",t),("first",[z for z in t if z[0]<cut]),("second",[z for z in t if z[0]>=cut])):
    groups={}
    for i,d,f,a,b,s in show:groups.setdefault((d,a,b,s),Counter())[f]+=1
    print(json.dumps(dict(part=title,n=len(show),duration=dict(Counter(z[1] for z in show)),first=dict(Counter(z[2] for z in show)),
        bags=len(groups),both=sum(len(g)==2 for g in groups.values()),minor_groups=sum(min(g.get("A",0),g.get("B",0))<12 for g in groups.values())),sort_keys=True))
