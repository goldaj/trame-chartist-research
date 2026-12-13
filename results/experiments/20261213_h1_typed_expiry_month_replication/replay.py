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

def main(stamp,src,base,ref):
    verify(stamp,"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70")
    verify(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    with gzip.open(stamp,"rt") as f:
        S=aggregate(((int(datetime.fromisoformat(r["datetime_utc"]).timestamp()),float(r["open"]),float(r["close"])) for r in csv.DictReader(f)),B(2021),B(2022))
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2021))&(g["t"]<B(2022));t,y,p,q=(g[k][use] for k in ("t","y","prior","cut"))
    y=y.astype(bool);pred=q>p;err=y!=pred;rez={}; pin={}
    def stats(i,flag):
        e=idx[flag]
        bad=[int(sum(err[e]&(y[e]==c))) for c in (0,1)]
        return dict(closed_by_side=sides[i],different=int(sum(flag)),errors=bad,
            ideal_gain_full_year= sum(bad[c]/(2*sum(y==c)) for c in (0,1)))
    for m in (2,7,11):
        name=f"BTCUSDT-1m-2021-{m:02d}.zip"
        d=Path(base if m==11 else src);p=d/name;e=d/(name+".CHECKSUM")
        if not (p.is_file() and e.is_file()):
            rez[m]={"missing":True};continue
        pin[m]=e.read_text().split()[0]
        assert len(pin[m])==64
        if m==11:assert pin[m]=="cb4cf36e1590663a803b28261189a719fd00bc1d8eef672378df02a934862df2"
        verify(p,pin[m])
        with zipfile.ZipFile(p) as z:
            with io.TextIOWrapper(z.open(name.removesuffix(".zip")+".csv"),encoding="utf-8") as f:
                def rows():
                    for row in csv.reader(f):
                        t0=int(row[0]);assert t0%60000==0 and int(row[6])==t0+59999
                        yield t0//1000,float(row[1]),float(row[4])
                N=aggregate(rows(),B(2021,m),B(2021,m+1))
        idx=[];flags=[[],[]];n=Counter();sides=[Counter(),Counter()];sectors=[[],[]]
        for i,o in enumerate(t-3600):
            if not B(2021,m)<=o<B(2021,m+1):continue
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
                if x==z:g="same"
                elif x is None or z is None:g="existence"
                elif x[0]==z[0]:g="side_only"
                elif x[1]==z[1]:g="time_only"
                else:g="time_and_side"
                sectors[k].append(g)
        idx=np.array(idx,dtype=int);flags=np.array(flags,dtype=bool);assert len(idx)>500
        per=[stats(i,flags[i]) for i in (0,1)]
        if m==11:assert len(idx)==719 and [x["different"] for x in per]==[77,40] and [x["errors"] for x in per]==[[29,18],[12,10]]
        for k,r in enumerate(per):
            cc={}
            for g in ("existence","side_only","time_only","time_and_side"):
                mask=np.array(sectors[k])==g;kx=idx[mask]
                cc[g]=dict(n=int(mask.sum()),errors=int(err[kx].sum()))
            r["attribution"]=cc
        rez[m]=dict(calendar=n["month"],common=len(idx),same_mask=int(sum(flags[0]&flags[1])),cases=per)
    base=float((pred[y].mean()+(~pred[~y]).mean())/2)
    print(json.dumps(dict(months=rez,verified_sha256=pin,annual_base=base,
                          combined_ceiling=base+sum(r["cases"][0]["ideal_gain_full_year"] for r in rez.values() if "cases" in r)),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
