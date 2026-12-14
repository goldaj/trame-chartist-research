from pathlib import Path
import numpy as np,csv,gzip,datetime as dt,json,hashlib
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
SH={
 2013:'432471ba212041fedae0edeceffc18b71eb3cdfd60b2a75a59dd92a2de2e3b60',
 2014:'73050e76f337b5dcb6f9580cc02be81847198a2e34a22e94128cbe42ffcbf6e0',
 2015:'e5b3cc33ea278777052e7ca405eb7d937571df40dd48fe9fd2ae46e69699b8c3',
 2016:'c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335',
 2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',
 2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
def lex(X):
    assert X.ndim==2 and X.shape[1]==23
    P=np.cumsum(X,axis=1)
    Q=np.column_stack([np.zeros(len(P)),P])
    high=np.maximum.accumulate(Q,axis=1)[:,:-1]
    low=np.minimum.accumulate(Q,axis=1)[:,:-1]
    S=(P>high).astype(int)-(P<low).astype(int)
    out=[]
    for row in S:
        W=row[row!=0]
        out.append([(W>0).sum(),(W<0).sum(),(W[1:]!=W[:-1]).sum(),W[0]*W[-1] if len(W) else 0])
    return np.array(out)

def fixture():
    X=np.zeros((2,23))
    X[0,:4]=[1,1,-3,-1]
    X[1,:4]=[1,-2,3,-4]
    A=lex(X)
    assert np.array_equal(A[:,:2],[[2,2],[2,2]])
    assert np.array_equal(A[:,2],[1,3])
    assert np.array_equal(lex(4*X),A)
    assert np.array_equal(lex(np.c_[X,np.ones(len(X))][:,:23]),A)

def year(yr):
    f=Path(f'input/BTCUSD_bitstamp_1min_{yr}.csv.gz')
    assert hashlib.sha256(f.read_bytes()).hexdigest()==SH[yr]
    lo=dt.datetime(yr,1,1,tzinfo=dt.timezone.utc)
    nd=(dt.datetime(yr+1,1,1,tzinfo=dt.timezone.utc)-lo).days
    M=np.full((nd*1440,5),np.nan)
    with gzip.open(f,'rt') as h:
        for x in csv.DictReader(h):
            t=dt.datetime.fromisoformat(x['datetime_utc'])
            assert t.year==yr and t.second==0 and t.utcoffset()==dt.timedelta(0)
            i=int((t-lo).total_seconds())//60
            if i==len(M)-1:continue
            assert np.isnan(M[i,0]);M[i]=[float(x[s]) for s in ('open','high','low','close','volume')]
    M=M.reshape(nd,1440,5)
    X=M[:-1,:1380]
    labels=M[:,-1,3]
    good=np.isfinite(X).all(axis=(1,2))&np.isfinite(labels[:-1])&np.isfinite(labels[1:])
    X=X[good]
    t=int(lo.timestamp())+(1+np.flatnonzero(good))*86400
    y=(labels[1:]>labels[:-1])[good]
    H=X.reshape(-1,23,60,5)
    R=np.log(H[:,:,-1,3]/H[:,:,0,0])
    prices=np.stack([R.sum(axis=1),(R**2).sum(axis=1),(R>0).mean(axis=1)],axis=1)
    return t,y,np.column_stack([prices,lex(R)])

def run():
    fixture()
    data={y:year(y) for y in (2013,2014,2015,2016,2020,2021)}
    M=[np.concatenate([data[z][k] for z in (2020,2021)]) for k in range(3)]
    p=Path('daily39/private_predictions.npz')
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(p,allow_pickle=False) as D:
        t=D['t'].astype('int64')
        assert len(t)==1826 and t.max()<1640995200 and np.all(t%86400==0)
        o=t-86400;twin=D['additive'];q=D['prior'];y=D['y'].astype(bool)
    Z,k,j=np.intersect1d(M[0],o,return_indices=True)
    label=y[j]
    assert np.array_equal(label,M[1][k]) and Z.max()+86400<1640995200
    bench=(twin[j]>q[j])==label
    _,g=np.unique(Z.astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    W=np.stack([np.bincount(g,weights=(label==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(W.shape[1],size=(2048,W.shape[1]))
    def ba(hit):return float(np.mean([hit[label==s].mean() for s in (False,True)]))
    def delta(hit,ref):
        v=hit.astype(int)-ref.astype(int)
        sums=np.stack([np.bincount(g,weights=v*(label==s)) for s in (False,True)])
        return np.quantile(.5*(sums[:,boot].sum(axis=-1)/W[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist()
    from scipy.special import expit
    from scipy.stats import spearmanr
    out=dict(n=len(j),twin=ba(bench),arms={})
    X=np.concatenate([data[a][2] for a in range(2013,2017)])
    Y=np.concatenate([data[a][1] for a in range(2013,2017)])
    tx,ty,txx=data[2016]
    assert all(data[a][0].max()+86400<1483228800 for a in range(2013,2017))
    w=.5/np.bincount(ty.astype(int))[ty.astype(int)]
    for name,c in [('price',[0,1,2]),('quantities',[0,1,2,3,4]),('syntax',[0,1,2,3,4,5,6])]:
        long=make_pipeline(StandardScaler(),LogisticRegression(C=1.,class_weight='balanced',max_iter=1000))
        recent=make_pipeline(StandardScaler(),LogisticRegression(C=1.,class_weight='balanced',max_iter=1000))
        long.fit(X[:,c],Y);recent.fit(txx[:,c],ty)
        L=long.decision_function(M[2][k][:,c]); R=recent.decision_function(M[2][k][:,c])
        cal=long.decision_function(txx[:,c])
        lo=-100.;hi=100.
        assert w@expit(cal+lo)<.5<w@expit(cal+hi)
        for rep in range(64):
            mid=(lo+hi)/2
            if w@expit(cal+mid)>.5:hi=mid
            else:lo=mid
        shift=(lo+hi)/2
        assert abs(float(w@expit(cal+shift)-.5))<1e-12
        G=L+shift
        assert np.array_equal(np.argsort(L,kind='stable'),np.argsort(G,kind='stable'))
        ref=(L>0)==label
        z=dict(shift=shift,spearman_long_recent=float(spearmanr(L,R).statistic))
        for sub,v in [('long',L),('long_offset',G),('recent',R)]:
            hit=(v>0)==label
            z[sub]=dict(ba=ba(hit),brier=float(np.square(expit(v)-label).mean()),
                        fraction_up=float((v>0).mean()),changed_vs_long=int((hit!=ref).sum()),
                        ci_vs_twin=delta(hit,bench),ci_vs_long=delta(hit,ref))
        out['arms'][name]=z
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2,allow_nan=False))
