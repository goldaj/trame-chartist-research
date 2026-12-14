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
                    out[t]=float(q[4])
    assert min(out.values())>0
    return out

def features(o,W,market):
    A,B=market
    S=A.keys()&B.keys()
    Q=np.full((len(o),3),np.nan)
    for i,origin in enumerate(o):
        t=int(origin)-3600
        if not all(t-k*3600 in S for k in range(W+25)):continue
        Q[i]=[np.log(A[t]/A[t-W*3600]),np.log(B[t]/B[t-W*3600]),
             np.log(B[t-86400]/B[t-86400-W*3600])]
    return Q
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
    votes=[];active=[];strength=[];used=[];rejected=[]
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
        votes.append(v);active.append(a);used.append(j)
        strength.append(np.where(a,np.minimum(2.,np.abs(delta)/max(1e-8,np.quantile(np.abs(delta[events]),.9))),0.))
    assert len(used)+len(rejected)==len(D)
    V=np.stack(votes); A=np.stack(active); Q=np.stack(strength)
    with np.load(f,allow_pickle=False) as g:y=g['y'].astype(bool)
    dissent=V!=b
    n=dissent.sum(axis=0)
    eligible=n>0
    assert (eligible==np.any(dissent,axis=0)).all() and np.all(~dissent|A)
    Y=y[keep]; base=b[keep]; truth=base==Y
    ww=.5/np.bincount(Y.astype(int),minlength=2)[Y.astype(int)]
    n0=n[eligible&warm].shape[0]
    wt=.5/np.bincount(y[warm].astype(int),minlength=2)[y[eligible&warm].astype(int)]
    wt=wt/wt.mean()
    w=.5/np.bincount(Y.astype(int),minlength=2)[Y.astype(int)]
    g=np.unique(o[keep].astype("datetime64[s]").astype("datetime64[D]" if h=="H" else "datetime64[M]"),return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def assess(flip):
        assert np.all(~flip|eligible)
        d=((b[keep]^flip[keep])==Y).astype(int)-truth.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
        return dict(ba=float(w@truth+w@d),changes=int((d!=0).sum()),repairs=int((d>0).sum()),
            harms=int((d<0).sum()),ci=np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist())
    out=dict(n=len(Y),train_support=int(warm.sum()),train_eligible=n0,experts=used,excluded=rejected,ref=float(w@truth),
             oracle=float(w@(truth|eligible[keep])),fit={})
    qm=Q*dissent
    X=np.column_stack([b,np.abs(B-p),A.sum(axis=0),n,qm.sum(axis=0)/np.maximum(n,1),qm.max(axis=0)])
    out['majority']=assess(n*2>len(V)+1)
    out['strength_vote']=assess((A.sum(axis=0)>=2)&(qm.sum(axis=0)>(Q*(~dissent)).sum(axis=0)))
    bq, gold, lag=market_q.T
    configs={'dissent':X,'btc':np.column_stack([X,bq]),'gold':np.column_stack([X,bq,gold]),
             'gold_delay':np.column_stack([X,bq,lag]),'gold_relative':np.column_stack([X,bq,bq-gold])}
    for title,F in configs.items():
        mod=make_pipeline(StandardScaler(),LogisticRegression(C=1.,max_iter=1000))
        fit=eligible&warm
        mod.fit(F[fit],(b!=y)[fit],logisticregression__sample_weight=wt)
        flip=np.zeros(len(y),dtype=bool)
        ix=eligible&keep
        flip[ix]=mod.predict_proba(F[ix])[:,1]>.5
        a=assess(flip)
        e=np.where(dissent[:,ix],Q[:,ix],-1.)
        sel=np.argmax(e,axis=0)[flip[ix]]
        a['chosen_experts']={i:int(v) for i,v in zip(used,np.bincount(sel,minlength=len(used)))}
        out['fit'][title]=a
    return out

if __name__=='__main__':
    root,reg,maps=map(Path,sys.argv[1:])
    assert sha(reg)=='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
    M,D=(json.loads(p.read_bytes()) for p in (reg,maps))
    market=(load_market("BTCUSDT",root/"crossvenue02"),load_market("PAXGUSDT",root/"gold803/source"))
    print(json.dumps({h:run(root,h,M[h],D[h],market) for h in REFS},indent=2,allow_nan=False))
