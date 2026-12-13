import csv,gzip,hashlib,sys,json
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
pins={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
ref="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def verify(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
def read(path,y):
    verify(path,pins[y])
    v={};prev=-1;a=[]
    with gzip.open(path,"rt") as f:
        for x in csv.DictReader(f):
            t=int(datetime.fromisoformat(x["datetime_utc"]).timestamp())
            assert B(y)<=t<B(y+1) and t>prev and t%60==0
            prev=t
            if t%1800==0:a=[]
            a.append((t,float(x["open"]),float(x["close"])))
            if t%1800==1740 and len(a)==30 and a[0][0]==t-1740:
                d=np.log(a[-1][2]/a[0][1])
                v[t+60]=int(np.sign(d))*(2 if abs(d)>=0.003 else 1) if abs(d)>=0.001 else 0
    return v
from fractions import Fraction as F
from collections import Counter
def state(a):
    assert -3<a<3
    return next(i for i,v in enumerate((a<-2,a==-2,-2<a<0,a==0,0<a<2,a==2,a>2)) if v)
def replay(events,table,cut=False,rational=False):
    a=F(0);k=3;e=[];prev=events[0][0];reset=False
    for j,x in events:
        # Keep actual global inter-event gap; for first event from zero, gap is irrelevant.
        if cut and not reset and j>=24:
            k=3;a=F(0);reset=True
        d=max(1,j-prev)
        if rational:
            a=a/2**d+x
            o=(1 if a>0 else -1) if abs(a)>=3 else 0
            if o:a=F(0)
            k=state(a)
        else:
            o,k=table[k,min(d,2),x]
        if o and j>=24:e.append((j,o))
        prev=j
    if cut and not reset:k=3
    return k,tuple(e)
def main(input_dir,ref_path,table_path):
    verify(table_path,"b3c279d359a1fd94c5488aa9b9ebfa55e7e5ae9d7034a341ef51e81a5a67eed0")
    table={(k,d,x):(o,j) for k,d,x,o,j in json.loads(Path(table_path).read_text())["tab"]}
    v={}
    for yr in (2020,2021):v.update(read(Path(input_dir)/f"BTCUSD_bitstamp_1min_{yr}.csv.gz",yr))
    verify(ref_path,ref)
    with np.load(ref_path,allow_pickle=False) as g:
        use=(g["t"]>=B(2021))&(g["t"]<B(2022))
        t,y,p,q=(g[k][use] for k in ("t","y","prior","additive"))
    assert len(t)==365 and np.all(np.diff(t)==86400)
    y=y.astype(bool);pred=q>p; covered=np.zeros(len(y),bool);counter=Counter();days=set();minutes=set();delays=Counter()
    for i,origin in enumerate(t-86400):
        a=[v.get(int(origin)-(47-j)*1800) for j in range(48)]
        assert int(origin)<=int(t[i])-86400
        if None in a:counter["missing"]+=1;continue
        counter["eligible"]+=1
        e=[(j,x) for j,x in enumerate(a) if x]
        if not e:counter["no_events"]+=1;continue
        s,es=replay(e,table);k,ek=replay(e,table,cut=True)
        if counter["matched_exact"]<32:
            assert (s,es)==replay(e,table,rational=True)
            assert (k,ek)==replay(e,table,cut=True,rational=True)
            counter["matched_exact"]+=1
        if k!=s:counter["state_changes"]+=1
        if es!=ek:
            covered[i]=True
            if len(es)!=len(ek):counter["count_changes"]+=1
            by_s=dict(es);by_k=dict(ek)
            j=min(t0 for t0 in by_s.keys()|by_k.keys() if by_s.get(t0)!=by_k.get(t0))
            when=int(origin)-(47-j)*1800
            days.add(when//86400);minutes.add(when);delays[j-24]+=1
    err=pred!=y
    counts=[int(np.sum(y==c)) for c in (0,1)]
    bad=[int(np.sum((y==c)&err&covered)) for c in (0,1)]
    base=float(np.mean([np.mean(~err[y==c]) for c in (0,1)]))
    out=dict(n=len(y),baseline=base,coverage=int(covered.sum()),class_n=counts,errors_inside=bad,
             ceiling=base+sum(x/(2*n) for x,n in zip(bad,counts)),
             unique_first_closes=len(minutes),unique_days=len(days),location_after_split=delays,
             diagnostics=counter)
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":main(*sys.argv[1:])
