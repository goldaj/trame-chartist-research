import sys,json,hashlib
from pathlib import Path
import numpy as np
H=3600
def route(t,V,y,sided,extra):
    z=t-H; out=np.zeros(len(y),dtype=int); waits=[]
    wb=np.full((2 if sided else 1,V.shape[1]),1/V.shape[1])
    ids=np.flatnonzero(V.min(1)!=V.max(1));n=0
    for i,k in enumerate(z):
        while n<len(ids) and t[ids[n]]<k-extra*H:
            j=ids[n];assert j<i and t[j]<k-extra*H
            s=int(V[j,0]) if sided else 0
            w=wb[s]*np.exp(.15*(V[j]==y[j]))
            wb[s]=.95*w/w.sum()+.05/V.shape[1]
            waits.append(int(k-t[j]));n+=1
        a=int(V[i,0]) if sided else 0
        out[i]=np.argmax(wb[a])
    return out, min(waits) if waits else None
t0=np.arange(100,110)*H
V0=np.array([[False,True,False,True]]*10)
y0=np.array([True]*10)
b0,wait=route(t0,V0,y0,True,0)
assert b0[0]==b0[1]==0 and b0[2]==1 and wait==H
for i in range(len(t0)):
    y1=np.where(t0>=t0[i]-H,~y0,y0)
    b1,_=route(t0,V0,y1,True,0)
    np.testing.assert_equal(b0[:i+1],b1[:i+1])
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
d=np.load(f);t=d['t'];y=d['y'].astype(bool);p=d['prior']
assert len(t)==43800 and np.all(t%H==0) and max(t)<1640995200 and np.all(np.diff(t)>0)
P=np.column_stack([d[k] for k in ('cut','min15','min5','only_h1')])
V=P>p[:,None];b=V[:,0];all_ix=np.arange(len(t));votes=V.sum(1)
yes=np.where(votes==2,b,votes>2)
pick=np.argmax(V==yes[:,None],1)
A={'CUT':np.zeros(len(t),dtype=int),'vote':pick}
wait={}
for name,s,e in [('shared',False,0),('by_side',True,0),('side_lag24',True,24)]:
    A[name],wait[name]=route(t,V,y,s,e)
    assert wait[name]>(e*H)
out={'minimum_release_delays_seconds':wait,'years':{}}
o=t-H
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    O,Y,B,W=o[m],y[m],b[m],V[m]
    _,g=np.unique((O+3*24*H)//(7*24*H),return_inverse=True)
    wt=np.where(Y,.5/sum(Y),.5/sum(~Y));den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,i in A.items():
        prob=P[all_ix,i][m];hit=(prob>p[m])==Y;diff=hit.astype(int)-(B==Y)
        n=np.stack([np.bincount(g,weights=diff*Y),np.bincount(g,weights=diff*~Y)],axis=1)
        R[k]=dict(ba=float(wt@hit),brier=float(np.square(prob-Y).mean()),fix=int(sum(diff==1)),harm=int(sum(diff==-1)),
                  used=np.bincount(i[m],minlength=4).tolist(),pp95=(100*np.quantile((n[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['years'][yr]=dict(n=len(Y),oracle=float(wt@np.any(W==Y[:,None],axis=1)),arms=R)
print(json.dumps(out,indent=2))
