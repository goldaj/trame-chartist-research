from pathlib import Path
import csv,gzip,zipfile,io,sys,json,hashlib,math
from collections import Counter
from datetime import datetime,timezone
import numpy as np
B=lambda y,m=1:int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())
def verify(p,s):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==s
def cls(o,c):
    x=math.log(c/o)
    return 0 if abs(x)<.001 else (1 if x>0 else -1)*(1 if abs(x)>=.003 else 2)
def aggregate(rows,lo,hi):
    a=[];d={};prev=lo-60
    for t,o,c in rows:
        assert lo<=t<hi and t%60==0 and t>prev;prev=t
        if t%120==0:a=[]
        a.append((t,o,c))
        if t%120==60 and len(a)==2 and a[0][0]==t-60:d[t+60]=(math.log(a[0][1]),math.log(c))
    return d
STAMP={2019:"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c",2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
def token(b,g):
    s=r=0.
    for j,(x,z) in enumerate(zip(b,g)):
        s+=x;r+=x+z
        if s*r<0 and abs(s)>=.0001 and abs(r)>=.0001:
            return j,(1 if r>0 else -1)
    return None
assert token([.001],[0]) is None and token([.001],[-.002])==(0,-1)
def main(stamps,ref):
    verify(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    S={}
    for year in (2021,):
        h=STAMP[year]
        p=Path(stamps)/f"BTCUSD_bitstamp_1min_{year}.csv.gz";verify(p,h)
        with gzip.open(p,"rt") as f:
            S.update(aggregate(((int(datetime.fromisoformat(r["datetime_utc"]).timestamp()),float(r["open"]),float(r["close"])) for r in csv.DictReader(f)),B(year),B(year+1)))
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2021))&(g["t"]<B(2022));t,y,p,q=(g[k][use] for k in ("t","y","prior","cut"))
    assert len(t)==8760
    y=y.astype(bool);pred=q>p;err=y!=pred;ix=[];out=[[],[]];c=Counter();hh=[Counter(),Counter()]
    for i,o in enumerate(t-3600):
        assert o%3600==0
        a=[S.get(int(o)-(24-j)*120) for j in range(25)]
        if None in a:continue
        ix.append(i)
        b=np.array([v-u for u,v in a[1:]],float)
        J=np.array([a[j][0]-a[j-1][1] for j in range(1,len(a))],float)
        g=np.roll(J,1)
        assert abs(b.sum()+J.sum()-(a[-1][1]-a[0][1]))<1e-12
        assert abs(J.sum()-g.sum())<1e-12
        x,r=token(b,J),token(b,g)
        out[0].append(x is not None);out[1].append(r is not None)
        for k,z in enumerate((x,r)):
            if z:hh[k][str(z[0]+1)]+=1
        if x and r:
            c["both"]+=1
            if x[0]==r[0]:c["same_time"]+=1
            if x[1]==r[1]:c["same_sign"]+=1
        if x!=r:c["different"]+=1
        if x and not r:c["real_only"]+=1
        if r and not x:c["rot_only"]+=1
    ix=np.array(ix);flags=np.array(out,bool);base=float((pred[y].mean()+(~pred[~y]).mean())/2)
    def score(i):
        e=ix[flags[i]];bad=[int(sum(err[e]&(y[e]==k))) for k in (0,1)]
        return dict(n=len(e),errors=bad,ceiling=base+sum(bad[k]/(2*sum(y==k)) for k in (0,1)))
    only=[ix[flags[k]&~flags[1-k]] for k in (0,1)]
    uniq=[dict(n=len(e),errors=int(err[e].sum()),errors_by_class=[int(sum(err[e]&(y[e]==k))) for k in (0,1)]) for e in only]
    print(json.dumps(dict(n=len(y),eligible=len(ix),base=base,interval=c,early_close=hh,real=score(0),rotation=score(1),unique=uniq),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
