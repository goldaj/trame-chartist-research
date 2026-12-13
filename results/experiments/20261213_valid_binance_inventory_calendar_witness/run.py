from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import json,re,hashlib,sys,numpy as np
def run(ref,folder):
    f=Path(ref)
    assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(f,allow_pickle=False) as z:t,y,q,p=(z[k] for k in ("t","y","additive","prior"))
    assert len(t)==1826 and (t%86400==0).all() and (np.diff(t)==86400).all() and t.max()<1640995200
    files=sorted(Path(folder).glob("BTCUSDT-aggTrades-2019-??-??.zip"))
    days=[re.fullmatch(r"BTCUSDT-aggTrades-(2019-\d\d-\d\d)\.zip",f.name).group(1) for f in files]
    assert len(days)==len(set(days))==46 and all(f.stat().st_size>0 for f in files)
    d=[datetime.fromisoformat(x).replace(tzinfo=timezone.utc) for x in days]
    origin=t-86400
    seen={int(x.timestamp())+86400 for x in d}
    yrs={datetime.fromtimestamp(z,tz=timezone.utc).year for z in seen}
    assert yrs=={2019}
    label=[datetime.fromtimestamp(int(z),tz=timezone.utc) for z in origin]
    active=np.array([i.year==2019 for i in label])
    m=np.isin(origin,list(seen)); assert m.sum()==46 and np.all(active[m])
    b=q>p;y=y.astype(bool);g=b==y
    w=np.array([50/(~y).sum(),50/y.sum()])
    err=m&~g;actual=np.array([(err&(y==k)).sum() for k in (0,1)])
    base=float(w[0]*(g&~y).sum()+w[1]*(g&y).sum())
    rng=np.random.default_rng(9417)
    def test(direction):
        groups={}
        for i in np.flatnonzero(active):
            day=label[i]
            key=((day.month-1)//3,day.weekday(),int(b[i]) if direction else -1)
            groups.setdefault(key,[]).append(i)
        sample=np.zeros((9999,2),dtype=int);exp=np.zeros(2);used=0;selected=0
        for key,rows in sorted(groups.items()):
            ix=np.array(rows); k=int(m[ix].sum())
            if not k:continue
            bad=~g[ix]; sizes=[int((bad&(y[ix]==j)).sum()) for j in (0,1)]
            sizes.append(len(ix)-sum(sizes)); used+=1;selected+=k
            exp+=np.array(sizes[:2])*k/len(ix)
            sample+=rng.multivariate_hypergeometric(sizes,k,size=9999)[:,:2]
        assert selected==46
        sw=sample@w
        return dict(strata=used,expected_errors=exp.tolist(),expected_oracle=float(base+exp@w),
                    descriptive_p_ge=(1+int(np.sum(sw>=actual@w-1e-14)))/10000)
    print(json.dumps(dict(n=len(t),eligible=int(active.sum()),archives=46,actual_errors=actual.tolist(),
        actual_oracle=base+float(actual@w),calendar=test(False),calendar_plus_direction=test(True)),indent=2))
if __name__=="__main__":run(*sys.argv[1:])
