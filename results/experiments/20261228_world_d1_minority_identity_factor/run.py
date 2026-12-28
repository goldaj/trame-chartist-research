"""World D1 robust dominance rank context. Six input directories as in the world-leadership pilot."""
import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import datetime as dt, json, calendar, hashlib, sys, math
from pathlib import Path
from fractions import Fraction
from itertools import product,combinations
HASHES=[
["bbbdafc4ed9c907508658897f0a8952d5a0ded98b2d6b5acd8b79ba49db981fe","ab042e9d8c852655ec208635db78b672100a3f78df446b8f7de083bac519d9ef","edaff15361d551c68b0d8b2cea1c60aff6605579378dab01f6456ded3a3c1cee","ff873b907b8c4d0866bbef1d04482c42eb9f1b55ee03a40b7bb642bca59bbafd"],
["2aa1f38e2566710a5e97f59df331fd7b1f00d55f59c422cc933b274abe3261e4","f4ada6dd9ca7b847d8b04ce91bb732572aef10b8bd14974fd3264ca7622488f2","08e90be96bc438f634979f93f6276078189d080108ab60b11a75519d65cb7014","7fd57a7236dda65f3d269c718cccd1158f97e48cf2b05efa5468e3c4aa77460c"],
["949b87768ec6823974f9eb16620488af3ecf25da7cf162ddf44db45ce0acb8b8","2dfe2c5fe5d91fce673348b5aba060e7c98749866103ab199003ca9c969cc6a2","a755baeda64476820f8197e69e46f7990bdda4008a48adbc825ac448305dbe56","ddb9fbfea386da265e129537ff7a6f9449321ac9e0a30dae44d2bde49569ffab"],
["e303e15323f565abdec36a3fed076f48fdb878e30498360d81b31a06f5d3f011","00f6e86a6daec6e3677dc9d2a682f9dbbf644615b71e16551bf431c4d6510c38","ce5bcd7e1f80b2dbc7567999f099527734331ea5995601e66899a89e43f28166","92c38c83d7b7cab7a5ef95d1efaa606298165d5192efdfc642e52782b570a951"]]
def read(roots):
    ts=[];vals=[];trim=[]
    for i,coin in enumerate(["BTC","ETH","XRP","LTC"]):
        days=[];v=[]
        for j,y in enumerate(range(2018,2022)):
            d=roots[2*i+(j>=2)] if i<2 else roots[i+2]
            raw=(Path(d)/f"{y}.json").read_bytes()
            assert hashlib.sha256(raw).hexdigest()==HASHES[i][j],(coin,y)
            a=json.loads(raw)["data"];assert a["pair"]==coin+"/USD"
            start=int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp());n=365+calendar.isleap(y);end=start+n*86400
            z=a["ohlc"];keep=[r for r in z if start<=int(r["timestamp"])<end];trim.append({"asset":coin,"year":y,"outside":len(z)-len(keep)})
            assert len(keep)==n
            for k,row in enumerate(keep):
                t=int(row["timestamp"]);assert t==start+k*86400
                o,h,l,c,vol=[float(row[k]) for k in ("open","high","low","close","volume")];assert 0<l<=min(o,c)<=max(o,c)<=h and vol>=0 and all(map(math.isfinite,(o,h,l,c,vol)))
                days.append(t);v.append([Fraction(row['close']),Fraction(row['high']),Fraction(row['low']),Fraction(row['open'])])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object),trim


def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])





def sign(x):return int(x>0)-int(x<0)

def minor(bits):
    k=sum(bits);return (k,int(np.argmax(bits)) if k==1 else int(np.argmin(bits)) if k==2 else 3)
