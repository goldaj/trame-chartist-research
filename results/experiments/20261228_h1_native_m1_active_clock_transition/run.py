import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
from pathlib import Path
import math,sys,datetime as dt,json,hashlib
from decimal import Decimal as D
H1="afe267689c5e5fe8dc683054a181439ffa6fb6730b26336bd9a3d48b5ed8d025"
SRC=[
("trame-btc-native-m1-20181001/am.json","c8d63988727e186e3ecc417fc9fc773e4a6c25bdb1f0ed6f7cfdd2030d565c62",1,0,720),
("trame-btc-native-m1-20181001/pm.json","851b9ca5224e61fd932d3e86fe5fa5158397eba818b3a6f91a555f052b15949c",1,12,720),
("trame-btc-native-m1-20181002-03/00.json","d2923b2ec3f59c98c1e9e44fd22d83bf4eaa7cdfe73e8ec0b26035fb3c2146cf",2,0,720),
("trame-btc-native-m1-20181002-03/01.json","f28b78139e4644db4e3bc0a28568756e3511b102fec8cb73fd666f26958ee158",2,12,720),
("trame-btc-native-m1-20181002-03/02.json","facae6772f00367c3abafeb726446a0ecb5c2b22f073a4d121ec7f1d0e54e90c",3,0,720),
("trame-btc-native-m1-20181002-03/03.json","087a59ac3754d07641381ca0b379dce5c4f193b9159973727e42b3048dcbd31a",3,12,720),
("trame-btc-native-m1-20181004-05/00.json","dea1961e87ca2f4c4fd6598468e9091556877bcd2cb73b5a7f4ad9ce28e539c0",4,0,720),
("trame-btc-native-m1-20181004-05/01.json","eed70559527f4dc939c2266c1a0b1a6c33e16dabe913ce35f72bd5645045e311",4,12,720),
("trame-btc-native-m1-20181004-05/02.json","691e2855da85e79e523e7300fe72d7e3ca6520c80edfe1425a3475bf3a6a405c",5,0,720),
("trame-btc-native-m1-20181004-05/03.json","df769367281b46122ae26b21c65959fdc7b28ece1c10ef853f0ebe2f9afd3d4d",5,12,720),
("m1-october-mondays/08.json","0bfaff9dfe1c561163d1402f625c0785acb26c47f4f88814bda6fca0d93504dc",8,0,960),
("m1-20181015/60.json","d72069bc238d8983b47c4bc216203375b82bab52e66c6633fb75c66607aa6b9e",15,0,480),
("m1-october-mondays/22.json","1fc46c5c5c85ce318c521f180d1fcd52c2ae2aa081167e5fa95914f30172a93b",22,0,960),
("m1-october-mondays/29.json","d3f5b11415b0ef5463788da1f960daaf156143377c56bd161226319b803fd8c7",29,0,960)]
def stamp(day,h=0):return int(dt.datetime(2018,10,day,h,tzinfo=dt.timezone.utc).timestamp())
def read(p,sha,t,n,step):
    raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==sha,p
    a=json.loads(raw)["data"];assert a["pair"].upper().replace("/","")=="BTCUSD";rows=a["ohlc"]
    assert [int(r["timestamp"]) for r in rows]==list(range(t,t+n*step,step))
    q=[tuple(D(r[k]) for k in ("open","high","low","close","volume")) for r in rows]
    assert all(all(x.is_finite() for x in z) and 0<z[2]<=min(z[0],z[3])<=max(z[0],z[3])<=z[1] and z[4]>=0 for z in q)
    return dict(zip(range(t,t+n*step,step),q))
def sign(v):return int(v>0)-int(v<0)
def token(c,v):
    clock=[sign(c[i]-c[i-1]) if v[i]>0 and v[i-1]>0 else 0 for i in range(1,len(c))];q=[a for a,b in zip(c,v) if b>0]
    active=[sign(b-a) for a,b in zip(q[:-1],q[1:])];eo=active[::2]+active[1::2]
    assert sorted(eo)==sorted(active)
    score=lambda w:sign(sum(a*b for a,b in zip(w[:-1],w[1:])))+1
    return score(clock),score(active),score(eo),sign(len(q)-30)+1
