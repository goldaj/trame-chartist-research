from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def stamp(y):
    return int(np.datetime64(str(y),'s').astype('int64'))
def dtw(train,q,band=2):
 n,p=train.shape
 prev=np.full((n,p+1),np.inf);prev[:,0]=0
 for i in range(1,p+1):
  now=np.full((n,p+1),np.inf)
  for j in range(max(1,i-band),min(p,i+band)+1):
   now[:,j]=(train[:,j-1]-q[i-1])**2+np.minimum(np.minimum(prev[:,j],now[:,j-1]),prev[:,j-1])
  prev=now
 return prev[:,-1]
def vote(train,y,test,mode):
 if mode=='shift12':
  train=np.roll(train,12,axis=1);test=np.roll(test,12,axis=1)
 result=[]
 for row in test:
  d=np.sum((train-row)**2,axis=1) if mode=='euclidean' else dtw(train,row)
  i=np.argsort(d,kind='stable')[:21]
  assert len(i)==21
  result.append((1+sum(y[i]))/23)
 return np.asarray(result)
def run(ns,c,a,start):
    t,h,y,q,p,test,ok,train,F,amp,ao=ns['load_all']('D1',c,a)
    grid=t[:,None]-h-3600*np.arange(23,-1,-1)
    j,seen=ns['exact'](c,grid)
    v=seen.all(1)&ok&ao
    assert (c[j[v]]==grid[v]).all() and (grid[v,-1]==t[v]-h).all()
    train=train&(t>=stamp(start-1))&(t<stamp(start)-h)&v
    eligible=test&ao
    test=test&v
    z=np.log(a[j,3]/a[j,0]); seq=z/np.maximum(np.abs(z).sum(1,keepdims=True),1e-12)
    yy=y[test]; res={}; hit={}
    pb=t[test].astype('datetime64[s]').astype('datetime64[M]')
    B=np.asarray([pb==m for m in np.unique(pb)],dtype=int)
    J=np.random.default_rng(20261215).integers(len(B),size=(2000,len(B)))
    def score(names, probs, votes):
        hits=(votes==yy)
        hit[names]=hits
        res[names]=dict(BA=float(50*(hits[yy].mean()+hits[~yy].mean())),Brier=float(np.mean((probs-yy)**2)))
    score('TWIN',q[test],q[test]>p[test])
    for name in ('euclidean','dtw','shift12'):
        pr=vote(seq[train],y[train],seq[test],name)
        score(name,pr,pr>y[train].mean())
    for k in ('TWIN','euclidean','shift12'):
        d=hit['dtw'].astype(int)-hit[k]
        dd=50*((B@(d*yy))[J].sum(1)/(B@yy)[J].sum(1)+(B@(d*~yy))[J].sum(1)/(B@~yy)[J].sum(1))
        res['dtw_vs_'+k]=dict(BA_points=res['dtw']['BA']-res[k]['BA'],CI=np.quantile(dd,[.025,.975]).tolist())
    return dict(n_possible=int(sum(eligible)),n=int(sum(test)),train=int(sum(train)),result=res)
def main():
    fixture=np.array([[0,1,3],[0,2,2.]])
    np.testing.assert_allclose(dtw(fixture,fixture[0],0),[0,2])
    assert np.all(dtw(fixture,fixture[0],2)<=dtw(fixture,fixture[0],0))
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
