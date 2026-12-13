import calendar,hashlib,json,sys
from datetime import datetime,timezone
from pathlib import Path
import numpy as np
H=3600
def y0(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def swap(hrs):
    for d in range(1,calendar.monthrange(hrs.year,hrs.month)[1]+1):
        cand=hrs.replace(day=d)
        if cand.weekday()==hrs.weekday() and cand!=hrs:yield cand
def main(base,clock):
    with np.load(base,allow_pickle=False) as f:t,y,p,cut=(f[k] for k in ('t','y','prior','additive'))
    assert sha(base)=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    o=t-24*H
    assert len(t)==1826 and np.all(t<y0(2022)) and np.all(np.diff(t)==24*H)
    y=y.astype(bool);correct=((cut>p)==y);counts=np.bincount(y,minlength=2)
    w=50/counts; baseline=float(w@np.bincount(y[correct],minlength=2))
    E=json.loads(Path(clock).read_text());assert len(E)==40
    real=[];occupied=set(E)
    for k,v in E.items():
        if v['qualifies_without_conflict']:
            d=datetime.strptime(k+'T'+v['utc'],'%Y%m%dT%H:%MZ').replace(tzinfo=timezone.utc)
            assert d.weekday()==2 and y0(2017)<=d.timestamp()<y0(2022)
            real.append(d)
    assert len(real)==36
    alt=[[v for v in swap(d) if v.strftime('%Y%m%d') not in occupied] for d in real]
    assert all(alt)
    def mask(dd,duration):
        k=np.zeros(len(o),bool)
        for q in dd:
            a=((int(q.timestamp())+H+24*H-1)//(24*H))*(24*H);b=a+duration*24*H
            i,j=np.searchsorted(o,[a,b]);k[i:j]=True
        return k
    out={}
    for duration in (1,3):
        R=mask(real,duration);n=int(R.sum())
        r=np.bincount(y[R&~correct],minlength=2);human=float(w@r)
        rng=np.random.default_rng(172);C=[];attempts=0
        while len(C)<999:
            A=mask([d[rng.integers(len(d))] for d in alt],duration);attempts+=1
            if A.sum()==n:C.append(float(w@np.bincount(y[A&~correct],minlength=2)))
            assert attempts<=100000
        out[duration]=dict(n=n,accessible=r.tolist(),oracle=baseline+human,n_calendar_attempts=attempts,
            placebo_gte=int(np.count_nonzero(np.array(C)>=human-1e-12)),placebo_pct=np.quantile(C,[.025,.5,.975]).tolist())
    print(json.dumps(dict(baseline=baseline,n=len(o),class_counts=counts.tolist(),clock_sha=sha(clock),results=out),indent=2))
if __name__=='__main__':main(*sys.argv[1:])
