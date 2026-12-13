from datetime import date,timedelta,datetime,timezone
from pathlib import Path
import numpy as np,json,hashlib,sys,calendar
D=86400
def utc(s):return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
def main(f,reg):
 assert hashlib.sha256(Path(f).read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
 with np.load(f,allow_pickle=False) as g:t,y,p,cut=(g[k] for k in ('t','y','prior','additive'))
 m=t>=utc('2021-01-01');t=t[m];o=t-D;y=y[m].astype(int);W=(cut[m]>p[m])==y
 assert len(o)==365 and t.max()<utc('2022-01-01') and np.all(np.diff(o)==D)
 wt=50/np.bincount(y,minlength=2);b=float(wt@np.bincount(y[W],minlength=2))
 M=json.loads(Path(reg).read_bytes());dates=[date.fromisoformat(x['release']) for x in M if x['release']<'2022-01-01'];assert len(dates)==7
 assert [date.fromisoformat(x['release'])-date.fromisoformat(x['meeting']) for x in M]==[timedelta(days=21)]*8
 def mark(L,count):
    k=set(utc((d+timedelta(days=i+1)).isoformat()) for d in L for i in range(count))
    if min(k)<o[0] or max(k)>o[-1]:return None
    return np.isin(o,np.array(sorted(k)))
 alternatives=[[cand for j in range(1,calendar.monthrange(d.year,d.month)[1]+1) if (cand:=d.replace(day=j)).weekday()==d.weekday() and cand not in dates] for d in dates]
 R={}
 for k in (1,3):
    s=mark(dates,k);n=int(s.sum());v=np.bincount(y[s&~W],minlength=2);x=float(wt@v)
    rng=np.random.default_rng(17);P=[]
    while len(P)<999:
       q=mark([c[rng.integers(len(c))] for c in alternatives],k)
       if q is not None and q.sum()==n:P.append(float(wt@np.bincount(y[q&~W],minlength=2)))
    R[k]=dict(twin_pct=b,n_origins=n,errors=v.tolist(),oracle_pct=b+x,matched_equal_or_greater=int(sum(z>=x-1e-12 for z in P)),placebo_pct=np.quantile(P,[.025,.5,.975]).tolist())
 print(json.dumps(dict(pre2022_minutes=len(dates),n_target_days=len(o),results=R),indent=2))
if __name__=="__main__":main(*sys.argv[1:])