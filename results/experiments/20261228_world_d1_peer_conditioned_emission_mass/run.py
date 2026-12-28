"""Shared asset-relative grammar. Six input directories as in the world-leadership pilot."""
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




def high(x,h):
    assert len(h)==30
    q=sorted(h);return int(2*x>q[14]+q[15])
def sign(x):return int(x>0)-int(x<0)
def content(w):
    p=a=0
    for v in w:p+=v;a+=p
    q=sorted(w);n=len(w);md=q[n//2] if n%2 else q[n//2-1]+q[n//2]
    return sign(p),sign(md),sign(2*a-(n+1)*p)
def parse(seq,policy,schedule=None):
    w=[];lastlen=token=emissions=triggers=0;mode=int(policy not in ("med","inverse"));out=[];events=[]
    for i,x in enumerate(seq):
        if policy=="delayed" and i==0:out.append((0,0,0,0,0,mode));continue
        oldmode=mode;w.append(x);n=len(w);p=content(w);trig=n>=3 and p[0]*p[2 if mode else 1]<0
        emit=n==4 if policy=="fixed" else bool(schedule[i-1]) if policy=="delayed" else n==8 or trig
        if emit:
            token=9*(p[0]+1)+3*(p[1]+1)+p[2]+1;lastlen=n;emissions+=1;triggers+=int(trig and policy not in ("fixed","delayed"));events.append((i,n));w=[];n=0
            if policy=="route":mode=int(p[1]==p[2])
            if policy=="inverse":mode=int(p[1]!=p[2])
            if policy=="alt":mode=1-mode
        else:assert oldmode==mode
        out.append((lastlen,token,n,emissions,triggers,mode))
    return out,events
from fractions import Fraction
from bisect import bisect_left,bisect_right
from itertools import product

def event(w,x,mode):
    a,b,c=content(w+[x]);k=len(w)+1
    return 1+int(b==c) if k==8 or (k>=3 and a*(c if mode else b)<0) else 0
def thresholds(w):
    pts={Fraction(0)}
    for v in w:pts.update([Fraction(v),Fraction(-v)])
    if w:
        N=sum(w);p=ss=0
        for v in w:p+=v;ss+=p
        C=2*ss-(len(w)+1)*N
        pts.update([Fraction(-N),Fraction(C+N,len(w))])
    return sorted(pts)
def integrate(w,mode,scale,dist):
    pts=thresholds(w);bins=[pts[0]-1]+[x for p,q in zip(pts,pts[1:]) for x in (p,(p+q)/2)]+[pts[-1],pts[-1]+1]
    result=np.zeros((3,2),dtype=int);support=np.zeros((3,2),dtype=bool)
    for i,x in enumerate(bins):
        e=event(w,x,mode);y=int(x>0);support[e,y]=True
        for k,z in enumerate(dist):
            if i==0:count=bisect_left(z,pts[0]/scale)
            elif i==len(bins)-1:count=len(z)-bisect_right(z,pts[-1]/scale)
            elif i%2:count=bisect_right(z,x/scale)-bisect_left(z,x/scale)
            else:count=bisect_left(z,pts[i//2]/scale)-bisect_right(z,pts[i//2-1]/scale)
            assert not count or k==y
            result[e,k]+=count
    assert np.array_equal(result.sum(axis=0),[len(z) for z in dist])
    return result,support
def run(roots):
    fixtures=0;zs=[Fraction(i,3) for i in range(-9,10)];dist=[[z for z in zs if z<=0],[z for z in zs if z>0]]
    for n in range(5):
        for w in product((-2,-1,0,1,2),repeat=n):
            for mode in (0,1):
                for scale in (1,3):
                    a,_=integrate(list(w),mode,scale,dist);b=np.zeros((3,2),dtype=int)
                    for z in zs:b[event(list(w),z*scale,mode),int(z>0)]+=1
                    assert np.array_equal(a,b);fixtures+=1
    ts,d,trim=read(roots);c=d[:,:,0];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    R=(d[:,1:,1]-d[:,1:,2])/c[:,:-1];A=np.abs(c[:,1:]-c[:,:-1])/c[:,:-1]
    ar=np.zeros((4,len(ts),2),dtype=int)
    for i in range(4):
        for t in range(31,len(ts)):
            for j,Z in enumerate((R,A)):
                ar[i,t,j]=high(Z[i,t-1],Z[i,t-31:t-1])
    valid=np.array([t for t in range(34,len(ts)-1) if ts[t+1]-ts[t-34]==35*86400]);out=[]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    for lo,hi in [(2019,2020),(2020,2022)]:
        tr=valid[ts[valid+1]<stamp(lo,1)];te=valid[(ts[valid+1]>=stamp(lo,1))&(ts[valid+1]<stamp(hi,1))]
        rng=np.random.default_rng(20261228+lo);n=len(te);ix=((rng.integers(0,n,(1000,math.ceil(n/30),1))+np.arange(30)[None,None,:])%n).reshape(1000,-1)[:,:n]
        for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
            peers=[i for i in range(4) if i!=g];own=l[g];pc=l[peers].sum(axis=0);cnt=4*own+pc;y=own[te+1];yt=own[tr+1]
            rr=c[g,1:]-c[g,:-1];states,_=parse(rr,"route")
            scales={t:max(Fraction(1,100000000),sum(abs(v) for v in rr[t-30:t])) for t in valid}
            D=[[sorted(rr[t]/scales[t] for t in tr if own[t]==a and own[t+1]==b) for b in (0,1)] for a in (0,1)]
            N=np.bincount(yt,minlength=2);assert min(N)>0
            r,a=ar[peers].sum(axis=0).T;features=[r,a,np.roll(r,1),pc]
            groups=[[[[sorted(rr[t]/scales[t] for t in tr if own[t]==k and own[t+1]==b and f[t]==v) for b in (0,1)] for v in range(4)] for k in (0,1)] for f in features]
            lastP=fit(own[tr],yt,2);countP=fit(cnt[tr],yt,8)
            names=["LAST","COUNT","POOL-TOP1","POOL-EXCLUSIVE","RANGE-TOP1","RANGE-EXCLUSIVE","ABS-TOP1","ABS-EXCLUSIVE","LAG-RANGE-TOP1","LAG-RANGE-EXCLUSIVE","COUNT-TOP1","COUNT-EXCLUSIVE","ORACLE"]
            pred=[[] for _ in names];aux=[[] for _ in names[2:12]];gtrue=[];extrue=[];parity=0;zero=[0]*5
            for j,t in enumerate(te):
                s=states[t-1];nxt=states[t];w=list(rr[t-s[2]:t]);mode=s[5];G=1+nxt[5] if nxt[3]>s[3] else 0
                assert event(w,rr[t],mode)==G;gtrue.append(G)
                base=lastP[own[t]]>.5;dl=D[own[t]];ct,mask=integrate(w,mode,scales[t],dl);pp=ct/N[None,:];pp/=pp.sum();marg=pp.sum(axis=0);assert mask[G,y[j]]
                ex=mask.sum(axis=1)==1;extrue.append(bool(ex[G]));ps=[pp]
                for h,F in enumerate(features):
                    dd=groups[h][own[t]][int(F[t])];cc,M=integrate(w,mode,scales[t],dd);assert np.array_equal(mask,M)
                    cond=np.zeros_like(pp)
                    for q in (0,1):cond[:,q]=.5*pp[:,q]+.5*cc[:,q]/len(dd[q])*marg[q] if dd[q] else pp[:,q]
                    assert np.allclose(cond.sum(axis=0),marg,atol=1e-12);parity+=1;ps.append(cond)
                pred[0].append(bool(base));pred[1].append(bool(countP[cnt[t]]>.5))
                for h,pj in enumerate(ps):
                    probs=pj.sum(axis=1);zero[h]+=int(probs[G]==0)
                    for b,E in enumerate([int(probs.argmax()),int(np.where(ex,probs,-1).argmax()) if ex.any() else -1]):
                        take=E>=0 and ex[E];v=bool(mask[E,1]) if take else bool(base)
                        pred[2+2*h+b].append(v);aux[2*h+b].append((take,E==G,v==y[j],not bool(base==y[j])))
                pred[12].append(bool(mask[G,1]) if ex[G] else bool(base))
            dec=np.array(pred,dtype=bool)
            def ba(a):return float((a[y==0].mean()+a[y==1].mean())/2)
            def cmp(a,b):
                diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
                return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))
            result=[dict(name=z,causal=j<12,ba=ba(dec[j]==y),raw=float((dec[j]==y).mean()),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsPOOL=cmp(dec[j],dec[2+j%2] if 2<=j<12 else dec[0]),vsABS=cmp(dec[j],dec[6+j%2] if 2<=j<12 else dec[0]),vsLAG=cmp(dec[j],dec[8+j%2] if 2<=j<12 else dec[0])) for j,z in enumerate(names)]
            attribution=[]
            for q,z in zip(aux,names[2:12]):
                v=np.array(q,dtype=bool);take=v[:,0]
                attribution.append(dict(name=z,top1=int(v[:,1].sum()),selected=int(take.sum()),correctE=int((take&v[:,1]).sum()),correctY=int((take&v[:,2]).sum()),baseWrong=int((take&v[:,3]).sum())))
            out.append(dict(asset=asset,lo=lo,hi=hi,train=len(tr),test=len(te),classes=[int((y==a).sum()) for a in (0,1)],actualEvents=np.bincount(gtrue,minlength=3).tolist(),actualExclusive=sum(extrue),direction_marginal_checks=parity,zero_true_event_mass=zero,attribution=attribution,results=result))
    return dict(fixtures=fixtures,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
