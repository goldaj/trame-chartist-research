"""Replay the frozen 38 heads; absolute BA bounds on all 304 cases.
Usage: python absolute_bounds.py six admitted roots. No new model."""
from run import *
def absolute(roots):
    ts,d,trim=read(roots)
    stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7);Y=(d[:,ix+1,0]>d[:,ix,0]).astype(int)
    out=[]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        K=np.array([feat(d,i,g) for i in ix]);y=Y[g]
        pred=np.stack([(fit(K[tr,j],y[tr],k)[K[:,j]]>.5).astype(int) for j,k in enumerate(SIZES)])
        for j,(lo,hi) in enumerate([(2019,2020),(2020,2022)]):
            te=(T>=stamp(lo))&(T<stamp(hi));y2=y[te];n=len(y2);ok=(pred[:,te]==y2).astype(int)
            rng=np.random.default_rng(20261229+g*2+j);bi=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            qy=y2[bi];n0=(qy==0).sum(axis=1);n1=(qy==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
            res=[]
            for h,name in enumerate(NAMES):
                v=ok[h][bi];bt=.5*((v*(qy==0)).sum(axis=1)/n0+(v*(qy==1)).sum(axis=1)/n1)
                res.append(dict(name=name,ba=float(BA(ok[h],y2)),lower=float(np.sort(bt)[50])))
            out.append(dict(asset=asset,lo=lo,hi=hi,n=n,results=res))
    return dict(train=int(tr.sum()),hashes=HASHES,windows=out)
if __name__=="__main__":print(json.dumps(absolute(sys.argv[1:]),sort_keys=True,indent=2))