def run(root):
    assert token([1,2,2,3,4],[1,1,0,1,1])[:2]==(1,2)
    h=read(root/"trame-btc-h1-2018q4/hourly/2018-10.json",H1,stamp(1),744,3600);m={}
    for path,sha,day,hour,n in SRC:
        a=read(root/path,sha,stamp(day,hour),n,60);assert not m.keys()&a.keys();m.update(a)
    out=[];source_check=0;bad=0;open_mismatch=0;low_mismatch=0
    for t in sorted(k for k in m if k%3600==0):
        mins=list(range(t,t+3600,60));assert all(k in m for k in mins)
        vals=[m[k] for k in mins];assert vals[-1][3]==h[t][3] and sum(q[4] for q in vals)==h[t][4]
        source_check+=1;open_mismatch+=vals[0][0]!=h[t][0];low_mismatch+=min(q[2] for q in vals)!=h[t][2]
        if t-3600 not in h or t+3600 not in h:bad+=1;continue
        last=int(h[t][3]>h[t-3600][3]);target=int(h[t+3600][3]>h[t][3]);a,b,c,e=token([q[3] for q in vals[:-1]],[q[4] for q in vals[:-1]])
        out.append((t,[last,3*last+a,3*last+b,3*last+c,3*last+e,9*last+3*a+b],target))
    ts=np.array([r[0] for r in out]);x=np.array([r[1] for r in out]);y=np.array([r[2] for r in out]);tr=np.flatnonzero(ts+7200<=stamp(4));t1=np.flatnonzero((ts>=stamp(4))&(ts<stamp(6)));t2=np.flatnonzero(ts>=stamp(8));assert min(map(len,(tr,t1,t2)))>=20
    names=["LAST","CLOCK","ACTIVE","ACTIVE-EO","ACTIVITY","JOINT"];sizes=[2,6,6,6,6,18]
    ps=[]
    for j,k in enumerate(sizes):
        f=np.stack([np.bincount(x[tr[y[tr]==cls],j],minlength=k)+4/k for cls in range(2)]);f/=f.sum(axis=1,keepdims=True)
        ps.append((f[1]/f.sum(axis=0))[x[:,j]])
    ps=np.array(ps);dec=ps>.5;results=[]
    for sel,name in [(t1,"04-05Oct"),(t2,"Mondays08-29Oct")]:
        yy=y[sel];dd=dec[:,sel];p=ps[:,sel];time=ts[sel];cuts=np.r_[0,np.flatnonzero(np.diff(time)!=3600)+1,len(sel)];rng=np.random.default_rng(20261228)
        ix=np.concatenate([b+((rng.integers(0,e-b,size=(1000,math.ceil((e-b)/6)))[:,:,None]+np.arange(6))%(e-b)).reshape(1000,-1)[:,:e-b] for b,e in zip(cuts[:-1],cuts[1:])],axis=1)
        def ba(a):return float((a[yy==0].mean()+a[yy==1].mean())/2)
        def cmp(a,b):
            diff=(a==yy).astype(int)-(b==yy).astype(int);z=yy[ix];d=diff[ix];n0=(z==0).sum(axis=1);n1=(z==1).sum(axis=1);ok=(n0>0)&(n1>0);bb=.5*((d*(z==0)).sum(axis=1)[ok]/n0[ok]+(d*(z==1)).sum(axis=1)[ok]/n1[ok])
            return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),raw_delta=float(diff.mean()),repairs=[int(((diff==1)&(yy==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(yy==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))
        results.append(dict(name=name,n=len(sel),classes=[int((yy==k).sum()) for k in (0,1)],active_vs_clock=int((x[sel,1]!=x[sel,2]).sum()),active_vs_eo=int((x[sel,2]!=x[sel,3]).sum()),results=[dict(name=nm,ba=ba(dd[j]==yy),accuracy=float((dd[j]==yy).mean()),balanced_nll=ba(-np.log(np.where(yy,p[j],1-p[j]))),vsLAST=cmp(dd[j],dd[0]),vsCLOCK=cmp(dd[j],dd[1]),vsEO=cmp(dd[j],dd[3])) for j,nm in enumerate(names)]))
    return dict(h1_hash=H1,source_hashes=[s[1] for s in SRC],qualified_hours=source_check,excluded_boundary=bad,first_open_mismatch=open_mismatch,low_mismatch=low_mismatch,train=int(len(tr)),windows=results)
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),sort_keys=True,indent=2))
