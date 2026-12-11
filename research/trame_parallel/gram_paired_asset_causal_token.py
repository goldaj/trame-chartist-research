"""Shared causal BTC/second-asset token at a common sequence of closes."""
import json,numpy as np

def align(t,x,origins,step):
    grid=origins[:,None]-step*np.arange(31,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    a=x[j];valid=(t[j]==grid).all(1)&np.isfinite(a).all(1)&(a>0).all(1)
    return np.where(valid[:,None],a,1.),valid

def pack(a,b):
    X=np.diff(np.log(a),axis=1);Y=np.diff(np.log(b),axis=1)
    A=np.c_[X[:,-2],X[:,-1]];B=np.c_[Y[:,-2],Y[:,-1]]
    s=lambda j:np.c_[np.median(np.abs(j[:,-26:-2]),axis=1),np.median(np.abs(j[:,-25:-1]),axis=1)]
    S,T=s(X),s(Y); valid=(S>1e-12).all(1)&(T>1e-12).all(1)
    normA=A/np.where(S>1e-12,S,1)
    normB=B/np.where(T>1e-12,T,1)
    raw=A-B;rel=normA-normB
    sign=lambda x:np.where(np.abs(x)>1e-10,np.sign(x),0)
    ss,tt,rr,nn=map(sign,(A,B,raw,rel));aligned=(ss==tt).all(1)&(ss[:,0]==ss[:,1])&(ss[:,0]!=0)
    rawflip=rr[:,0]*rr[:,1]<0; normflip=nn[:,0]*nn[:,1]<0
    stable=(nn[:,0]==nn[:,1])&(nn[:,1]!=0)
    close=valid&rawflip&aligned&stable
    context=lambda z,u:np.c_[z[:,-1],z[:,-3:].sum(1),z[:,-7:].sum(1),u[:,1],np.clip(z[:,-1]/np.where(u[:,1]>1e-12,u[:,1],1),-8,8)]
    ca,cb=context(X,S),context(Y,T)
    rr=np.c_[raw[:,1],np.clip(rel[:,1],-8,8),sign(raw[:,1]),sign(rel[:,1]),rawflip,aligned,normflip]
    # The raw log ratio is exactly the difference of the two log returns.
    ratio_delta=np.diff(np.log(a)-np.log(b),axis=1)
    np.testing.assert_allclose(ratio_delta,X-Y,atol=3e-15,rtol=0.)
    return dict(first=ca,second=cb,add=np.c_[ca,cb],ratio=rr[:,:1],joint=np.c_[ca,cb,rr],
        shape=np.c_[ca,cb,rr,close,close*sign(raw[:,1]),close*nn[:,1]]),valid,close
def fixture():
    x=np.array([.01]*29+[.02,.02]);y=np.array([.02]*29+[.03,.01])
    a=np.exp(np.r_[0,np.cumsum(x)])[None,:];b=np.exp(np.r_[0,np.cumsum(y)])[None,:]
    u,v,z=pack(a,b);assert v[0] and z[0]
    p,q,r=pack(a*8,b*32);assert q[0] and r[0]
    np.testing.assert_allclose(u["shape"],p["shape"],atol=2e-13,rtol=0)
    _,valid,_=pack(np.ones_like(a),b);assert not valid[0]
    t=np.arange(100)*3600;p0=np.exp(np.arange(100)*.001)
    ma,va=align(t,p0,np.array([40,42])*3600,3600);assert va.all()
    good=t!=10*3600;_,vx=align(t[good],p0[good],np.array([40,42])*3600,3600)
    assert vx.tolist()==[False,True]
    return dict(relative_flip=True,quote_currency_scale_invariant=True,zero_scale_missing=True,reject_missing_closes=True,n_observations=32)
if __name__=="__main__":print(json.dumps(fixture(),sort_keys=True,indent=2))
