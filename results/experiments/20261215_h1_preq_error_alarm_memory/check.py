from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def stamp(y):
    return int(np.datetime64(str(y),'s').astype('int64'))
def update(f,s,e):
    return f+(e-f)/32,s+(e-s)/256
def fixture():
    f=s=0.
    for _ in range(60): f,s=update(f,s,0.8)
    assert abs(f-s)>.12
def states(t,h,k,y,q,train,test,eligible):
    F=np.zeros(6);S=np.zeros(6); frozen=np.zeros(6)
    I=np.flatnonzero(train)
    for i in I:
        x=k[i]; F[x],S[x]=update(F[x],S[x],int(y[i])-q[i])
    frozen[:]=S
    J=np.flatnonzero(test); ready=0; out=[]; alerts=[]
    assert t[I].max()<=t[J].min()-2*h
    for j in J:
        while ready<len(J) and t[J[ready]]<=t[j]-2*h:
            i=J[ready];ready+=1
            assert i<j
            if not eligible[i]: continue
            x=k[i];F[x],S[x]=update(F[x],S[x],int(y[i])-q[i])
        x=k[j]
        alarm=abs(F[x]-S[x])>.12
        out.append([frozen[x],S[x],F[x],F[x] if alarm else S[x]])
        alerts.append(alarm)
    return np.array(out),sum(alerts)
def run(ns,c,a,start):
    t,h,y,q,p,test,ok,train,F,amp,valid=ns['load_all']('H1',c,a)
    train&=(t>=stamp(start-1))&(t<stamp(start)-h)&valid
    test&=valid
    th=np.quantile(abs(q[train]-p[train]),[1/3,2/3])
    k=np.digitize(abs(q-p),th)+3*(q>p)
    a0,n=states(t,h,k,y,q,train,test,ok)
    y2=y.copy(); iy=np.flatnonzero(test);mid=iy[len(iy)//2]; y2[mid:]=~y2[mid:]
    b0,_=states(t,h,k,y2,q,train,test,ok)
    np.testing.assert_array_equal(a0[:len(iy)//2+1],b0[:len(iy)//2+1])
    y=y[test];p0=p[test];q0=q[test]
    base=(q0>p0)==y
    S=t[test].astype('datetime64[s]').astype('datetime64[M]')
    A=np.asarray([S==m for m in np.unique(S)],int)
    J=np.random.default_rng(20261215).integers(len(A),size=(2000,len(A)))
    w=lambda d:float(50*(d[y].mean()+d[~y].mean()))
    out=dict(n=len(y),alerts=int(n),CUT=w(base),Brier_cut=float(np.mean((q0-y)**2)))
    for i, key in enumerate(('freeze','slow','fast','alarm')):
        pr=np.clip(q0+.5*a0[:,i],0,1);z=(pr>p0)==y
        d=z.astype(int)-base.astype(int)
        dd=50*((A@(d*y))[J].sum(1)/(A@y)[J].sum(1)+(A@(d*~y))[J].sum(1)/(A@~y)[J].sum(1))
        out[key]=dict(BA=w(z),Brier=float(np.mean((pr-y)**2)),CI=np.quantile(dd,[.025,.975]).tolist(),repairs=int((d==1).sum()),damages=int((d==-1).sum()))
    return out
def main():
    fixture()
    f=Path(sys.argv[1]).read_bytes()
    assert sha1(f'blob {len(f)}\0'.encode()+f).hexdigest()=='10c6180e85ec6d893f128f902da9568d4825835b'
    ns={'__name__':'__library__'};exec(f,ns)
    c,a=ns['read']('H1',Path('input'),3600);assert np.all(c<=stamp(2022))
    k=c<stamp(2022);c,a=c[k],a[k]
    assert sha256(c.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()==ns['PIN']
    out={}
    for s in (2018,2020):
        b={'__name__':'__library__'};exec(f,b)
        b.update(START=stamp(s),END=stamp(s+2))
        k=c<b['END']
        out[str(s)]=run(b,c[k],a[k],s)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
