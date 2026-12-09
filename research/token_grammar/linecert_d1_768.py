"""D1-768: causal infeasibility cuts with a minimal three-candle witness."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="d96e02e061a8efbaabe3a1680e368317c734b291"
EPS=1e-12
def witness(l,h,at,k):
    for i in range(k-2,-1,-1):
        pool=[]
        for j in range(i+1,k):
            f=(at[j]-at[i])/(at[k]-at[i])
            lower=(1-f)*l[i]+f*l[k]
            upper=(1-f)*h[i]+f*h[k]
            above=l[j]-upper
            below=lower-h[j]
            if max(above,below)>EPS:
                pool.append((max(above,below),-j,1 if above>below else -1,f))
        if pool:
            g,n,d,f=max(pool)
            return d,g,at[k]-at[i],f
    return None

def parse(l,h,at,verify=False):
    a=-np.inf;b=np.inf
    for k in range(1,len(l)):
        d=at[k]-at[:k]
        a=max(a,np.max((l[k]-h[:k])/d))
        b=min(b,np.min((h[k]-l[:k])/d))
        fail=a>b+EPS
        if verify or fail:
            w=witness(l,h,at,k)
            if verify:
                assert bool(w)==fail
            if fail:
                assert w is not None
                return k,w
    return None,None

def daily_check(path):
    import csv
    rows=[]
    with path.open() as f:
        for r in csv.DictReader(f):
            if r["datetime_utc"][:4]>"2014": break
            if r["datetime_utc"][:4]>="2013":
                rows.append([float(r[k]) for k in ("open","high","low","close","volume")])
    op,h,l,c,v=np.array(rows).T
    assert len(v)==730 and (v>0).all()
    op,h,l,c=map(np.log,(op,h,l,c))
    at=np.arange(730)
    outcomes={}
    for mode,lo,hi in (("range",l,h),("body",np.minimum(op,c),np.maximum(op,c)),
                        ("center",c-(h-l)/2,c+(h-l)/2)):
        a=0;n=0
        while a<len(at):
            k,w=parse(lo[a:],hi[a:],at[a:],True)
            if k is None:break
            n+=1;a+=k
        outcomes[mode]=n
    return outcomes

def forms(ts,x,end):
    hits={k:np.zeros((len(end),6)) for k in ("full","coarse","center","timing")}
    ok=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(59,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        ex=(ts[ix]==expected).all(1)
        for k,r in enumerate(x0):
            if not ex[k]:continue
            traded=r[:,4]>0
            if (traded.reshape(12,5).any(1)).sum()<3:continue
            ixr=a+k
            ok[ixr]=True
            lo=np.log(r[:,2]);hi=np.log(r[:,1]);cl=np.log(r[:,3])
            ix1=np.where(traded)[0]
            m5=[np.flatnonzero(traded[j:j+5])+j for j in range(0,60,5)]
            groups=[g for g in m5 if len(g)]
            low5=np.array([lo[g].min() for g in groups])
            high5=np.array([hi[g].max() for g in groups])
            at5=np.array([(g[0]//5+1)*5 for g in groups])
            half=.5*(hi-lo)
            for mode,l,h,at in (("full",lo[ix1],hi[ix1],ix1+1),
                ("center",(cl-half)[ix1],(cl+half)[ix1],ix1+1),("coarse",low5,high5,at5)):
                j,w=parse(l,h,at)
                if j is None:continue
                sign,gap,span,pos=w
                hits[mode][ixr]=[1,at[j]/60,sign,min(gap,.01)/.01,span/60,pos]
    hits["timing"][:,:2]=hits["full"][:,:2]
    return hits,ok

def check():
    at=np.arange(3)
    l=np.array([0.,1.,0.]);h=np.array([0.,2.,0.])
    k,w=parse(l,h,at,True)
    assert k==2 and w==(1,1.,2,.5)
    assert parse(l*0,h,at,True)==(None,None)
    assert parse(l[0:2],h[0:2],at[:2],True)==(None,None)
    assert parse(np.r_[l,9.],np.r_[h,9.],np.arange(4),True)==(k,w)

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    diagnostic=daily_check(f/"daily_prefix.csv")
    a,v=forms(mt,mx,end)
    good=oo&v
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    mat=a
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(60*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy()
            if eligible.any() and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,mean_close_minutes=age,daily_check=diagnostic,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
