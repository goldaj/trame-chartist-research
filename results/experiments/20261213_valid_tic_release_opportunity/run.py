from datetime import datetime, date, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import numpy as np,sys,json,calendar,hashlib
H=3600;D=24*H
def load_file(f,sha,field):
    assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    with np.load(f,allow_pickle=False) as z:t,y,p,v=(z[k] for k in ('t','y','prior',field))
    return t,y.astype(bool),p,v
def epoch(t):return int(t.timestamp())
def newy(y):return epoch(datetime(y,1,1,tzinfo=timezone.utc))
def rsrc(idx):
    x=json.loads(Path(idx).read_text());r=[]
    assert x['n']==60 and len(x['rows'])==60
    for v in x['rows']:
        a=datetime.fromisoformat(v['nominal_utc']);b=a.replace(hour=20)
        y,m=map(int,v['obs'].split('-'))
        day=date(y,m,calendar.monthrange(y,m)[1])+timedelta(days=45)
        u=datetime.combine(day,datetime.min.time(),tzinfo=ZoneInfo('America/New_York')).replace(hour=16)
        r.append((epoch(a),epoch(u),epoch(b)))
    return np.array(r)
def mk(o,rs,s):
    A=np.zeros(len(o),bool)
    for r in rs:A|=(o>r)&(o<=r+s)
    return A
assert mk(np.array([0,H,2*H]),[0],H).tolist()==[False,True,False]
assert mk(np.array([D]),[20*H],D).tolist()==[True]
def calc(index,t,y,p,v,h):
    assert t.max()<newy(2022) and (t%h==0).all() and (np.diff(t)>0).all()
    o=t-h;good=(v>p)==y;w=np.where(y,50/y.sum(),50/(~y).sum());base=float(w@good);A={}
    for L in ((1,6,24,72,168) if h==H else (1,3,7)):
        span=L*h;mask=mk(o,index[:,0],span);R={}
        for i,k in enumerate(('real_date','fixed_date','fixed_hour')):
            G=mk(o,index[:,i],span);g=float(w@(G&~good))
            premature=np.zeros_like(G)
            for original,new in index[:,[0,i]]:
                if new<original:premature|=(o>new)&(o<=new+span)&(o<=original)
            R[k]=dict(covered=int(G.sum()),common=int((G&mask).sum()),premature_in_own_edition=int(premature.sum()),
                class_errors=[int((G&~good&~y).sum()),int((G&~good&y).sum())],oracle=base+g,half=base+.5*g,
                gain_share_required_pct=100*(60-base)/g if g else None)
        A[L]=R
    return dict(n=len(t),base=base,arms=A)
def run(idx,h,d):
    ind=rsrc(idx)
    print(json.dumps(dict(H1=calc(ind,*load_file(h,'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546','cut'),H),
      J1=calc(ind,*load_file(d,'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383','additive'),D)),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
