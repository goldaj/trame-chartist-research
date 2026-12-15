import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='bc14317935ac9e0b9ce68766696c888f4fa1644ee569e0075f077567452f1a70'
exec(compile(raw.decode().split('\ndef stats(',1)[0],str(src),'exec'))
def choices(o,t,y,M,L,delay=0):
    out=np.zeros(len(y),dtype=int)
    c=np.cumsum(np.vstack([np.zeros((1,1+M.shape[1])),np.c_[y,(M==y[:,None])&y[:,None]]]),axis=0)
    d=np.cumsum(np.vstack([np.zeros((1,M.shape[1])),(M==y[:,None])&~y[:,None]]),axis=0)
    R=np.searchsorted(t,o-delay*3600,side='right');B=np.searchsorted(t,o-(L+delay)*3600,side='right')
    assert np.all(R<=np.arange(len(y)))
    for i,(l,r) in enumerate(zip(B,R)):
        up=c[r,0]-c[l,0];down=r-l-up
        if r-l!=L or min(up,down)==0:continue
        score=(c[r,1:]-c[l,1:])*down+(d[r]-d[l])*up
        if score[0]==score.max():continue
        out[i]=score.argmax()
    return out
M=np.c_[b,Q,*[arms[k] for k in ('age','btc','cross','delayed')]]
warm=o<1612137600; assert warm.sum()==744
_,idx=np.unique(M[warm].T,axis=0,return_index=True);M=M[:,sorted(idx)]
assert np.array_equal(M[:,0],b)
m=~warm;trend={}
for k,L,lag in [('w7',168,0),('w30',720,0),('stale30',720,168)]:
    z=choices(o,t,y,M,L,lag)
    u=5500
    z0=choices(o,t,np.r_[y[:u],~y[u:]],M,L,lag)
    np.testing.assert_equal(z[:u+1],z0[:u+1])
    trend[k]=z
R={k:M[np.arange(len(y)),i] for k,i in trend.items()}
Qm=M.sum(1)
R.update(CUT=b,majority=np.where(Qm*2==M.shape[1],b,Qm*2>M.shape[1]))
Y=y[m];B=b[m]==Y
_,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
D={}
for k,v in R.items():
    h=v[m]==Y;diff=h.astype(int)-B.astype(int)
    num=np.stack([np.bincount(g,weights=diff*Y),np.bincount(g,weights=diff*~Y)],1)
    D[k]=dict(ba=float((h[Y].mean()+h[~Y].mean())/2),fix=int(sum(diff==1)),harm=int(sum(diff==-1)),ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    if k in trend:
        v=trend[k][m];D[k].update(switches=int(sum(np.diff(v)!=0)),out_of_cut=int(sum(v!=0)),experts=int(len(set(v))))
print(json.dumps(dict(n=int(sum(m)),n_experts=M.shape[1],scores=D),indent=2))
