from datetime import datetime
from decimal import Decimal
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np,hashlib,json
NS='{http://schemas.microsoft.com/ado/2007/08/dataservices}'
BREAK=datetime.fromisoformat('2021-12-06T00:00:00+00:00').timestamp()
SH={
(2020,'TC'):'116ac7bd9d93fceaa6dd2a671d069a4c8d67e7f08e75966cebea12c4da253268',
(2021,'TC'):'ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004',
(2020,'BC'):'59444366e710574c87cce249192d24dcb688915df77533757d0786e6f3cc9736',
(2021,'BC'):'879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef'}
def load(year,kind):
    f=Path(f'rate-treasury-pre2022/{year}.xml' if kind=='TC' else f'treasury_sources/yield-{year}.xml')
    assert hashlib.sha256(f.read_bytes()).hexdigest()==SH[year,kind]
    d={}
    for q in ET.parse(f).getroot().iter():
        if not q.tag.endswith('}properties'):continue
        day=int(datetime.fromisoformat(q.findtext(NS+'NEW_DATE')[:10]+'T00:00:00+00:00').timestamp())
        assert datetime.fromtimestamp(day,datetime.fromisoformat('2020-01-01T00:00:00+00:00').tzinfo).year==year
        if day>=BREAK:continue
        s=q.findtext(NS+kind+'_10YEAR')
        if not s:continue
        assert day not in d;d[day]=int(Decimal(s)*100)
    return d
def run():
    f=Path('daily39/private_predictions.npz')
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(f) as D:
        t=D['t'].astype('int64')-86400;p=D['additive']>D['prior'];y=D['y'].astype(bool)
    assert len(t)==1826 and (t%86400==0).all() and t.max()+86400<1640995200
    q={}
    for yr in (2020,2021):
        R,N=load(yr,'TC'),load(yr,'BC');days=sorted(R.keys()&N.keys())
        r=np.diff([R[d] for d in days]);n=np.diff([N[d] for d in days])
        for k in range(1,len(r)):
            q[days[k+1]+172800]=(r[k],n[k],r[k-1])
    i=[j for j in range(len(t)) if t[j] in q];r,n,v=np.array([q[t[j]] for j in i]).T
    Y=y[i];Q=p[i];ok=Q==Y;mask=(np.abs(n)<=1)&(np.abs(r)>=3)
    w=.5/np.bincount(Y.astype(int))[Y.astype(int)]
    wg=.5/np.bincount(y.astype(int))[y.astype(int)]
    base=float(w[ok].sum());gl=float(wg[p==y].sum())
    g=np.unique(t[i].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    a=dict(n=len(i),n_active=int(mask.sum()),local_twin=base,twin=gl,oraclegl=gl+float(wg[i][mask&~ok].sum()))
    for name,val in [('real',r),('nominal',n),('earlier_real',v)]:
        hit=np.where(mask&(val!=0),val<0,Q)==Y;d=hit.astype(int)-ok.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
        a[name]=dict(local=base+float(w@d),gl=gl+float(wg[i]@d),repairs=int((d>0).sum()),harms=int((d<0).sum()),
                     delta_ci=np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist())
    return a
if __name__=='__main__':print(json.dumps(run(),indent=2))
