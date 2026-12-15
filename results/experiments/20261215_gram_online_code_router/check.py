import numpy as np,json
N=256;T=514; A=1/32
names=['P','R','equal','share','static','hard','oracle']
def generate(kind,seed):
    rng=np.random.default_rng(seed)
    x=np.zeros((N,T),dtype=bool)
    x[:,:2]=rng.random((N,2))<.5
    start=rng.random(N)<.5
    modes=np.zeros((N,T-2),dtype=bool)
    if kind in (32,2):modes=start[:,None]^((np.arange(T-2)//kind)%2==1)
    if kind=='null':x[:,2:]=rng.random((N,T-2))<.5
    else:
        for i in range(2,T):
            want=np.where(modes[:,i-2],~x[:,i-2],x[:,i-1])
            x[:,i]=want^(rng.random(N)<.2)
    return x,modes
def forecasts(x,modes,null):
    n,t=x.shape; alpha=np.full(n,.5); beta=alpha.copy()
    V=np.empty((len(names),n,t-2))
    E=np.empty((n,t-2))
    for j in range(2,t):
        p=np.where(x[:,j-1],.8,.2)
        r=np.where(~x[:,j-2],.8,.2)
        now=x[:,j]
        V[:,:,j-2]=[p,r,.5*(p+r),p*alpha+r*(1-alpha),p*beta+r*(1-beta),
                    np.where(alpha==.5,.5*(p+r),np.where(alpha>.5,p,r)),
                    np.full(n,.5) if null else np.where(modes[:,j-2],r,p)]
        E[:,j-2]=np.where(modes[:,j-2],1-alpha,alpha)
        # Weight update only after having registered all forecasts above.
        lp=np.where(now,p,1-p);lr=np.where(now,r,1-r)
        share_post=alpha*lp/(alpha*lp+(1-alpha)*lr)
        static_post=beta*lp/(beta*lp+(1-beta)*lr)
        alpha=A+(1-2*A)*share_post
        beta=np.clip(static_post,1e-14,1-1e-14)
    return V,E
out={}
for i,k in enumerate((32,2,'stationary','null')):
    x,z=generate(k,20261215+i)
    P,E=forecasts(x,z,k=='null'); y=x[:,2:][None]
    x2=x.copy(); x2[:,123:]=~x2[:,123:]
    P2,_=forecasts(x2,z,k=='null')
    assert np.array_equal(P[:,:,:122],P2[:,:,:122])  # forecasts through x[:,123]
    sym,_=forecasts(~x,z,k=='null')
    np.testing.assert_allclose(sym,1-P,atol=5e-14,rtol=0)
    loss=-np.log2(np.where(y,P,1-P))
    acc=np.where(np.abs(P-.5)<1e-14,.5,((P>.5)==y).astype(float))
    brier=(P-y)**2
    table={}
    for j,name in enumerate(names):
        dif=(loss[j]-loss[2]).mean(1)
        table[name]=dict(bits=float(loss[j].mean()),accuracy=float(acc[j].mean()),brier=float(brier[j].mean()),
           diff_bits_vs_equal_path_q=np.quantile(dif,[.05,.5,.95]).tolist())
    out[str(k)]=dict(n_predictions=N*(T-2),scores=table)
    if k==32:
        phase=np.arange(T-2)%32
        out[str(k)]['phase']={m:dict(correct_mode_weight=float(E[:,mask].mean()),share_bits=float(loss[3,:,mask].mean()),equal_bits=float(loss[2,:,mask].mean())) for m,mask in [('first8',phase<8),('later24',phase>=8)]}
print(json.dumps(out,indent=2))
