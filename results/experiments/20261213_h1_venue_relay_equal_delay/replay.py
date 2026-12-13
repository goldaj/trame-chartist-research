from hashlib import sha256
from pathlib import Path
import math,json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.s3r_exotic.binance_full import MONTHS,load_month
H=3600
def read_relay(a,b,mode):
 old=None
 for i,(x,y) in enumerate(zip(a,b),1):
    d=int(x>y)-int(x<y);c=int(x+y>0)-int(x+y<0)
    if not d:continue
    if old and old[0]!=d and (mode=='leader' or (c and c==(old[1] if mode=='hold' else -old[1]))):return i
    old=(d,c)
 return 0
def main():
 assert read_relay([1,0],[0,1],'hold')==2 and read_relay([1,-1,0],[0,0,-1],'hold')==3
 base=Path('exotic54/private_predictions.npz')
 assert sha256(base.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
 with np.load(base,allow_pickle=False) as g:t,y,p,cut=(g[k] for k in ('t','y','prior','cut'))
 assert len(t)==43800 and np.max(t)<tr.END and np.sum(np.diff(t)!=H)==1
 pins=json.loads(Path("exotic629/a/metrics.json").read_text())["binance_sources"]
 folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
 ht,hx=read("H1",folder,tr.H1);bh=dict(zip(ht,hx[:,3]));bb={}
 for month in MONTHS:
    info,v=load_month(Path("crossvenue02"),month,False);assert info==pins[month]
    assert not bb.keys()&v.keys();bb.update(v)
 years=[];A=[];B=[];I=[]
 for j,c in enumerate(t):
    end=int(c)-2*H;T=list(range(end-6*H,end+1,H))
    if not all(q in bh and q in bb for q in T):continue
    a=[bh[q] for q in T];b=[bb[q] for q in T]
    assert all(v>0 for v in a+b)
    A.append([10000*math.log(y/x) for x,y in zip(a,a[1:])]);B.append([10000*math.log(y/x) for x,y in zip(b,b[1:])])
    I.append(j);years.append(int(np.datetime64(int(c)-H,'s').astype('datetime64[Y]').astype(int))+1970)
 A,B,Y=np.array(A),np.array(B),np.array(years)
 assert len(Y)==37953
 def sign(a):return np.where(a>1e-9,1,np.where(a< -1e-9,-1,0))
 def first(u,v):
    D=sign(u-v);C=sign(u+v);L=np.zeros(len(u),dtype=int);S=L.copy();out=L.copy()
    for i,(d,c) in enumerate(zip(D.T,C.T),1):
       m=(out==0)&(d!=0)&(L==-d)&(c!=0)&(c==S)
       out[m]=i
       k=d!=0;L[k]=d[k];S[k]=c[k]
    j=np.maximum(out-1,0)
    return out,D[np.arange(len(u)),j],C[np.arange(len(u)),j]
 a,d,c=first(A[:,1:],B[:,1:]);b,e,k=first(A[:,1:],B[:,:-1])
 assert sum(a>0)==28509 and sum(b>0)==36444
 M=(a==b)&(a>0)
 I=np.array(I);tt=t[I];actual=y[I].astype(int);C0=cut[I]>p[I]
 MON=Y>=2020;TR=tt<tt[MON][0]-H
 def logit(u):
    v=np.clip(u,1e-9,1-1e-9);return np.log(v/(1-v))
 Z=logit(cut[I])-logit(p[I])
 B0=C0==actual;ans={};Pred={}
 def metric(G,K,q):
    aa,bb=actual[q],np.ones(np.sum(q),bool)
    NN=np.bincount(aa,minlength=2);W0=50/NN[aa]
    R=~G[q]&K[q];Hh=G[q]&~K[q]
    count=np.column_stack(((R&(aa==0)),(Hh&(aa==0)),(R&(aa==1)),(Hh&(aa==1)),aa==0,aa==1))
    _,MM=np.unique(tt[q].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    rng=np.random.default_rng(17);s=rng.integers(0,MM.max()+1,size=(999,MM.max()+1))
    V=np.stack([np.bincount(MM,weights=col,minlength=MM.max()+1) for col in count.T],axis=1)[s].sum(axis=1)
    assert np.min(V[:,4:])>0
    return dict(n=int(q.sum()),ba=float(W0@K[q]),delta_pp=float(W0@(R.astype(int)-Hh)),repair_harm=count.sum(axis=0)[:4].tolist(),
        ci95=np.quantile(50*((V[:,0]-V[:,1])/V[:,4]+(V[:,2]-V[:,3])/V[:,5]),[.025,.975]).tolist())
 Yt=TR&M
 for n,V in [('duration',a[:,None]),('sync',np.column_stack((a,d,c,d*c))),('lag',np.column_stack((a,e,k,e*k)))]:
    sd=V[Yt].std(axis=0);j=sd>0
    U=(V[:,j]-V[Yt][:,j].mean(axis=0))/sd[j];W=U[Yt];beta=np.zeros(W.shape[1]);L=20*np.eye(W.shape[1])
    for step in range(24):
       Q=1/(1+np.exp(-np.clip(Z[Yt]+W@beta,-40,40)))
       beta-=np.linalg.solve((W.T*(Q*(1-Q)))@W+L,W.T@(Q-actual[Yt])+20*beta)
    shift=U@beta
    pred=np.where(M&(shift!=0),(Z+shift)>0,C0);assert np.array_equal(pred[~M],C0[~M])
    K=pred==actual;Pred[n]=K
    ans[n]={key:metric(B0,K,q) for key,q in [('all',MON),('mask',MON&M),('2020',Y==2020),('2021',Y==2021)]}
 print(json.dumps(dict(n_total=len(Y),n_train=int(TR.sum()),n_train_mask=int(Yt.sum()),n_monitor=int(MON.sum()),n_monitor_mask=int((MON&M).sum()),
  baselines={key:metric(B0,B0,q)['ba'] for key,q in [('all',MON),('mask',MON&M),('2020',Y==2020),('2021',Y==2021)]},
  arms=ans,sync_vs_duration=metric(Pred['duration'],Pred['sync'],MON),sync_vs_lag=metric(Pred['lag'],Pred['sync'],MON)),indent=2))
if __name__=="__main__":main()