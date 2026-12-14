from pathlib import Path
import hashlib,json,sys,numpy as np

REFS={'H':('exotic54','exotic','cut','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546',3600),
      'D':('daily39','daily','additive','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383',86400)}
REG='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()

from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

from datetime import datetime, timezone
import zipfile,io,csv
START=int(np.datetime64('2021-01-01','s').astype(int))
FLOOR=int(np.datetime64('2020-10-01','s').astype(int))
END=int(np.datetime64('2022-01-01','s').astype(int))

def load_market(ticker, folder):
    out={}
    for year,months in ((2020,range(9,13)),(2021,range(1,13))):
        for m in months:
            f=folder/f"{ticker}-1h-{year}-{m:02}.zip"
            ch=Path(str(f)+".CHECKSUM").read_text().split()[0]
            assert sha(f)==ch
            with zipfile.ZipFile(f) as z, io.TextIOWrapper(z.open(f.name.replace(".zip",".csv"))) as h:
                for q in csv.reader(h):
                    x=int(q[0]); t=x//1000+3600
                    a=datetime.fromtimestamp(x/1000,timezone.utc)
                    assert (a.year,a.month)==(year,m) and x%3600000==0
                    if t>=END or int(q[6])!=x+3599999:continue
                    assert t not in out
                    k=np.array([float(q[4]),float(q[7]),float(q[10])])
                    assert np.isfinite(k).all() and k[0]>0 and 0<=k[2]<=k[1]+1e-8
                    out[t]=k
    return out

def funding(ticker,folder):
    out={}
    for year,months in ((2020,range(9,13)),(2021,range(1,13))):
        for m in months:
            f=folder/f"{ticker}-fundingRate-{year}-{m:02}.zip"
            ch=Path(str(f)+".CHECKSUM").read_text().split()[0]
            assert sha(f)==ch
            with zipfile.ZipFile(f) as z, io.TextIOWrapper(z.open(f.name.replace(".zip",".csv"))) as h:
                for q in csv.DictReader(h):
                    x=int(q["calc_time"])
                    assert datetime.fromtimestamp(x/1000,timezone.utc).strftime("%Y-%m")==f"{year}-{m:02}"
                    if x>=END*1000 or int(q["funding_interval_hours"])!=8:continue
                    k=(x+14400000)//28800000
                    if k*28800000>=END*1000 or abs(x-k*28800000)>60000:continue
                    v=float(q["last_funding_rate"])
                    assert np.isfinite(v) and k not in out
                    out[k]=(x,v)
    return out

S8=28800000
def features(o,W,market):
    A,B,E=market; J=np.array(sorted(B.keys()&E.keys()))
    R=np.array([max(B[j][0],E[j][0])+S8 for j in J])
    assert np.all(np.diff(R)>0)
    Q=np.full((len(o),5),np.nan)
    for i,origin in enumerate(o):
        t=int(origin)-3600;O=int(origin)*1000
        if not all(t-k*3600 in A for k in range(W+1)):continue
        row=np.searchsorted(R,O,side='right')-1
        if row<0 or O-R[row]>=S8:continue
        j=int(J[row])
        if not all(j-s in B and j-s in E for s in range(4)):continue
        assert R[row]<=O and O < R[row]+S8
        s=E[j][1]-B[j][1];p=j-1;lag=j-3
        Q[i]=[np.log(A[t][0]/A[t-W*3600][0]),B[j][1],s,s-(E[p][1]-B[p][1]),E[lag][1]-B[lag][1]]
    return Q
