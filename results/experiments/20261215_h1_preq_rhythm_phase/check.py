from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def stamp(y):
    return int(np.datetime64(str(y),'s').astype('int64'))
def norm(M):
    M=M.reshape(2,2)
    return (M/M.sum(1,keepdims=True)).reshape(4)
def rotate(i,k):
    return ((i<<k)|(i>>(8-k)))&255
MOTIF=np.array([min(rotate(i,k) for k in range(8)) for i in range(256)])
assert len(np.unique(MOTIF))==36

def counts(t,h,codes,target,mtrain,mtest):
    root=np.ones(4); motif=np.zeros((256,4)); raw=np.zeros((256,4))
    use=np.flatnonzero(mtest)
    P={k:np.empty((len(use),4)) for k in ('global','motif','chronological','phase_motif')}
    def update(j):
        a,b=codes[j],target[j]; root[b]+=1; motif[MOTIF[a],b]+=1; raw[a,b]+=1
    for j in np.flatnonzero(mtrain):update(j)
    ptr=0
    for i,j in enumerate(use):
        while ptr<i and t[use[ptr]]<=t[j]-h:
            k=use[ptr];ptr+=1
            assert k<j
            update(k)
        a=codes[j];G=norm(root)
        V=norm(motif[MOTIF[a]]+8*G)
        P['global'][i]=G
        P['motif'][i]=V
        P['chronological'][i]=norm(raw[a]+8*G)
        P['phase_motif'][i]=norm(raw[a]+8*V)
    return P,ptr

def selftest():
    t=np.arange(100); code=t%256; target=t%4
    m=t<45;n=t>=50
    A,c=counts(t,1,code,target,m,n)
    alt=target.copy();alt[80]=(target[80]+1)%4
    B,d=counts(t,1,code,alt,m,n)
    assert c==d==49
    for a,b in zip(A.values(),B.values()):
        np.testing.assert_array_equal(a[:31],b[:31])
        assert np.any(a[31:]!=b[31:])

def experiment(ns,c,a):
    t,h,y,q,p,test,ok,train,F,amp,ao=ns['load_all']('H1',c,a)
    train=train&(t>=ns['LOW'])&(t<ns['START']-h)
    cap=float(np.median(amp[train&ao])); to=2*y.astype(int)+(amp>cap).astype(int)
    prev,seen=ns['exact'](t,t[:,None]-h*np.arange(8,0,-1))
    valid=seen.all(1)&ao[prev].all(1)&ao&ok
    raw=y[prev].astype(int)@(1<<np.arange(7,-1,-1))
    assert np.all(t[prev[valid]]==t[valid,None]-h*np.arange(8,0,-1))
    use=test&valid
    C,n=counts(t,h,raw,to,train&valid,use)
    Q=np.clip(q[use],1e-8,1-1e-8); pp=p[use]
    yy=y[use]; tt=to[use]; ii=np.arange(len(tt))
    b=t[use].astype('datetime64[s]').astype('datetime64[M]')
    I=np.asarray([b==j for j in np.unique(b)])
    J=np.random.default_rng(20261215).integers(len(I),size=(2000,len(I)))
    denom=I.sum(1)[J].sum(1)
    ci=lambda delta:np.quantile((I@delta)[J].sum(1)/denom,[.025,.975]).tolist()
    results={};hit={};loss={}
    cut=(q[use]>pp)==yy
    for name,P in C.items():
        R=(P.reshape(-1,2,2)*np.c_[1-Q,Q][:,:,None]).reshape(-1,4)
        np.testing.assert_allclose(R[:,2:].sum(1),Q)
        hit[name]=(R.argmax(1)==tt).astype(int)
        loss[name]=-np.log(R[ii,tt])
        results[name]=dict(top1=float(hit[name].mean()),logloss=float(loss[name].mean()))
    d=100*(hit['phase_motif']-hit['chronological']);l=loss['chronological']-loss['phase_motif']
    results['phase_minus_chronological']=dict(delta_points=float(d.mean()),top1_ci=ci(d),gain=float(l.mean()),loss_ci=ci(l))
    return dict(n_possible=int((test&ao).sum()),n=int(use.sum()),updates=n,
                cut_ba=float(50*(cut[yy].mean()+cut[~yy].mean())),results=results)

def main():
    selftest()
    f=Path(sys.argv[1]).read_bytes()
    assert sha1(f'blob {len(f)}\0'.encode()+f).hexdigest()=='10c6180e85ec6d893f128f902da9568d4825835b'
    out={}
    ns={'__name__':'__research__'};exec(f,ns)
    c,a=ns['read']('H1',Path('input'),3600)
    assert np.all(c<=stamp(2022))
    k=c<stamp(2022);c,a=c[k],a[k]
    assert sha256(c.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()==ns['PIN']
    for start in (2018,2020):
        w={'__name__':'__research__'};exec(f,w)
        w.update(START=stamp(start),END=stamp(start+2),LOW=stamp(start-1))
        k=c<w['END']
        out[str(start)]=experiment(w,c[k],a[k])
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
