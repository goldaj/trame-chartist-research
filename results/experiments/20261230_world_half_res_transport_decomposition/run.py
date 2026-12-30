"""Post-observation diagnostic of fixed HALF-RES-PEER, no selection or new model."""
import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import datetime as dt, json, math, sys, importlib.util
from itertools import product
import numpy as np
def parent(path):
    s=importlib.util.spec_from_file_location("pinned_parent",path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def features(p,q,d,i,g):
    ps=[j for j in range(4) if j!=g];l=int(q[g,i]>0)
    v=list(q[g,i-7:i+1]);m=[sorted(q[j,k] for j in ps)[1] for k in range(i-7,i+1)]
    r=[a-b for a,b in zip(v,m)]
    b=[sorted(p.rank8(list(d[j,i-7:i+1,4]))[k] for j in ps)[1] for k in range(8)]
    u=p.tau(r[4:],b[4:])-p.tau(r[:4],b[:4])
    c=0 if u<=-4 else 1 if u<0 else 2 if u==0 else 3 if u<4 else 4
    return [l,4*l+sum(q[j,i]>0 for j in ps),5*l+c]
def fit(x,y,k):
    f=np.stack([np.bincount(x[y==b],minlength=k) for b in (0,1)])
    fr=f+4/k;fr/=fr.sum(axis=1,keepdims=True)
    return (fr[1]>fr[0]).astype(int),np.min(f,axis=0)>=5
def fixture():
    # Exhaustive identity of binary changes and class-stratified correction.
    n=0
    for v in product((0,1),repeat=9):
        y,a,b=map(np.array,(v[:3],v[3:6],v[6:]));c=(b==y).astype(int)-(a==y).astype(int)
        assert np.array_equal(c,np.where(a==b,0,np.where(b==y,1,-1)))
        assert np.array_equal(c,(b-a)*(2*y-1))
        n+=1
    return n
def run(path,roots):
    p=parent(path);ts,d,trim=p.read(roots);q=np.zeros(d.shape[:2],dtype=object)
    for g in range(4):
        for i in range(1,len(ts)):
            q[g,i]=p.ret(d[g,i,0]/d[g,i-1,0]-1)
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp());tr=T<stamp(2018,7)
    assert tr.sum()==148
    Y=(d[:,ix+1,0]>d[:,ix,0]).astype(int);X=np.array([[features(p,q,d,i,g) for i in ix] for g in range(4)])
    assert np.all((X>=0)&(X<np.array([2,8,10])))
    checks=0
    for g in range(4):
        for j,i in enumerate(ix[::31]):
            assert list(X[g,j*31])==features(p,q[:,:i+1],d[:,:i+1],i,g);checks+=1
    results=[]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        y=Y[g];x=X[g];base=fit(x[tr,0],y[tr],2)[0][x[:,0]];count=fit(x[tr,1],y[tr],8)[0][x[:,1]]
        m,sp=fit(x[tr,2],y[tr],10);z=x[:,2];cand=np.where(sp[z],m[z],base)
        for j,(lo,hi) in enumerate([(2019,2020),(2020,2022),(2020,2021),(2021,2022)]):
            te=(T>=stamp(lo))&(T<stamp(hi));y2=y[te];n=len(y2)
            rng=np.random.default_rng(20261230+g*4+j);bi=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            yy=y2[bi];d0=(yy==0).sum(axis=1);d1=(yy==1).sum(axis=1);assert min(d0)>0 and min(d1)>0
            def bd(v):
                w=v[bi];return float(np.sort(.5*((w*(yy==0)).sum(axis=1)/d0+(w*(yy==1)).sum(axis=1)/d1))[50])
            pc=cand[te];aa=(pc==y2).astype(int);r=dict(asset=asset,lo=lo,hi=hi,n=n,support=int(sp[z[te]].sum()),BA=[float(p.BA((v[te]==y2).astype(int),y2)) for v in [base,count,cand]],absLower=bd(aa),comparisons=[])
            for name,b in [("LAST",base[te]),("COUNT",count[te])]:
                diff=aa-(b==y2).astype(int)
                by=[dict(n=int((y2==a).sum()),R=int(((diff==1)&(y2==a)).sum()),D=int(((diff==-1)&(y2==a)).sum())) for a in range(2)]
                for a in by:
                    a["coverage"]=(a["R"]+a["D"])/a["n"];a["netOnFlips"]=(a["R"]-a["D"])/(a["R"]+a["D"]) if a["R"]+a["D"] else None
                delta=float(p.BA(diff,y2));recon=.5*sum(a["coverage"]*(a["netOnFlips"] or 0) for a in by)
                assert abs(delta-recon)<1e-12
                r["comparisons"].append(dict(name=name,delta=delta,lower=bd(diff),byClass=by,transitions=[dict(from_=a,to_=1-a,byClass=[int(((b==a)&(pc==1-a)&(y2==k)).sum()) for k in range(2)]) for a in range(2)]))
            results.append(r)
    # Symmetric two-period decomposition: delta change = mean efficiency * coverage change + mean coverage * efficiency change.
    decomp=[]
    for g in range(4):
        old,recent,*_=results[g*4:g*4+4]
        for k,name in enumerate(("LAST","COUNT")):
            a=old["comparisons"][k]["byClass"];b=recent["comparisons"][k]["byClass"]
            terms=[]
            for x,y in zip(a,b):
                c,d=x["coverage"],y["coverage"];u,v=x["netOnFlips"],y["netOnFlips"]
                if u is None or v is None:
                    terms.append(dict(coverage=None,quality=None,unallocated=.5*(d*(v or 0)-c*(u or 0))))
                else:terms.append(dict(coverage=.5*(d-c)*(u+v)/2,quality=.5*(v-u)*(c+d)/2,unallocated=0.))
            total=sum((x["coverage"] or 0)+(x["quality"] or 0)+x["unallocated"] for x in terms)
            assert abs(total-(recent["comparisons"][k]["delta"]-old["comparisons"][k]["delta"]))<1e-12
            decomp.append(dict(asset=old["asset"],reference=name,terms=terms,total=total))
    return dict(train=int(tr.sum()),fixtures=fixture(),prefix=checks,hashes=p.HASHES,trim=trim,windows=results,decomp=decomp,python=sys.version.split()[0],npVersion=np.__version__)
if __name__=="__main__":print(json.dumps(run(sys.argv[1],sys.argv[2:]),sort_keys=True,indent=2))
