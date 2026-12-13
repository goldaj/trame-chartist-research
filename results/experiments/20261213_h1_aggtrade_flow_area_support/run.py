from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal
import csv,hashlib,io,json,sys,zipfile
import numpy as np
PINS={
"2019-01-03":"c3df0633afde76b37bfd160e76cb752612d3095b5a04ffd31802c41cfb2db166",
"2019-04-04":"3b8b6f3cc53595a40e8f33f1e804101fd4d74991a482f9ae464c83aa8dc6a58a",
"2019-07-25":"f342b627727faf31ba62a7920cf48c9fe0febae7595eab6d993cae11ff63d790",
"2019-10-03":"f35e2c72d77a0dbc81b1ce9e168a1ec5f02033eee5c6b0aca16b613d8e152bd4"}
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def area(w):return sum(det(p,q) for i,p in enumerate(w) for q in w[i+1:])
def fold(w):return [(sum(x for x,y in w[i:i+4]),sum(y for x,y in w[i:i+4])) for i in range(0,len(w),4)]
def sign(n):return int(n>0)-int(n<0)
def fixed(s):
    v=Decimal(s)*10**8
    assert v==v.to_integral_value()
    return int(v)
def run(ref,folder):
    f=Path(ref)
    assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(f,allow_pickle=False) as z:t,y,q,p=(z[k] for k in ("t","y","cut","prior"))
    assert (t%3600==0).all() and t.max()<1640995200 and np.all(np.diff(t)>0)
    score={int(k):(bool(u),bool(v>w)) for k,u,v,w in zip(t,y,q,p)}
    M=[]; per={}
    for day,sha in PINS.items():
        d=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp())
        file=Path(folder)/f"BTCUSDT-aggTrades-{day}.zip"
        assert hashlib.sha256(file.read_bytes()).hexdigest()==sha
        minute={};ts=-1;ix=-1
        with zipfile.ZipFile(file) as z:
            assert len(z.namelist())==1
            with z.open(z.namelist()[0]) as raw:
                for r in csv.reader(io.TextIOWrapper(raw)):
                    assert len(r)==8
                    k=int(r[0]);v=int(r[5]);b=r[6]
                    assert k>ix and v>=ts and d*1000<=v<(d+86400)*1000 and b in ("True","False")
                    ts=v;ix=k;j=v//60000
                    net=fixed(r[2])*(-1 if b=="True" else 1);p=fixed(r[1])
                    if j not in minute:minute[j]=[p,0,0]
                    minute[j][0]=p;minute[j][1]+=net;minute[j][2]+=1
        count=0
        for o in range(d,d+86400,3600):
            end=(o-300)//60-1
            series=[minute.get(k) for k in range(end-12,end+1)]
            if None in series or o+3600 not in score:continue
            assert (end+1)*60<=o-300
            W=[(b[0]-a[0],b[1]) for a,b in zip(series,series[1:])]
            perm=sum([W[i:i+4][::-1] for i in range(0,12,4)],[])
            C=fold(W);assert fold(perm)==C
            a,b,c=area(W),area(C),area(perm)
            assert a==b+sum(area(W[i:i+4]) for i in range(0,12,4))
            assert c==2*b-a
            h=sum(abs(x*y) for x,y in W)
            M.append((*score[o+3600],a*b<0,c*b<0,(a*b<0 and abs(a)>h),(c*b<0 and abs(c)>h)))
            count+=1
        per[day]=dict(trades=sum(v[2] for v in minute.values()),origins=count)
    U=np.array(M,bool);Y,B=U[:,0],U[:,1];good=Y==B
    w=100*np.where(Y,.5/Y.sum(),.5/(~Y).sum());base=float(w@good)
    E={}
    for i,k in enumerate(("observed","permuted","stress_observed","stress_permuted"),2):
        m=U[:,i];er=m&~good
        E[k]=dict(n=int(m.sum()),errors=[int((er&(Y==k)).sum()) for k in (0,1)],oracle_pct=base+float(w@er))
    print(json.dumps(dict(n=len(M),base=base,per_day=per,arms=E),indent=2))
if __name__=="__main__":run(*sys.argv[1:])
