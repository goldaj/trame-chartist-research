from pathlib import Path
from hashlib import sha256
import json
from zipfile import ZipFile
from research.token_grammar import triscope as tr
import io,csv
import numpy as np
from research.token_grammar.wickchoir import read
H=3600
def stamp(y):return int(np.datetime64(str(y),'s').astype(int))
def release(folder):
    files=sorted(folder.glob("ETHBTC-1h-202[01]-*.zip.CHECKSUM"));assert len(files)==24
    assert sha256(b''.join(p.read_bytes() for p in files)).hexdigest()=="bfde2dc009fd0e9b4b305abb10094818c52aa548347160ee8a13bb14c870047f"
    T=[];X=[]; rejected=0
    for p in files:
        want,name=p.read_text().split();z=folder/name
        assert p.name==z.name+".CHECKSUM" and sha256(z.read_bytes()).hexdigest()==want
        with ZipFile(z) as f:
            names=f.namelist();assert len(names)==1 and names[0].endswith(".csv")
            for row in csv.reader(io.StringIO(f.read(names[0]).decode('ascii'))):
                a,b=int(row[0]),int(row[6])
                assert 1577836800000<=a<1640995200000 and a%3600000==0
                if b!=a+3599999:
                    rejected+=1; continue
                t=(b+1)//1000; v=float(row[4])
                if t<tr.END:
                    assert v>0 and np.isfinite(v)
                    T.append(t);X.append(np.log(v))
    T=np.array(T);assert np.all(np.diff(T)>0)
    return T,np.array(X),rejected
def get(t,x,points):
    j=np.minimum(np.searchsorted(t,points),len(t)-1)
    return x[j],(t[j]==points).all(1)
def run(Z):
    dr=np.sign(np.diff(Z[:,18:],axis=1))
    sign=dr[:,-1]; l=np.cumprod((dr[:,::-1]==sign[:,None])&(sign[:,None]!=0),axis=1).sum(1)
    return sign,l
def token(z,sign,l,lag):
    i=np.arange(len(z));end=30-lag
    v=z[:,end]-z[i,end-l]
    prior=z[i,end-l]-z[i,end-2*l]
    return np.c_[sign,l/12,v,v-prior]
def ba(y,hit):return 50*(hit[y].mean()+hit[~y].mean())
def ci(y,d,t):
    m=t.astype('datetime64[s]').astype('datetime64[M]')
    a=np.array([[((m==j)&y).sum(),((m==j)&~y).sum(),d[(m==j)&y].sum(),d[(m==j)&~y].sum()] for j in np.unique(m)])
    s=a[np.random.default_rng(20261212).integers(len(a),size=(2000,len(a)))].sum(1)
    return list(np.quantile(50*(s[:,2]/s[:,0]+s[:,3]/s[:,1]),[.025,.975]))
def go():
    x=np.arange(31,dtype=float)[None,:];x[0,25]=99
    sign,l=run(x);assert l[0]==4 and sign[0]==1
    assert token(np.arange(31,dtype=float)[None,:],sign,l,6)[0,2]==4
    c,a=read('H1',Path('input'),H)
    mask=c<stamp(2022); c,a=c[mask],a[mask]
    assert c.max()<stamp(2022)
    s=sha256(c.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert s=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    f=Path('exotic54/private_predictions.npz'); h=sha256(f.read_bytes()).hexdigest()
    assert h=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(f) as p:t,y,q,pr=[p[k] for k in ('t','y','cut','prior')]
    y=y.astype(bool); sel=t>=stamp(2017);t,y,q,pr=t[sel],y[sel],q[sel],pr[sel]
    assert len(t)==43800 and t.max()<stamp(2022)
    w=t[:,None]-H*np.arange(32,1,-1);assert np.all(w<t[:,None]-H)
    rt,rx,rejected=release(Path('ethphase_sources'))
    g,B=get(c,np.log(a[:,3]),w);e,E=get(rt,rx,w)
    sign,L=run(g);ok=B&E&(L>0)
    for k in np.flatnonzero(ok)[:16]:
        end=np.searchsorted(rt,t[k]-H)
        rr,o=get(rt[:end],rx[:end],w[k:k+1]);assert o[0]
        np.testing.assert_array_equal(e[k:k+1],rr)
    base=q>pr
    out=dict(semantic_sha256=s,cut_sha256=h,archive_rejected_close=rejected,results={})
    F={'ETH_court':token(e,sign,L,0),'ETH_fixe':token(e,sign,np.full(len(t),4),0),
       'ETH_retarde':token(e,sign,L,6),'BTC_local':token(g,sign,L,0)}
    for k,lo,hi in [('2020H2',int(np.datetime64('2020-07-01','s').astype(int)),stamp(2021)),('2021',stamp(2021),stamp(2022))]:
        mon=(t>=lo)&(t<hi);trn=ok&(t<lo-H)
        item=dict(train=int(trn.sum()),monitor=int(mon.sum()),monitor_active=int((mon&ok).sum()),
                  median_run=float(np.median(L[mon&ok])),scores={})
        for m,v in [('CUT',None),*F.items()]:
            p=q.copy();ev=mon&ok
            if v is not None:
                u=v[trn].mean(0);sd=np.maximum(v[trn].std(0),1e-10)
                U=(v[trn]-u)/sd
                b=np.linalg.solve(U.T@U/len(U)+.1*np.eye(U.shape[1]),U.T@(y[trn]-q[trn])/len(U))
                p[ev]=np.clip(q[ev]+.5*((v[ev]-u)/sd)@b,0,1)
            pred=p>pr;hit=pred==y;d=hit.astype(int)-(base==y)
            if m=='ETH_court':primary=hit.copy()
            item['scores'][m]=dict(ba=ba(y[mon],hit[mon]),brier=float(np.mean((p[mon]-y[mon])**2)),
                 repairs=int((d[mon]==1).sum()),harms=int((d[mon]==-1).sum()),ci=ci(y[mon],d[mon],t[mon]),
                 primary_disagreements=int(sum((hit!=primary)&mon)) if m!='CUT' else None)
        out['results'][k]=item
    print(json.dumps(out,indent=2))
if __name__=='__main__':go()
