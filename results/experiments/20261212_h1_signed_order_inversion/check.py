from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar.wickchoir import read
END=1640995200
H=3600
PAIR=np.triu_indices(8,1)
def ba(y,hit):return 50*(hit[y].mean()+hit[~y].mean())
def ci(y,d,t):
    m=t.astype('datetime64[s]').astype('datetime64[M]')
    a=np.array([[((m==j)&y).sum(),((m==j)&~y).sum(),d[(m==j)&y].sum(),d[(m==j)&~y].sum()] for j in np.unique(m)])
    s=a[np.random.default_rng(20261212).integers(len(a),size=(2000,len(a)))].sum(1)
    return list(np.quantile(50*(s[:,2]/s[:,0]+s[:,3]/s[:,1]),[.025,.975]))
def get(x):
    a=x[:,PAIR[0]];b=x[:,PAIR[1]]
    opposite=(a*b<0);z=np.sign(b)*opposite
    den=opposite.sum(1)
    valid=den>0
    simple=z.sum(1)/np.maximum(den,1)
    w=np.minimum(abs(a),abs(b));wden=(w*opposite).sum(1)
    weighted=(w*z).sum(1)/np.where(valid,wden,1)
    balance=x.sum(1)/np.maximum(abs(x).sum(1),1e-12)
    return np.c_[simple,weighted-simple,balance,valid]
def compute(t,a,u):
    k=u[:,None]-np.arange(8,-1,-1)*H
    i=np.clip(np.searchsorted(t,k),0,len(t)-1)
    ok=(t[i]==k).all(1)
    x=np.diff(np.log(a[i,3]))
    return x,ok
def run():
    x=np.array([[-1,-3,1,3,0,0,0,0],[-3,1,-1,3,0,0,0,0]],float)
    assert np.array_equal(np.sort(x[0]),np.sort(x[1])) and get(x)[0,1]!=get(x)[1,1]
    c,a=read('H1',Path('input'),H);z=c<END;c,a=c[z],a[z]
    assert sha256(c.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    p=Path('exotic54/private_predictions.npz')
    assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(p) as n:t,y,q,pr=[n[k] for k in ('t','y','cut','prior')]
    assert np.all(t<END)
    x,b=compute(c,a,t-H);old,b0=compute(c,a,t-25*H)
    m=np.searchsorted(c,t[:25]); assert len(m)>0
    assert np.array_equal(c[m],t[:25])
    for j in range(25):
        a1=a.copy();a1[m[j],3]*=7
        xx,_=compute(c,a1,t[j:j+1]-H)
        np.testing.assert_array_equal(xx,x[j:j+1])
    U=get(x);R=get(np.roll(x,4,axis=1));L=get(old)
    ok=b&b0
    d={'cut':q.copy()}
    for key,v in [('ordered',U[:,[0,1,3]]),('no_weights_order',U[:,[0,2,3]]),('rotation',np.c_[U[:,0],R[:,1],U[:,3]]),('lag_hours',L[:,[0,1,3]])]:
        out=q.copy()
        for year in range(2017,2022):
            lo=int(np.datetime64(str(year),'s').astype(int));hi=int(np.datetime64(str(year+1),'s').astype(int))
            tr=(t<lo-20*86400)&ok;te=(lo<=t)&(t<hi)&ok
            if not tr.any():
                assert year==2017
                continue
            u=v[tr].mean(0);sd=np.maximum(v[tr].std(0),1e-8)
            A=(v[tr]-u)/sd
            beta=np.linalg.solve(A.T@A/len(A)+.1*np.eye(3),A.T@(y[tr]-q[tr])/len(A))
            out[te]=np.clip(q[te]+.25*((v[te]-u)/sd)@beta,0,1)
        assert np.isfinite(out).all()
        d[key]=out
    for year in (2017,2018):
        ev=t>=int(np.datetime64(str(year),'s').astype(int))
        print('sample',year,ev.sum(),(ev&ok).sum(),'fixture',get(np.array([[-1,-3,1,3,0,0,0,0],[-3,1,-1,3,0,0,0,0]]))[:,1], 'rotation differences',((U[:,1]!=R[:,1])&ev&ok).sum())
        ye=y[ev];base=(q[ev]>=pr[ev])==ye
        for k,o in d.items():
            p=o[ev];hit=(p>=pr[ev])==ye;a=hit.astype(int)-base
            print(k,ba(ye,hit),np.mean((p-ye)**2),int((a==1).sum()),int((a==-1).sum()),ci(ye,a,t[ev]))
if __name__=='__main__':run()
