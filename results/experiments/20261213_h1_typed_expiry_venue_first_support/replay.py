from pathlib import Path
import csv,gzip,zipfile,io,sys,json,hashlib,math
from collections import Counter
from datetime import datetime,timezone
import numpy as np
B=lambda y,m=1:int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())
def verify(p,s):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==s
def cls(o,c):
    x=math.log(c/o)
    return 0 if abs(x)<.0005 else (1 if x>0 else -1)*(1 if abs(x)>=.0015 else 2)
def aggregate(rows,lo,hi):
    a=[];d={};prev=lo-60
    for t,o,c in rows:
        assert lo<=t<hi and t%60==0 and t>prev;prev=t
        if t%300==0:a=[]
        a.append((t,o,c))
        if t%300==240 and len(a)==5 and a[0][0]==t-240:d[t+60]=cls(a[0][1],c)
    return d
def one(A,B,t,strict):
    edges=[]
    for u,x in A:
        if u+abs(x)>t:continue
        edges.append([i for i,(v,y) in enumerate(B) if x*y>0 and abs(u-v)<=(min(abs(x),abs(y)) if strict else 2)])
    match={}
    def add(i,seen):
        for j in edges[i]:
            if j in seen:continue
            seen.add(j)
            if j not in match or add(match[j],seen):match[j]=i;return True
        return False
    return all(add(i,set()) for i in range(len(edges)))
def both(a,b):
    A=[];B=[];ans=[None,None]
    for t,(x,y) in enumerate(zip(a,b)):
        if x:A.append((t,x))
        if y:B.append((t,y))
        for i,k in enumerate((True,False)):
            if ans[i] is not None:continue
            side=int(not one(A,B,t,k))+2*int(not one(B,A,t,k))
            if side:ans[i]=(t,side)
    if ans[1]:assert ans[0] and ans[0][0]<=ans[1][0]
    return ans
assert both((2,0,0,0),(0,0,1,0))==[(2,1),None]
assert both((2,0,0,0),(0,0,2,0))==[None,None]
def main(stamp,binzip,ref):
    verify(stamp,"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70")
    verify(binzip,"cb4cf36e1590663a803b28261189a719fd00bc1d8eef672378df02a934862df2")
    verify(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    with gzip.open(stamp,"rt") as f:
        S=aggregate(((int(datetime.fromisoformat(r["datetime_utc"]).timestamp()),float(r["open"]),float(r["close"])) for r in csv.DictReader(f)),B(2021),B(2022))
    with zipfile.ZipFile(binzip) as z:
        with io.TextIOWrapper(z.open("BTCUSDT-1m-2021-11.csv"),encoding="utf-8") as f:
            def rows():
                for r in csv.reader(f):
                    t=int(r[0]);assert t%60000==0 and int(r[6])==t+59999
                    yield t//1000,float(r[1]),float(r[4])
            N=aggregate(rows(),B(2021,11),B(2021,12))
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2021))&(g["t"]<B(2022));t,y,p,q=(g[k][use] for k in ("t","y","prior","cut"))
    y=y.astype(bool);pred=q>p;err=y!=pred;idx=[];flags=[[],[]];n=Counter();sides=[Counter(),Counter()]
    for i,o in enumerate(t-3600):
        if not B(2021,11)<=o<B(2021,12):continue
        n["month"]+=1
        a=[S.get(int(o)-(11-j)*300) for j in range(12)]
        b=[N.get(int(o)-(11-j)*300) for j in range(12)]
        c=[S.get(int(o)-(12-j)*300) for j in range(12)]
        if None in (*a,*b,*c):continue
        idx.append(i)
        for k,r in enumerate((b,c)):
            x,z=both(a,r);flags[k].append(x!=z)
            if x:sides[k][f"strict_{x[1]}"]+=1
            if z:sides[k][f"uniform_{z[1]}"]+=1
    idx=np.array(idx);flags=np.array(flags,dtype=bool);assert len(idx)>500
    def stats(i):
        e=idx[flags[i]]
        bad=[int(sum(err[e]&(y[e]==c))) for c in (0,1)]
        return dict(closed_by_side=sides[i],different=int(flags[i].sum()),errors=bad,
            ideal_gain_full_year= sum(bad[c]/(2*sum(y==c)) for c in (0,1)))
    print(json.dumps(dict(month=n["month"],common=len(idx),same_mask=int(sum(flags[0]&flags[1])),cases=[stats(0),stats(1)],year_baseline=float((pred[y].mean()+(~pred[~y]).mean())/2),month_baseline=float((pred[idx][y[idx]].mean()+(~pred[idx][~y[idx]]).mean())/2)),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
