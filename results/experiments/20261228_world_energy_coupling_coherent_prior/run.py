"""World D1 coherent prior control of energy coupling. Six input directories as in the world-leadership pilot."""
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





def trip(a,b):
    return int(sum(a)),int(sum(b)),int(sum(x*y for x,y in zip(a,b)))
def run(roots):
    fixture=0;rot_diff=0;seen=set()
    for a in product((0,1),repeat=3):
        for b in product((0,1),repeat=3):
            r,n,h=trip(a,b);p=trip(a,(b[1],b[2],b[0]))
            assert (r,n)==p[:2] and max(0,r+n-3)<=h<=min(r,n)
            seen.add((r,n,h));rot_diff+=h!=p[2];fixture+=1
    legal=sorted((r,n,h) for r in range(4) for n in range(4) for h in range(max(0,r+n-3),min(r,n)+1))
    assert seen==set(legal) and len(legal)==20 and fixture==64
    enc={v:i for i,v in enumerate(legal)}
    # Each eight-state COUNT stratum has total mass 4/8; each of 16 margins 4/128.
    prior_h=np.tile(np.array([4/128*math.comb(r,h)*math.comb(3-r,n-h)/math.comb(3,n) for r,n,h in legal]),8)
    prior_u=np.tile(np.array([4/128/(min(r,n)-max(0,r+n-3)+1) for r,n,h in legal]),8)
    margin=np.array([16*k+4*r+n for k in range(8) for r,n,h in legal])
    assert np.max(np.abs(np.bincount(margin,weights=prior_h,minlength=128)-4/128))<1e-14
    assert np.max(np.abs(np.bincount(margin,weights=prior_u,minlength=128)-4/128))<1e-14
    def likelihood(x,y,prior):
        c=np.stack([np.bincount(x[y==b],minlength=len(prior))+prior for b in (0,1)])
        c/=c.sum(axis=1,keepdims=True)
        return c
    ts,d,trim=read(roots);c=d[:,:,0];S=np.zeros((4,len(ts)),dtype=int);S[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    cf=np.asarray(c,dtype=float);hi=np.asarray(d[:,:,1],dtype=float);lo=np.asarray(d[:,:,2],dtype=float)
    a=np.log(hi/lo)**2;b=np.zeros_like(cf);b[:,1:]=np.log(cf[:,1:]/cf[:,:-1])**2
    er=np.full_like(cf,np.nan);en=np.full_like(cf,np.nan)
    for t in range(7,len(ts)):er[:,t]=a[:,t-6:t+1].sum(axis=1);en[:,t]=b[:,t-6:t+1].sum(axis=1)
    R=np.zeros_like(S);N=np.zeros_like(S)
    for t in range(37,len(ts)):R[:,t]=(er[:,t]>np.median(er[:,t-30:t],axis=1));N[:,t]=(en[:,t]>np.median(en[:,t-30:t],axis=1))
    ix=np.arange(38,len(ts)-1);tt=ts[ix+1];stamp=lambda y:int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp())
    out=[];coins=['BTC','ETH','XRP','LTC'];names=['LAST','COUNT','MARGINS','COUPLE','ROT','COHERENT-HYP','COHERENT-ROT','COHERENT-EQUAL']
    for g in range(4):
        peers=[i for i in range(4) if i!=g];l=S[g,ix];y=S[g,ix+1];bits=S[peers][:,ix];K=4*l+bits.sum(axis=0)
        A=R[peers][:,ix];B=N[peers][:,ix];AL=R[peers][:,ix-1];BL=N[peers][:,ix-1]
        r=A.sum(axis=0);n=B.sum(axis=0);H=(A*B).sum(axis=0);P=(A*np.roll(B,1,axis=0)).sum(axis=0)
        rl=AL.sum(axis=0);nl=BL.sum(axis=0);HL=(AL*BL).sum(axis=0)
        join=lambda r,n,h:np.array([enc[tuple(map(int,v))] for v in zip(r,n,h)])
        keys=[l,K,16*K+4*r+n,20*K+join(r,n,H),20*K+join(r,n,P)]
        sizes=[2,8,128,160,160]
        assert all(np.all((x>=0)&(x<s)) for x,s in zip(keys,sizes))
        for lo,hi in [(2019,2020),(2020,2022)]:
            tr=tt<stamp(lo);te=(tt>=stamp(lo))&(tt<stamp(hi));yte=y[te];n=len(yte)
            p=[fit(x[tr],y[tr],s)[x[te]] for x,s in zip(keys,sizes)]
            maxerr=0.;pcoarse=likelihood(keys[2][tr],y[tr],np.full(128,4/128))
            for j,prior in [(3,prior_h),(4,prior_h),(3,prior_u)]:
                q=likelihood(keys[j][tr],y[tr],prior);reduced=np.stack([np.bincount(margin,weights=q[z],minlength=128) for z in (0,1)])
                err=np.max(np.abs(reduced-pcoarse));maxerr=max(maxerr,float(err));assert err<1e-14
                ps=q[:,keys[j][te]];p.append(ps[1]/ps.sum(axis=0))
            # Null H independent of y conditional on margins, reconstructed from likelihoods before ratio.
            cond=prior_h[keys[3][te]]/(4/128);nul=pcoarse[:,keys[2][te]]*cond[None,:]
            npred=nul[1]/nul.sum(axis=0);nerr=float(np.max(np.abs(npred-p[2])));assert nerr<1e-14
            dec=np.array(p)>.5
            rng=np.random.default_rng(20261228+g*2+lo-2019);ii=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            def ba(v):return float((v[yte==0].mean()+v[yte==1].mean())/2)
            def cmp(a,b):
                diff=(a==yte).astype(int)-(b==yte).astype(int);yy=yte[ii];dd=diff[ii];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);m=.5*((dd*(yy==0)).sum(axis=1)[ok]/n0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/n1[ok])
                return dict(delta=ba(diff),lower=float(np.sort(m)[int(.05*len(m))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((a!=b).sum()))
            results=[dict(name=name,ba=ba(dec[j]==yte),NLL_bal=ba(-np.log(np.where(yte==1,p[j],1-p[j]))),vsCOUNT=cmp(dec[j],dec[1]),vsLAST=cmp(dec[j],dec[0]),vsMARGINS=cmp(dec[j],dec[2]),vsCOUPLE=cmp(dec[j],dec[3]),vsROT=cmp(dec[j],dec[4]),vsCOHROT=cmp(dec[j],dec[6])) for j,name in enumerate(names)]
            out.append(dict(asset=coins[g],lo=lo,hi=hi,n=n,train=int(tr.sum()),coarse_mass_maxerr=maxerr,null_prediction_maxerr=nerr,couple_rot_disagree=int((H[te]!=P[te]).sum()),results=results))
    return dict(fixtures=dict(n=fixture,legal=len(legal),rotated_disagree=rot_diff),hashes=HASHES,trim=trim,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
