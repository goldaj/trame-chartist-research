import csv,gzip,hashlib,sys,json
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
pins={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
ref="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
pins.update({2017:"4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e",2018:"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822",2019:"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c"})
def verify(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
def read(path,y):
    verify(path,pins[y])
    v={};prev=-1
    with gzip.open(path,"rt") as f:
        for x in csv.DictReader(f):
            t=int(datetime.fromisoformat(x["datetime_utc"]).timestamp())
            assert B(y)<=t<B(y+1) and t>prev and t%60==0
            prev=t
            d=np.log(float(x["close"])/float(x["open"]))
            v[t+60]=int(np.sign(d))*(2 if abs(d)>=0.0003 else 1) if abs(d)>=0.0001 else 0
    return v


from collections import Counter
def sync(e,prev,tab):
    m=set(range(7));r=t=None;p=0;bad=None
    for i,(j,x) in enumerate(e,1):
        gap=j-prev
        m={tab[k,min(gap,2),x][1] for k in m}
        if r is None and len(m)==1:r,t=i,j-30
        if bad is None and gap==1 and p==x:bad=len(m)!=1
        prev,p=j,x
    return r,t,bad
def main(input_dir,table_path):
    verify(table_path,"b3c279d359a1fd94c5488aa9b9ebfa55e7e5ae9d7034a341ef51e81a5a67eed0")
    tab={(k,d,x):(o,j) for k,d,x,o,j in json.loads(Path(table_path).read_text())["tab"]}
    v=read(Path(input_dir)/"BTCUSD_bitstamp_1min_2021.csv.gz",2021)
    c=Counter();ranks=[Counter(),Counter()];lo=[Counter(),Counter()];witness=[Counter(),Counter()]
    for t in range(B(2021),B(2022),3600):
        c["origins"]+=1
        a=[v.get(t-3600-(59-j)*60) for j in range(60)]
        if None in a:c["incomplete"]+=1;continue
        L=[j for j in range(30) if a[j]]
        R=[(j,a[j]) for j in range(30,60) if a[j]]
        if not L or not R:c["no_impulse_in_a_half"]+=1;continue
        c["eligible"]+=1
        X=[(o,z) for (o,x),(_,z) in zip(R,reversed(R))]
        assert [o for o,_ in X]==[o for o,_ in R] and sorted(z for _,z in X)==sorted(z for _,z in R)
        vals=[]
        for i,E in enumerate((R,X)):
            r,m,b=sync(E,L[-1],tab);vals.append(m)
            ranks[i][str(r)]+=1;lo[i][str(m)]+=1;witness[i][str(b)]+=1
        if vals[0]!=vals[1]:c["changed_time_or_availability"]+=1
    assert c["origins"]==8760
    print(json.dumps(dict(counts=c,rank=ranks,minute_after_cut=lo,repeat_false=witness),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