def fixture():
    BTC={i*3600:np.array([100.,1.,.5]) for i in range(60)}
    B={i:(i*S8+3,float(i)) for i in range(7)};E={i:(i*S8+9,float(2*i)) for i in range(7)}
    O=np.array([5*S8//1000-3600,5*S8//1000,5*S8//1000+3600])
    q=features(O,6,(BTC,B,E))
    assert q[0,2]==3. and q[1,2]==3. and q[2,2]==4.
    E[5]=(5*S8+10,-100.)
    assert np.array_equal(q,features(O,6,(BTC,B,E)),equal_nan=True)
def prior_table(enc,fit,e,wt,size):
    total=np.bincount(enc[fit],weights=wt[fit],minlength=size)
    hit=np.bincount(enc[fit],weights=(wt*e)[fit],minlength=size)
    return (hit+2)/(total+4)
def loss(logit,y,weights):
    return float(weights@(np.logaddexp(0.,logit)-y*logit)/weights.sum())

def run(root,h,M,D,market):
    folder,prefix,key,digest,step=REFS[h]
    f=root/folder/'private_predictions.npz'
    assert sha(f)==digest
    with np.load(f,allow_pickle=False) as g:
        t=g['t'].astype('int64')
        assert t.ndim==1 and t.max()<1640995200 and np.all(np.diff(t)>0)
        B=g[key]; p=g['prior']
    b=B>p; o=t-step
    market_q=features(o,6 if h=="H" else 24,market)
    support=np.isfinite(market_q).all(axis=1)
    keep=(o>=START)&support
    warm=(t<o[keep].min())&(o>=FLOOR)&support
    assert np.all(t[warm]<o[keep].min()) and not np.any(warm&keep)
    keys={np.packbits(b[warm]).tobytes()}
    negatives={np.packbits(~b[warm]).tobytes()}
    votes=[];used=[];rejected=[]
    for row in M['candidates']:
        j=row['id'];q=D.get(str(j))
        if q is None:continue
        z=root/f'{prefix}{j:02d}'/'a/private_predictions.npz'
        assert z.stat().st_size==row['bytes'] and sha(z)==row['sha256']
        with np.load(z,allow_pickle=False) as g:
            assert np.array_equal(g['t'],t) and np.array_equal(g['base'],B) and np.array_equal(g['prior'],p)
            delta=g['cross']-g[q["key"]]
            a=g['adjustable']; assert a.dtype==np.bool_ and np.isfinite(delta).all()
        v=np.where(a,delta>0,b)
        k=np.packbits(v[warm]).tobytes()
        if k in keys or k in negatives or v[warm].min()==v[warm].max():
            rejected.append(j);continue
        events=a&warm&(delta!=0)
        if not events.any():rejected.append(j);continue
        keys.add(k);negatives.add(np.packbits(~v[warm]).tobytes())
        votes.append(v);used.append(j)
    assert len(used)+len(rejected)==len(D)
    V=np.stack(votes)[np.argsort(used)];used=sorted(used)
    diss=V!=b;n=diss.sum(0); m=1<<len(V); size=m*2
    enc=b.astype(int)*m+(1<<np.arange(len(V),dtype=int))@diss.astype(int)
    eligible=n>0;threshold=16 if h=='H' else 8
    fit=eligible&warm;ev=eligible&keep
    N=np.bincount(enc[fit],minlength=size)
    active=N[enc]>=threshold
    fit &= active;ev &= active
    with np.load(f,allow_pickle=False) as g:y=g['y'].astype(bool)
    e=b!=y
    wt=.5*warm.sum()/np.bincount(y[warm].astype(int),minlength=2)[y.astype(int)]
    prior=prior_table(enc,fit,e,wt,size)
    fake=e.copy();fake[keep]^=True
    assert np.array_equal(prior,prior_table(enc,fit,fake,wt,size))
    offset=np.log(prior[enc]/(1-prior[enc]))
    Y=y[keep];truth=b[keep]==Y;w=.5/np.bincount(Y.astype(int),minlength=2)[Y.astype(int)]
    g=np.unique(o[keep].astype("datetime64[s]").astype("datetime64[D]" if h=="H" else "datetime64[M]"),return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def assess(flip,c=None):
        target=truth if c is None else (b[keep]^c[keep])==Y
        d=((b[keep]^flip[keep])==Y).astype(int)-target.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
        return dict(ba=float(w@target+w@d),changes=int((d!=0).sum()),repairs=int((d>0).sum()),harms=int((d<0).sum()),
            ci=np.quantile(.5*(sums[:,boot].sum(-1)/den[:,boot].sum(-1)).sum(axis=0),[.025,.975]).tolist())
    flip0=eligible&active&(offset>0)
    assert np.array_equal(flip0[keep],(ev&(offset>0))[keep])
    mask=np.flatnonzero(ev)
    Ew=w[ev[keep]];Ew=Ew/Ew.sum()
    mon=o[ev].astype('datetime64[s]').astype('datetime64[M]').astype(int)
    _,r=np.unique(np.column_stack([enc[ev],mon]),axis=0,return_inverse=True)
    locs=[np.flatnonzero(r==i) for i in np.unique(r)]
    base_loss=loss(offset[ev],e[ev],Ew)
    out=dict(n=len(Y),baseline=float(w@truth),arms=used,retained_train=int(fit.sum()),retained_monitor=int(ev.sum()),cells=int(np.unique(enc[ev]).size),
             rotateable=int(sum(len(l) for l in locs if len(l)>1)),prior=assess(flip0),conditional_prior_loss=base_loss,variants={})
    for title,j in [('btc_funding',1),('spread',2)]:
        raw=market_q[:,j]
        centers=np.zeros(size)
        for k in np.unique(enc[fit]):
            centers[k]=np.median(raw[fit & (enc==k)])
        residual=raw-centers[enc]
        sd=np.std(residual[fit]);assert sd>0
        z=np.clip(residual/sd,-4,4)
        betas=[0,-.5,.5,-1,1,-2,2]
        beta=min(betas,key=lambda b0:loss(offset[fit]+b0*z[fit],e[fit],wt[fit]))
        u=offset+beta*z
        flips=eligible&active&(u>0)&support
        observed=base_loss-loss(u[ev],e[ev],Ew)
        random=np.random.default_rng(20261214)
        placebo=[]
        for _ in range(64):
            r=z[ev].copy()
            for l in locs:
                if len(l)>1:r[l]=np.roll(r[l],random.integers(len(l)))
            placebo.append(base_loss-loss(offset[ev]+beta*r,e[ev],Ew))
        out['variants'][title]=dict(beta=beta,improvement_log_loss=observed,placebo=np.quantile(placebo,[.025,.5,.975]).tolist(),
              placebo_ge=int(sum(x>=observed for x in placebo)),against_ref=assess(flips),against_signature=assess(flips,flip0))
    return out

if __name__=='__main__':
    root,reg,maps=map(Path,sys.argv[1:])
    assert sha(reg)=='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
    M,D=(json.loads(p.read_bytes()) for p in (reg,maps))
    fixture()
    market=(load_market("BTCUSDT",root/"crossvenue02"),funding("BTCUSDT",root/"funding_sources"),funding("ETHUSDT",root/"ethfunding_sources"))
    out={h:run(root,h,M[h],D[h],market) for h in REFS}
    print(json.dumps(out,indent=2,allow_nan=False))
