from datetime import datetime,timezone
from pathlib import Path
import numpy as np,sys,json,hashlib
H=3600;D=24*H
def date(y,m,d):
    return int(datetime(y,m,d,tzinfo=timezone.utc).timestamp())
def caps(t,y,p,v,h):
    assert np.all(t%h==0) and np.all(np.diff(t)>0) and t.max()<date(2022,1,1)
    o=t-h; good=(v>p)==y
    cohort=o>=date(2019,7,1)
    A={}
    for subset,key in ((np.full(y.shape,True),'full'),(cohort,'active_era')):
        Ys=y[subset]; G=good[subset]; o0=o[subset]
        assert Ys.any() and (~Ys).any()
        w=np.where(Ys,50/Ys.sum(),50/(~Ys).sum())
        base=float(w@G);arms={}
        for d in (1,15):
            dates=[date(yy,mm,d) for yy in range(2019,2022) for mm in range(1,13) if yy>2019 or mm>=7]
            assert len(dates)==len(set(dates))==30
            for carry in (0,1,3,7):
                m=np.zeros(o0.shape,bool)
                for k in dates:
                    if h==H: m|=(o0>=k+H)&(o0<k+D+carry*D)
                    else:m|=(o0>=k+D)&(o0<=k+D+carry*D)
                z=m&~G;g=float(w@z)
                arms[f'day_{d}_carry_{carry}']=dict(covered=int(m.sum()),covered_fraction=float(m.mean()),errors=int(z.sum()),
                    errors_by_class=[int((z&~Ys).sum()),int((z&Ys).sum())],oracle=base+g,half=base+.5*g,
                    required_pct=(60-base)*100/g if g else None)
        A[key]=dict(n=len(Ys),base=base,arms=arms)
    return A
def load_file(f,sha,field):
    assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    with np.load(f,allow_pickle=False) as z:t,y,p,v=(z[k] for k in ('t','y','prior',field))
    return t,y.astype(bool),p,v
def run(hf,df):
    assert date(2019,7,2)-D==date(2019,7,1)
    print(json.dumps(dict(H1=caps(*load_file(hf,'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546','cut'),H),
        J1=caps(*load_file(df,'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383','additive'),D)),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
