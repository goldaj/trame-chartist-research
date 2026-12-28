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
                days.append(t);v.append([Fraction(row['close']),h,l,vol])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object),trim


def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])

def choose(pred,y,t,fallback):
    z=y[t-30:t];d=pred[:,t-30:t]
    if len(set(z))<2:return fallback
    v=.5*((d[:,z==0]==0).mean(axis=1)+(d[:,z==1]==1).mean(axis=1))
    return int(np.argmax(v))
EXPECTED={"BTC-2019":[0.5100522899386946,0.5100522899386946,0.5100522899386946,0.5100522899386946,0.49673939175381654,0.5100522899386946,0.49673939175381654,0.5080538526265176,0.5137035701406418,0.5055595624474095],"BTC-2020":[0.573618844975629,0.573618844975629,0.573618844975629,0.573618844975629,0.5822317292166539,0.573618844975629,0.5822317292166539,0.5742941433896208,0.5843443946459022,0.5595243484690721],"ETH-2019":[0.5651004088504088,0.5339556277056277,0.5584415584415584,0.5519630832130832,0.5506102693602694,0.5399230399230399,0.5584415584415584,0.5561868686868687,0.5496182058682059,0.5370821308321309],"ETH-2020":[0.5527075866866277,0.5759122321523084,0.5659733248650365,0.5726194256680126,0.550624536890018,0.561001980976576,0.5659733248650365,0.5590663702762781,0.5673532035869286,0.5645896656534954],"XRP-2019":[0.5809954751131221,0.5626696832579186,0.5678733031674208,0.5888386123680242,0.5760180995475113,0.5734539969834087,0.5678733031674208,0.5655354449472096,0.57473604826546,0.5705882352941176],"XRP-2020":[0.566839378238342,0.5599797251633251,0.5708680633776376,0.5607719456334008,0.5720732897799805,0.5720732897799805,0.5708680633776376,0.579447322970639,0.5676090711121123,0.553912292558384],"LTC-2019":[0.5370870870870871,0.5331081081081082,0.5572822822822823,0.5523273273273273,0.5085585585585586,0.5488738738738739,0.5523273273273273,0.554954954954955,0.5360360360360361,0.53003003003003],"LTC-2020":[0.5324547570774198,0.5409589246827363,0.5392918825561313,0.5255688218067132,0.5309041075317263,0.5376248404295262,0.5255688218067132,0.5218367500187729,0.5432417211083578,0.5302245250431779]}
FULL_EXPECTED={"BTC-2019":0.5196838562327203,"ETH-2019":0.5339556277056277,"XRP-2019":0.566892911010558,"LTC-2019":0.5372372372372373,"BTC-2020":0.5901051805574419,"ETH-2020":0.5550628317379667,"XRP-2020":0.575381091837501,"LTC-2020":0.5153337838852594}
def run(roots):
    yy=np.tile([0,1],25);pr=np.array([yy,1-yy,np.zeros_like(yy)])
    assert choose(pr,yy,30,1)==0
    assert choose(pr,np.zeros_like(yy),30,2)==2
    assert choose(np.vstack([yy,yy,yy]),yy,30,2)==0
    z=yy.copy();z[30:]=1-z[30:];q=pr.copy();q[:,30:]=1-q[:,30:];assert choose(q,z,30,1)==choose(pr,yy,30,1)
    ts,d,trim=read(roots);c=d[:,:,0];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    idx=np.arange(2,len(ts)-1);tt=ts[idx+1];cal=idx[tt<stamp(2018,7)];sel=idx[(tt>=stamp(2018,7))&(tt<stamp(2019,1))];assert np.all(np.diff(ts)==86400)
    out=[];names=["LAST","COUNT","PAIR1","PAIR2","PAIR3","VOTE","STATIC","ROLL30","AGREE30","ROUND"]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        own=l[g];peers=[i for i in range(4) if i!=g];cnt=4*own+l[peers].sum(axis=0);y=own[1:];keys=[own,cnt]+[2*own+l[i] for i in peers];sizes=[2,8,4,4,4]
        p=np.array([fit(x[cal],y[cal],k)[x] for x,k in zip(keys,sizes)])
        d=(p[2:5]>.5);ys=y[sel];v=.5*((d[:,sel][:,ys==0]==0).mean(axis=1)+(d[:,sel][:,ys==1]==1).mean(axis=1));static=int(np.argmax(v))
        D=len(ts);selectors=np.full((3,D),static,dtype=int)
        for t in range(int(sel[-1])+1,D-1):
            selectors[0,t]=choose(d,y,t,static)
            agree=(l[peers,t-29:t+1]==own[t-29:t+1]).sum(axis=1);selectors[1,t]=int(np.argmax(agree))
            selectors[2,t]=int((ts[t]//86400)%3)
        p=np.vstack([p,p[2:5].mean(axis=0),p[2+static],*[p[2+q,np.arange(D)] for q in selectors]])
        for lo,hi in [(2019,2020),(2020,2022)]:
            te=idx[(tt>=stamp(lo,1))&(tt<stamp(hi,1))];z=y[te];pp=p[:,te];dec=pp>.5;N=len(te);gen=np.random.default_rng(20261228+lo);ix=((gen.integers(0,N,(1000,math.ceil(N/30),1))+np.arange(30)[None,None,:])%N).reshape(1000,-1)[:,:N]
            def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
            def cmp(a,b):
                diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
                return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(z==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))

            ident=f"{asset}-{lo}"
            for j in range(len(names)):assert abs(ba(dec[j]==z)-EXPECTED[ident][j])<1e-12,(ident,j)
            tr=idx[(idx>=10)&(tt<stamp(lo,1))]
            fullp=fit(cnt[tr],y[tr],8)[cnt[te]];full=fullp>.5
            assert abs(ba(full==z)-FULL_EXPECTED[ident])<1e-12,(ident,ba(full==z))
            results=[dict(name="COUNT-FULL",ba=ba(full==z),raw=float((full==z).mean()),vsFULL=cmp(full,full))]
            for j in (1,6,7,8):results.append(dict(name=names[j],ba=ba(dec[j]==z),raw=float((dec[j]==z).mean()),vsFULL=cmp(dec[j],full)))
            ag=dec[8];f=full==z;g0=ag==z;oracle=ba(f|g0);cross={}
            def summarize(mask):
                return dict(n=int(mask.sum()),repairs=[int((mask&~f&g0&(z==k)).sum()) for k in (0,1)],harms=[int((mask&f&~g0&(z==k)).sum()) for k in (0,1)])
            if asset=="BTC":
                votes=l[peers][:,te].sum(axis=0)
                for ky in range(lo,hi):
                    a=(ts[te+1]>=stamp(ky,1))&(ts[te+1]<stamp(ky+1,1))
                    cross[str(ky)]={["unanimous","mixed"][j]:summarize(a&mask) for j,mask in enumerate(((votes==0)|(votes==3),(votes!=0)&(votes!=3)))}
            out.append(dict(asset=asset,lo=lo,hi=hi,n=N,full_train=int(len(tr)),oracle=oracle,results=results,btc_breakdown=cross))
    return dict(fixtures=4,hashes=HASHES,trim=trim,calibration=int(len(cal)),static_selection=int(len(sel)),verified_scores=88,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
