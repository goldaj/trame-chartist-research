"""Use: python check.py PATH_TO_PREQUENTIAL_CHECK, from the frozen data root."""
from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
BLOB='10c6180e85ec6d893f128f902da9568d4825835b'
MODES=('frozen','constant','decaying')

def probabilities(z):
    z=z-np.max(z,axis=-1,keepdims=True)
    s=np.exp(np.clip(z,-700,0))
    return s/s.sum(axis=-1,keepdims=True)

def initial(X,Y):
    W=np.zeros((X.shape[1],4));K=np.eye(4)[Y]
    for _ in range(100):
        p=probabilities(X@W)
        W-=.25*((X.T@(p-K))/len(X)+.01*W)
    return W

def online(t,h,X,y,W,test,valid,mode):
    sel=np.flatnonzero(test)
    out=np.full((len(t),4),.25);W=W.copy();ptr=0;n=0
    for i,j in enumerate(sel):
        if mode!='frozen':
            while ptr<i and t[sel[ptr]]<=t[j]-h:
                k=sel[ptr];ptr+=1
                assert k<j and t[k]<=t[j]-h
                if not valid[k]:continue
                rate=.01/(np.sqrt(1+n/256) if mode=='decaying' else 1)
                p=probabilities(X[k]@W);p[y[k]]-=1
                W-=rate*(np.outer(X[k],p)+.01*W);n+=1
        if valid[j]:out[j]=probabilities(X[j]@W)
    np.testing.assert_allclose(out.sum(1),1)
    return out,n

def selftest():
    t=np.arange(12);x=np.c_[np.ones(12),t/10]; toks=(t%4)
    train=t<5; test=t>=6; ok=np.ones(len(t),bool);W=initial(x[train],toks[train])
    y=toks.copy();y[8]=(y[8]+1)%4
    for m in MODES:
        f,n=online(t,1,x,toks,W,test,ok,m)
        g,_=online(t,1,x,y,W,test,ok,m)
        np.testing.assert_array_equal(f[:9],g[:9])
        if m!='frozen':assert np.any(f[9:]!=g[9:]) and n==5
        else:assert np.array_equal(f,g) and n==0

def evaluate(ns,which,c,a):
    t,h,y,q,p,test,ok,trn,F,amp,ao=ns['load_all'](which,c,a)
    cap=float(np.median(amp[trn&ao])); to=2*y.astype(int)+(amp>cap).astype(int)
    j,seen=ns['exact'](t,t-h)
    valid=seen&ao[j]&ao&ok
    assert np.all(t[j[valid]]==t[valid]-h)
    ctx=np.eye(4)[to[j]]
    fn={'H1':('recurrence','motion'),'D1':('intervals','signed_volume')}[which]
    R={}
    for name in fn:
        raw=F[name];train=trn&valid
        V=raw[train];s=np.maximum(V.std(0),1e-8)
        X=np.c_[np.ones(len(t)),np.clip((raw-V.mean(0))/s,-4,4),ctx]
        W=initial(X[train],to[train])
        S={m:online(t,h,X,to,W,test,valid,m) for m in MODES}
        S['prior_counts']=(np.broadcast_to((np.bincount(to[train],minlength=4)+1)/(sum(train)+4),(len(t),4)),0)
        out={}
        for label in ('union',2020,2021):
            m=test if label=='union' else test&(t.astype('datetime64[s]').astype('datetime64[Y]')==np.datetime64(str(label),'Y'))
            assert ao[m].all()
            x=to[m];yy=y[m];index=np.arange(len(x))
            period=t[m].astype('datetime64[s]').astype('datetime64[M]')
            masks=np.asarray([period==k for k in np.unique(period)])
            J=np.random.default_rng(20261215).integers(len(masks),size=(2000,len(masks)))
            den=masks.sum(1)[J].sum(1)
            f=S['frozen'][0][m]; fcls=f.argmax(1); fhit=fcls==x
            fl=-np.log(f[index,x]);O={}
            for mode,(pp,_) in S.items():
                z=pp[m]; cls=z.argmax(1); hits=cls==x
                ll=-np.log(z[index,x]); delta=hits.astype(int)-fhit; dl=fl-ll
                ba=(z[:,2:].sum(1)>.5)==yy
                boot=lambda v: np.quantile((masks@v)[J].sum(1)/den,[.025,.975]).tolist()
                O[mode]=dict(top1=float(hits.mean()),logloss=float(ll.mean()),argmax_changes=int(sum(cls!=fcls)),
                    repair=int(sum(delta>0)),harm=int(sum(delta<0)),logloss_gain_ci=boot(dl),
                    top1_diff_points_ci=boot(100*delta),grouped_direction_ba=float((ba[yy].mean()+ba[~yy].mean())*.5))
            out[str(label)]=dict(n=len(x),valid=int(sum(valid&m)),scores=O)
        R[name]=dict(initial_train=int(sum(train)),updated={k:int(n) for k,(v,n) in S.items()},eval=out)
    return R

def main():
    selftest()
    p=Path(sys.argv[1]);s=p.read_bytes()
    assert sha1(f'blob {len(s)}\0'.encode()+s).hexdigest()==BLOB
    ns={'__name__':'__replay__'};exec(compile(s,str(p),'exec'),ns)
    c,a=ns['read']('H1',Path('input'),3600)
    keep=c<ns['END'];c,a=c[keep],a[keep]
    assert sha256(c.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()==ns['PIN']
    print(json.dumps({k:evaluate(ns,k,c,a) for k in ('H1','D1')},indent=2))
if __name__=='__main__':main()