def run(roots):
    cells=set();fixture=0
    for v in product(range(2),repeat=4):
        k,i=minor(v[1:]);cells.add((v[0]*4+k,i))
        b=[0]*3 if k<=1 else [1]*3
        if k in (1,2):b[i]=1-b[i]
        assert tuple(b)==v[1:];fixture+=1
    assert len(cells)==16
    ts,d,trim=read(roots);c=d[:,:,0];S=np.zeros((4,len(ts)),dtype=int);S[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    ix=np.arange(34,len(ts)-1);tt=ts[ix+1];stamp=lambda y:int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp())
    out=[];coins=['BTC','ETH','XRP','LTC'];names=['LAST','COUNT','MASK','UNIFORM','POOL','BREADTH','OWN','FULL','ROTATE']
    for g in range(4):
        peers=[i for i in range(4) if i!=g];l=S[g,ix];y=S[g,ix+1];bits=S[peers][:,ix];b=bits.sum(axis=0);K=4*l+b
        I=np.array([minor(t)[1] for t in bits.T]);mi=(b==1)|(b==2);assert np.array_equal(I<3,mi)
        R=np.where(mi,(I+(ts[ix]//86400)%3)%3,3);mask=8*l+bits[0]+2*bits[1]+4*bits[2]
        for lo,hi in [(2019,2020),(2020,2022)]:
            tr=tt<stamp(lo);te=(tt>=stamp(lo))&(tt<stamp(hi));yte=y[te];n=len(yte)
            F=np.stack([np.bincount(K[tr&(y==a)],minlength=8)+4/8 for a in range(2)]);F/=F.sum(axis=1,keepdims=True)
            base=F[1,K[te]]/(F[1,K[te]]+F[0,K[te]])
            p=[fit(l[tr],y[tr],2)[l[te]],base,fit(mask[tr],y[tr],16)[mask[te]]]
            P=F[:,K[te]].copy();P[:,mi[te]]/=3
            uniform=P[1]/P.sum(axis=0);assert np.max(abs(uniform-base))<1e-14 and np.array_equal(uniform>.5,base>.5)
            p.append(base.copy());norm=[]
            for key,ident,size in [(np.zeros_like(K),I,1),(b-1,I,2),(l,I,2),(K,I,8),(K,R,8)]:
                q=np.ones((2,size,3))*4/3
                for a in (0,1):
                    z=tr&mi&(y==a);np.add.at(q[a],(key[z],ident[z]),1)
                q/=q.sum(axis=2,keepdims=True)
                er=float(np.max(abs(q.sum(axis=2)-1)));assert er<1e-14;norm.append(er)
                v=F[:,K[te]].copy();ok=mi[te]
                v[:,ok]*=q[:,key[te][ok],ident[te][ok]]
                pp=v[1]/v.sum(axis=0);pp[~ok]=base[~ok]
                p.append(pp)
            dec=np.array(p)>.5
            rng=np.random.default_rng(20261228+g*2+lo-2019);ii=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            def ba(v):return float((v[yte==0].mean()+v[yte==1].mean())/2)
            def cmp(a,b):
                diff=(a==yte).astype(int)-(b==yte).astype(int);yy=yte[ii];dd=diff[ii];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);m=.5*((dd*(yy==0)).sum(axis=1)[ok]/n0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/n1[ok])
                return dict(delta=ba(diff),lower=float(np.sort(m)[int(.05*len(m))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((a!=b).sum()))

            results=[dict(name=name,ba=ba(dec[j]==yte),NLL_bal=ba(-np.log(np.where(yte==1,p[j],1-p[j]))),vsCOUNT=cmp(dec[j],dec[1]),vsLAST=cmp(dec[j],dec[0]),vsMASK=cmp(dec[j],dec[2]),vsPOOL=cmp(dec[j],dec[4]),vsROTATE=cmp(dec[j],dec[8]),unanimous_flips=int(((dec[j]!=dec[1])&~mi[te]).sum())) for j,name in enumerate(names)]
            assert all(x['unanimous_flips']==0 for x in results[3:])
            out.append(dict(asset=coins[g],lo=lo,hi=hi,n=n,train=int(tr.sum()),mixed_train=int((mi&tr).sum()),mixed_test=int((mi&te).sum()),rot_diff=int((I[te]!=R[te]).sum()),norm_error=max(norm),results=results))
    return dict(fixtures=fixture,cells=len(cells),hashes=HASHES,trim=trim,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
