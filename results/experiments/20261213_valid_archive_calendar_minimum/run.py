from pathlib import Path
import hashlib,json,sys,numpy as np
def check(path,col,step,n,sha):
    f=Path(path);assert hashlib.sha256(f.read_bytes()).hexdigest()==sha
    with np.load(f,allow_pickle=False) as z:t,y,q,p=(z[k] for k in ("t","y",col,"prior"))
    assert len(t)==n and (t%step==0).all() and (np.diff(t)>0).all() and t.max()<1640995200
    y=y.astype(bool);ok=(q>p)==y
    w=np.where(y,50/y.sum(),50/(~y).sum());base=float(w@ok)
    month=((t-step).astype("datetime64[s]").astype("datetime64[M]").astype(int)-47*12)//3
    assert month.min()>=-1 and month.max()==19
    def run(groups):
        ent=[((~ok)&np.isin(month,block)) for block in groups]
        err=np.array([v.sum() for v in ent]);mass=np.array([w@v for v in ent])
        critical=(60-base)/mass
        stats=lambda v:[float(np.min(v)),float(np.median(v)),float(np.max(v))]
        return dict(windows=len(groups),errors_min_med_max=stats(err),perfect_pct_min_med_max=stats(base+mass),
                    can_reach=int((base+mass>=60).sum()), half_reach=int((base+.5*mass>=60).sum()),
                    share_required_min_med_max=stats(critical))
    return dict(n=n,base=base,prior_year_origins=int((month<0).sum()),
                quarter=run([[j] for j in range(20)]),year=run([list(range(j,j+4)) for j in range(0,20,4)]))
print(json.dumps(dict(H=check(sys.argv[1],"cut",3600,43800,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"),
 D=check(sys.argv[2],"additive",86400,1826,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")),indent=2))
