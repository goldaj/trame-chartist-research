from pathlib import Path
import numpy as np,hashlib,sys,json
def main(path):
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(path,allow_pickle=False) as g:
        t,Y=g['t'],g['y'].astype(int);p=g['prior'];B=g['additive']>p;D=g['daily']>p
        V=np.stack([g[k]>p for k in ('compass','hours1','hours3','hours6','only_price','only_volume')])
    assert len(t)==1826 and np.all(np.diff(t)==86400)
    years=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
    assert np.unique(years).tolist()==list(range(2017,2022))
    E=years>=2020;T=t<t[E][0]-86400
    assert sum(T)==1094 and sum(E)==731
    odd=D!=B;rep=(D==Y)&odd;harm=(D!=Y)&odd;W=50/np.bincount(Y[T],minlength=2)[Y]
    votes=(V==D).sum(axis=0);G=np.digitize(votes,(3,4))
    A=D.astype(int);Z=3*A+G
    records={}
    def fit(k,name):
       table={}
       for j in np.unique(k):
          s=(k==j)&T&odd;n=int(s.sum());r=float(W@(s&rep));h=float(W@(s&harm))
          table[int(j)]={'n':n,'repair_mass':r,'harm_mass':h,'use':bool(n>=10 and r>h)}
       records[name]=table
       return np.array([table[j]['use'] for j in k])&odd
    pA=fit(A,'direction');pZ=fit(Z,'direction_votes')
    P={'DAILY':odd,'direction':pA,'direction_votes':pZ,'direction_votes_retardee':odd&np.r_[False,pZ[:-1]]}
    def eval_one(sel):
       y=Y[sel];n=np.bincount(y,minlength=2);w=50/n[y];b=(B==Y)[sel]
       _,M=np.unique(t[sel].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
       rng=np.random.default_rng(17);s=rng.integers(0,M.max()+1,size=(999,M.max()+1))
       ans={}
       for k,x in P.items():
          r=(rep&x)[sel];h=(harm&x)[sel]
          stat=np.column_stack([r&(y==0),h&(y==0),r&(y==1),h&(y==1),y==0,y==1])
          by_month=np.stack([np.bincount(M,weights=z,minlength=M.max()+1) for z in stat.T],axis=1)
          u=by_month[s].sum(axis=1);assert np.all(u[:,4:]>0)
          ci=np.quantile(50*((u[:,0]-u[:,1])/u[:,4]+(u[:,2]-u[:,3])/u[:,5]),[.025,.975])
          delta=float(w@(r.astype(int)-h))
          ans[k]=dict(ba=float(w@b)+delta,delta_pp=delta,repair_harm=stat.sum(axis=0)[:4].tolist(),ci95=ci.tolist())
       return dict(n=len(y),baseline=float(w@b),arms=ans)
    print(json.dumps(dict(n_train=int(T.sum()),rules=records,results={'all':eval_one(E), '2020':eval_one(years==2020),'2021':eval_one(years==2021)}),indent=2))
if __name__=="__main__":main(sys.argv[1])