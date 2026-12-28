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
import copy
from bisect import insort
def run(roots):
    fixtures=0;zs=[Fraction(i,3) for i in range(-9,10)];dist=[[z for z in zs if z<=0],[z for z in zs if z>0]]
    for n in range(5):
        for w in product((-2,-1,0,1,2),repeat=n):
            for mode in (0,1):
                for scale in (1,3):
                    a,_=integrate(list(w),mode,scale,dist);b=np.zeros((3,2),dtype=int)
                    for z in zs:b[event(list(w),z*scale,mode),int(z>0)]+=1
                    assert np.array_equal(a,b);fixtures+=1
    ts,d,trim=read(roots);c=d[:,:,0];S=np.zeros((4,len(ts)),dtype=int);S[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    valid=np.arange(34,len(ts)-1);assert np.all(np.diff(ts)==86400);out=[]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    names=["LAST-FIX","COUNT-FIX","COUNT-ONLINE","CANDIDATE","OWN-CUMUL","OWN-16","PEER-16","PEER-LAG16","PEER-ANY16","PEER-MAJ16","ORACLE-CANDIDATE"]
    coins=["BTC","ETH","XRP","LTC"];R=[c[g,1:]-c[g,:-1] for g in range(4)];ST=[parse(r,"route")[0] for r in R];C=[4*S[g]+S[[i for i in range(4) if i!=g]].sum(axis=0) for g in range(4)]
    def fresh():return dict(N=[0,0],LC=[[0,0],[0,0]],CC=[[0]*8,[0]*8],D=[[[],[]],[[],[]]],H=[[],[]],HA=[])
    V=[fresh() for _ in coins];F=None;year0=None;snapshots={};records={2019:[[] for _ in coins],2020:[[] for _ in coins]};legal=0;peer_checks=0
    def score(a,N,t):
        if len(a)<10:return None
        assert all(z[0]<t for z in a)
        return sum((1 if ok else -1)*sum(N)/N[y] for i,y,ok in a)/len(a)
    mock=[(i,i%2,i>=16) for i in range(32)]
    assert score(mock[:9],[16,16],32) is None
    assert score(mock[-16:],[16,16],32)>0 and score(mock[-32:-16],[16,16],32)<0
    try:score(mock[-16:],[16,16],31)
    except AssertionError:pass
    else:raise AssertionError("unresolved")
    def base(v,g,t):
        L=int(S[g,t]);K=int(C[g][t]);n=v["N"];lc=v["LC"];cc=v["CC"]
        return int((lc[1][L]+2)/(n[1]+4)>(lc[0][L]+2)/(n[0]+4)),int((cc[1][K]+.5)/(n[1]+4)>(cc[0][K]+.5)/(n[0]+4))
    def descriptor(v,g,t):
        _,b=base(v,g,t);r=R[g];st=ST[g];k,mode=st[t-1][2],st[t-1][5];w=list(r[t-k:t]);scale=max(Fraction(1,100000000),sum(abs(x) for x in r[t-30:t]));L=int(S[g,t])
        a,m=integrate(w,mode,scale,v["D"][L]);p=a/np.array(v["N"])[None,:];ex=m.sum(axis=1)==1
        if not p.sum() or not ex.any():return b,b,m
        p/=p.sum();e=int(np.where(ex,p.sum(axis=1),-1).argmax());return b,int(m[e,1]),m
    for t in valid:
        t=int(t);year=2019 if stamp(2019,1)<=ts[t+1]<stamp(2020,1) else 2020 if ts[t+1]>=stamp(2020,1) else None
        if year is not None and year!=year0:
            F=copy.deepcopy(V);year0=year;snapshots[year]=[dict(N=list(v["N"]),history=len(v["HA"])) for v in V]
        outputs=[descriptor(v,g,t) if sum(v["N"])>=90 and min(v["N"])>0 else None for g,v in enumerate(V)]
        if year is not None:
            for g,v in enumerate(V):
                b,p,m=outputs[g];flip=b!=p;peers=[i for i in range(4) if i!=g];a=v["H"][p];o=score(a,v["N"],t);rr=score(a[-16:],v["N"],t)
                def peer(kind):
                    nonlocal peer_checks
                    sc=[]
                    for i in peers:
                        w=V[i];z=w["HA"][-16:] if kind=="any" else w["H"][p][-32:-16] if kind=="lag" else w["H"][p][-16:]
                        sc.append(score(z,w["N"],t));peer_checks+=1
                    return sc
                q=peer("recent");l=peer("lag");u=peer("any")
                def mean(x):return None if any(v is None for v in x) else sum(x)/len(x)
                ms=[o,rr,mean(q),mean(l),mean(u),None if any(x is None for x in q) else sum(x>0 for x in q)-1.5]
                last,fixed=base(F[g],g,t);pred=[last,fixed,b,p,*[p if flip and a is not None and a>0 else b for a in ms]]
                records[year][g].append((int(S[g,t+1]),pred+[p if flip and p==int(S[g,t+1]) else b]))
        # All causal forecasts have now been constructed for this origin.
        for g,v in enumerate(V):
            y=int(S[g,t+1]);L=int(S[g,t]);K=int(C[g][t]);r=R[g];st=ST[g];scale=max(Fraction(1,100000000),sum(abs(x) for x in r[t-30:t]))
            if outputs[g] is not None:
                b,p,m=outputs[g];E=1+st[t][5] if st[t][3]>st[t-1][3] else 0;assert m[E,y];legal+=1
                if b!=p:
                    item=(t,y,p==y);v["H"][p].append(item);v["HA"].append(item)
            v["N"][y]+=1;v["LC"][y][L]+=1;v["CC"][y][K]+=1;insort(v["D"][L][y],r[t]/scale)
    for year,rec in records.items():
        for g,rs in enumerate(rec):
            y=np.array([v[0] for v in rs]);dec=np.array([v[1] for v in rs]).T;n=len(y);rng=np.random.default_rng(20261228+year);ix=((rng.integers(0,n,(1000,math.ceil(n/30),1))+np.arange(30)[None,None,:])%n).reshape(1000,-1)[:,:n]
            def ba(a):return float((a[y==0].mean()+a[y==1].mean())/2)
            def cmp(a,b):
                diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
                return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))
            result=[dict(name=z,causal=j<10,ba=ba(dec[j]==y),raw=float((dec[j]==y).mean()),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsONLINECOUNT=cmp(dec[j],dec[2]),vsOWN=cmp(dec[j],dec[5]),vsPEERLAG=cmp(dec[j],dec[7])) for j,z in enumerate(names)]
            out.append(dict(asset=coins[g],lo=year,n=n,snapshot=snapshots[year][g],classes=np.bincount(y,minlength=2).tolist(),results=result))
    return dict(fixtures=fixtures,chronology_fixtures=3,hashes=HASHES,trim=trim,legal_pairs=legal,peer_history_checks=peer_checks,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
